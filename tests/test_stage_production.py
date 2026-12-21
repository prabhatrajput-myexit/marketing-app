"""Offline checks for the production staging boundary."""
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

scripts = Path(__file__).resolve().parents[1] / 'scripts'
spec = importlib.util.spec_from_file_location('stage', scripts / 'stage-production.py')
stage = importlib.util.module_from_spec(spec)
with patch.object(sys, 'path', [str(scripts), *sys.path]):
    spec.loader.exec_module(stage)

RID = '20261221000000-0123456789abcdef'
SHA = 'a' * 64


class StageProductionTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)

    def test_stale_release_cannot_stage(self):
        def get_router(*args):
            args[-1].write_text("var activeRelease = 'another';")

        def download(bucket, key, path):
            path.write_text(json.dumps(dict(id=RID, status='deployed', manifest_sha256=SHA)))

        with patch.object(stage, 'aws', get_router), patch.object(stage, 'download', download):
            with self.assertRaisesRegex(ValueError, 'no longer live'):
                stage.check_current(RID, SHA, self.root)

    def test_mismatched_readback_fails_even_if_object_already_exists(self):
        path = self.root / 'index.html'
        path.write_text('expected')

        def readback(bucket, key, dest):
            dest.write_text('different')
            return dict(ContentType='text/html; charset=utf-8', CacheControl='no-cache')

        with patch.object(stage, 'aws', return_value=None) as put, patch.object(stage, 'download', readback):
            with self.assertRaisesRegex(ValueError, 'object mismatch'):
                stage.put_verified('releases/' + RID + '/index.html', path,
                                   stage.digest(path.read_bytes()), self.root / 'readback')
            args = put.call_args.args
            self.assertEqual(args[args.index('--if-none-match') + 1], '*')
            self.assertTrue(put.call_args.kwargs['conditional'])

    def test_private_export_rejected_before_writing(self):
        with patch.object(sys, 'argv', ['stage-production.py', RID, SHA, '--stage']), \
                patch.object(stage, 'aws', return_value={'Account': stage.ACCOUNT}), \
                patch.object(stage, 'check_current'), patch.object(stage, 'download'), \
                patch.object(stage, 'unpack', return_value={'id': RID, 'profile': 'private'}), \
                patch.object(stage, 'put_verified') as put:
            with self.assertRaisesRegex(ValueError, 'public-guides'):
                stage.main()
            put.assert_not_called()

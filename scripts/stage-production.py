#!/usr/bin/env python3
"""Stage an exact, already deployed public-guides release. Never activate DNS or routing."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
import mimetypes
import re
import subprocess
import tempfile

from release import RELEASE_ID, digest, unpack

ACCOUNT = '881441626827'
ARTIFACTS = 'myexit-marketing-dev-artifacts-' + ACCOUNT
DESTINATION = 'myexit-marketing-prod-site-' + ACCOUNT


def aws(*args, conditional=False):
    cmd = ['aws', '--no-cli-pager', '--profile', 'myexit-marketing', '--region', 'us-east-1',
           '--output', 'json', *map(str, args)]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode:
        if conditional and 'PreconditionFailed' in result.stderr:
            return  # Verify the existing immutable object below.
        raise RuntimeError(f'{args[0]} {args[1]} failed')
    return json.loads(result.stdout or '{}')


def download(bucket, key, dest):
    return aws('s3api', 'get-object', '--expected-bucket-owner', ACCOUNT, '--bucket', bucket, '--key', key, dest)


def check_current(rid, sha, root):
    status = root / 'status.json'
    download(ARTIFACTS, f'status/{rid}.json', status)
    record = json.loads(status.read_bytes())
    if record['status'] != 'deployed' or record['id'] != rid or record['manifest_sha256'] != sha:
        raise ValueError('DEV evidence does not match the requested release.')
    router = root / 'router.js'
    aws('cloudfront', 'get-function', '--name', 'myexit-marketing-dev-routing', '--stage', 'LIVE', router)
    if re.findall(r"var activeRelease = '([^']+)';", router.read_text()) != [rid]:
        raise ValueError('The selected release is no longer live in DEV.')


def put_verified(key, path, sha, verify_dir):
    mime = mimetypes.guess_type(path.name)[0] or 'application/octet-stream'
    if mime.startswith('text/') or mime in {'application/javascript', 'application/xml'}:
        mime += '; charset=utf-8'
    cache = 'no-cache' if path.suffix in {'.html', '.xml', '.txt', '.json'} else 'public, max-age=31536000, immutable'
    aws('s3api', 'put-object', '--expected-bucket-owner', ACCOUNT, '--bucket', DESTINATION,
        '--key', key, '--body', path, '--if-none-match', '*', '--content-type', mime,
        '--cache-control', cache, conditional=True)
    copy = verify_dir / key
    copy.parent.mkdir(parents=True, exist_ok=True)
    metadata = download(DESTINATION, key, copy)
    if digest(copy.read_bytes()) != sha or metadata['ContentType'] != mime or metadata['CacheControl'] != cache:
        raise ValueError('Production object mismatch: ' + key)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('release_id')
    cli.add_argument('manifest_sha256')
    cli.add_argument('--stage', action='store_true', help='Write and read back private production objects')
    args = cli.parse_args()
    rid, sha = args.release_id, args.manifest_sha256
    if not RELEASE_ID.fullmatch(rid) or not re.fullmatch('[a-f0-9]{64}', sha):
        cli.error('Expected an immutable release ID and SHA-256 manifest digest.')
    if aws('sts', 'get-caller-identity')['Account'] != ACCOUNT:
        raise ValueError('Wrong account.')
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        check_current(rid, sha, root)
        for filename in ('site.tar.gz', 'manifest.json'):
            download(ARTIFACTS, f'incoming/{rid}/{filename}', root / filename)
        manifest = unpack(root / 'site.tar.gz', root / 'manifest.json', sha, root / 'site')
        if manifest['id'] != rid or manifest.get('profile') != 'public-guides':
            raise ValueError('Expected a public-guides export with matching release ID.')
        print('Verified current DEV release', rid, sha)
        if not args.stage:
            return
        def upload(name):
            put_verified(f'releases/{rid}/{name}', root / 'site' / name,
                         manifest['files'][name]['sha256'], root / 'readback')
        with ThreadPoolExecutor(max_workers=4) as pool:
            list(pool.map(upload, manifest['files']))
        check_current(rid, sha, root)
        put_verified(f'manifests/{rid}.json', root / 'manifest.json', sha, root / 'readback')
        print('Staged and verified', len(manifest['files']), 'objects and manifest. Routing unchanged.')


if __name__ == '__main__':
    main()

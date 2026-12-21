import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SEED = ROOT / 'wordpress/seed'


class WordPressCopyTests(unittest.TestCase):
    def test_fresh_setup_reproduces_reviewed_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'scripts').mkdir()
            script = root / 'scripts/seed-wordpress.py'
            shutil.copyfile(ROOT / 'scripts/seed-wordpress.py', script)
            shutil.copytree(ROOT / 'site', root / 'site')
            seed = root / 'wordpress/seed'
            seed.mkdir(parents=True)
            for name in ('visitor-journeys.json', 'launch-copy.json', 'policies.json', 'guides-only.json'):
                shutil.copyfile(SEED / name, seed / name)
            subprocess.run([sys.executable, str(script)], check=True, capture_output=True)
            self.assertEqual((seed / 'content.json').read_bytes(), (SEED / 'content.json').read_bytes())

    def test_copy_and_privacy_links(self):
        pages = {p['path']: p for p in json.loads((SEED / 'content.json').read_text())}
        for path, page in pages.items():
            with self.subTest(page=path):
                self.assertNotRegex(str(page), r'(?i)preview|still being tested|dev\.myexit\.com')
                self.assertTrue(page['description'].strip())
                self.assertNotRegex(str(page), r'(?i)/go/app|start my valuation|valuation app|open the myexit app')
        self.assertIn('href="/privacy/"', pages['home']['content'])
        self.assertEqual(pages['home']['content'].count('[myexit_store_buttons]'), 1)
        self.assertIn('Website privacy policy', pages['privacy']['title'])
        self.assertIn('href="/privacy/"', (ROOT / 'wordpress/theme/footer.php').read_text())

    def test_policy_navigation_and_public_mailboxes(self):
        import re
        pages = {p['path']: p['content'] for p in json.loads((SEED / 'content.json').read_text())}
        footer = (ROOT / 'wordpress/theme/footer.php').read_text()
        public = {'contact@myexit.com', 'support@myexit.com', 'privacy@myexit.com'}
        for slug in ['privacy', 'terms', 'cookies', 'disclaimer', 'contact']:
            with self.subTest(slug=slug):
                self.assertIn(f'href="/{slug}/"', footer)
                self.assertIn('My Exit, Inc.', pages[slug])
                self.assertEqual(pages[slug].count('<h1 '), 1)
                links = re.findall(r'href="mailto:([^"]+)"', pages[slug])
                self.assertTrue(links)
                self.assertLessEqual(set(links), public)
                if slug == 'contact':
                    self.assertEqual(set(links), public)
                for address in links:
                    self.assertIn(f'href="mailto:{address}">{address}</a>', pages[slug])

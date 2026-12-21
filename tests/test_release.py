import importlib.util,json,tarfile,tempfile,unittest,hashlib,io
from pathlib import Path

spec=importlib.util.spec_from_file_location('release',Path(__file__).resolve().parents[1]/'scripts/release.py');release=importlib.util.module_from_spec(spec);spec.loader.exec_module(release)
RID='20261207000000-0123456789abcdef'
HTML='<!doctype html><html><head><title>MyExit</title><meta name="description" content="Preview"><link href="/assets/style.css" rel="stylesheet"></head><body><main id="main"><a href="/#main">Home</a></main></body></html>'

class ReleaseBoundaryTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.export=self.root/'export';site=self.export/'site';(site/'assets').mkdir(parents=True)
        (site/'index.html').write_text(HTML);(site/'404.html').write_text(HTML);(site/'assets/style.css').write_text('body{color:blue}')
        (self.export/'ready.json').write_text(json.dumps({'id':RID,'status':'exported','source_revision':'content-1','completed_at':'2026-12-07T00:00:00Z'}))
    def tearDown(self):self.tmp.cleanup()
    def prepare(self):return release.prepare(self.export,self.root/'ready')
    def test_roundtrip_pins_assets_and_checks_manifest(self):
        out=self.prepare();self.assertIn('/releases/'+RID+'/assets/style.css',(out/'site/index.html').read_text());manifest=out/'manifest.json'
        actual=release.unpack(out/'site.tar.gz',manifest,hashlib.sha256(manifest.read_bytes()).hexdigest(),self.root/'unpacked');self.assertEqual(actual['id'],RID)
    def test_existing_release_is_never_overwritten(self):
        self.prepare()
        with self.assertRaisesRegex(ValueError,'never overwritten'):self.prepare()
    def test_partial_export_has_no_release(self):
        p=self.export/'ready.json';v=json.loads(p.read_text());v['status']='exporting';p.write_text(json.dumps(v))
        with self.assertRaisesRegex(ValueError,'successful'):self.prepare()
    def test_private_origin_is_rejected(self):
        (self.export/'site/index.html').write_text(HTML.replace('Preview','https://cms.myexit.com/'))
        with self.assertRaisesRegex(ValueError,'Private address'):self.prepare()
    def test_broken_asset_is_rejected(self):
        (self.export/'site/assets/style.css').unlink()
        with self.assertRaisesRegex(ValueError,'Broken local link'):self.prepare()
    def test_known_edge_navigation_survives_freeze_and_unpack_without_an_exported_page(self):
        p=self.export/'site/index.html';p.write_text(HTML.replace('Home</a>','Home</a><a href="/go/app">Open app</a><a href="/go/app/">Open app</a>'))
        out=self.prepare();manifest=out/'manifest.json'
        release.unpack(out/'site.tar.gz',manifest,hashlib.sha256(manifest.read_bytes()).hexdigest(),self.root/'unpacked')
        self.assertIn('href="/go/app"',(self.root/'unpacked/index.html').read_text())
        self.assertFalse((self.root/'unpacked/go').exists())
    def test_edge_allowlist_does_not_hide_broken_or_dynamic_links(self):
        for url in ['/go/unknown','/go/app/other','/go/app?next=https://example.org','/go/app#section']:
            with self.subTest(url=url):
                (self.export/'site/index.html').write_text(HTML.replace('/#main',url))
                with self.assertRaisesRegex(ValueError,'Broken local link'):self.prepare()
        (self.export/'site/index.html').write_text(HTML.replace('/assets/style.css','/go/app'))
        with self.assertRaisesRegex(ValueError,'Broken local link'):self.prepare()
    def test_edge_namespace_cannot_be_shadowed_by_exported_files(self):
        p=self.export/'site/go/app/index.html';p.parent.mkdir(parents=True);p.write_text(HTML)
        with self.assertRaisesRegex(ValueError,'reserved edge routes'):self.prepare()
    def test_hardcoded_environment_application_urls_are_rejected(self):
        for host in ['app.dev.myexit.com','app.myexit.com','app.qa.myexit.com']:
            with self.subTest(host=host):
                (self.export/'site/index.html').write_text(HTML.replace('/#main','https://'+host+'/'))
                with self.assertRaisesRegex(ValueError,'Environment-specific'):self.prepare()
    def test_symlinks_are_rejected(self):
        (self.export/'site/leak.txt').symlink_to('/etc/hosts')
        with self.assertRaisesRegex(ValueError,'Symlinks'):self.prepare()
    def test_wrong_manifest_digest_is_rejected(self):
        out=self.prepare()
        with self.assertRaisesRegex(ValueError,'Manifest checksum'):release.unpack(out/'site.tar.gz',out/'manifest.json','0'*64,self.root/'unpacked')
    def test_modified_archive_file_is_rejected(self):
        out=self.prepare();archive=out/'site.tar.gz'
        with tarfile.open(archive,'w:gz') as tar:
            for p in sorted((out/'site').rglob('*')):
                if p.is_file():
                    content=b'tampered' if p.name=='style.css' else p.read_bytes();info=tarfile.TarInfo(p.relative_to(out/'site').as_posix());info.size=len(content);tar.addfile(info,io.BytesIO(content))
        manifest=out/'manifest.json'
        with self.assertRaisesRegex(ValueError,'File checksum'):release.unpack(archive,manifest,hashlib.sha256(manifest.read_bytes()).hexdigest(),self.root/'unpacked')
    def test_traversal_archive_is_rejected(self):
        data=b'no';manifest={'id':RID,'files':{'../escape.txt':{'sha256':hashlib.sha256(data).hexdigest(),'bytes':2}}};p=self.root/'manifest.json';p.write_text(json.dumps(manifest));archive=self.root/'bad.tar.gz'
        with tarfile.open(archive,'w:gz') as tar:info=tarfile.TarInfo('../escape.txt');info.size=2;tar.addfile(info,io.BytesIO(data))
        with self.assertRaisesRegex(ValueError,'Unsafe archive'):release.unpack(archive,p,hashlib.sha256(p.read_bytes()).hexdigest(),self.root/'unpacked')
        self.assertFalse((self.root/'escape.txt').exists())


class PublicGuideTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.site = root / 'site'
        self.site.mkdir()
        urls = []
        for name in release.GUIDE_PAGES:
            url = 'https://www.myexit.com/' + name[:-len('index.html')]
            urls.append(f'<url><loc>{url}</loc></url>')
            path = self.site / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(release.PRIVATE_META + f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}">')
        (self.site / '404.html').write_text(release.PRIVATE_META)
        (self.site / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
        (self.site / 'sitemap.xml').write_text('<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(urls) + '</urlset>')
        self.files = {p.relative_to(self.site).as_posix(): p for p in self.site.rglob('*') if p.is_file()}

    def test_guides_only_indexing_before_freeze(self):
        release.review_guides(self.site, self.files, before_freeze=True)
        before = {name: p.read_bytes() for name,p in self.files.items()}
        release.review_guides(self.site, self.files)
        self.assertEqual(before, {name: p.read_bytes() for name,p in self.files.items()})
        self.assertIn('noindex', self.files['404.html'].read_text())
        self.assertNotIn('noindex', self.files['index.html'].read_text())
        self.assertIn('https://www.myexit.com/sitemap.xml', self.files['robots.txt'].read_text())

    def test_app_or_unexpected_pages_fail_closed(self):
        with self.assertRaisesRegex(ValueError, 'page list'):
            release.review_guides(self.site, {**self.files, 'draft.html': self.files['index.html']}, before_freeze=True)
        with self.files['index.html'].open('a') as f:
            f.write('<a href="/go/app">App</a>')
        with self.assertRaisesRegex(ValueError, 'app or preview'):
            release.review_guides(self.site, self.files, before_freeze=True)

    def test_mismatched_sitemap_rejected(self):
        sitemap = self.files['sitemap.xml']
        sitemap.write_text(sitemap.read_text().replace('www.myexit.com', 'myexit.com'))
        with self.assertRaisesRegex(ValueError, 'sitemap'):
            release.review_guides(self.site, self.files, before_freeze=True)

if __name__=='__main__':unittest.main()

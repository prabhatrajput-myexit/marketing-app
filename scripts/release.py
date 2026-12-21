#!/usr/bin/env python3
"""Validate and freeze a completed WordPress export. No WordPress/Pro CLI dependency."""
import argparse, hashlib, json, re, shutil, sys, tarfile
from pathlib import Path, PurePosixPath
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree

RELEASE_ID = re.compile(r'^[0-9]{14}-[a-f0-9]{16}$')
ALLOWED = {'.html','.css','.js','.svg','.xml','.txt','.png','.jpg','.jpeg','.gif','.webp','.avif','.ico','.woff','.woff2','.ttf','.pdf'}
TEXT = {'.html','.css','.js','.svg','.xml','.txt'}
SECRET = re.compile(r'(?:AKIA|ASIA)[A-Z0-9]{16}|-----BEGIN [^-]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{30,}|(?:localhost|127\.0\.0\.1)(?::\d+)?|cms(?:\.dev)?\.myexit\.com',re.I)
MAX_BYTES = 50 * 1024 * 1024
EDGE_LINKS = {'/go/app','/go/app/'}
APP_ORIGIN = re.compile(r'https?://app(?:\.[a-z0-9-]+)*\.myexit\.com(?=[:/\s\"\'<>?#]|$)',re.I)

def digest(data): return hashlib.sha256(data).hexdigest()
def safe_name(name):
    return bool(name and not name.startswith('/') and re.fullmatch(r'[A-Za-z0-9_./-]+',name) and all(part not in {'','..','.'} for part in name.split('/')))

class Links(HTMLParser):
    def __init__(self,text):
        super().__init__();self.links=[];self.ids=set();self.inline_script=False;self.in_script=False;self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.add(a['id'])
        for key in ['src','href']:
            if a.get(key):self.links.append((tag,key,a[key]))
        if tag=='script':self.in_script=not a.get('src')
    def handle_endtag(self,tag):
        if tag=='script':self.in_script=False
    def handle_data(self,data):
        if self.in_script and data.strip():self.inline_script=True

def validate(site,release_id=None):
    files={p.relative_to(site).as_posix():p for p in site.rglob('*') if p.is_file()}
    if not files or 'index.html' not in files or '404.html' not in files:raise ValueError('Export needs homepage and 404 page.')
    if len(files)>2000 or sum(p.stat().st_size for p in files.values())>MAX_BYTES:raise ValueError('Export exceeds the reviewed size limit.')
    for p in site.rglob('*'):
        if p.is_symlink():raise ValueError('Symlinks are not allowed in releases.')
    html={}
    for name,path in files.items():
        if name=='go' or name.startswith('go/'):raise ValueError('Export overlaps reserved edge routes: '+name)
        if not safe_name(name) or path.suffix.lower() not in ALLOWED or re.search(r'(^|/)(wp-admin|wp-json|\.env|wp-config)',name):raise ValueError('Forbidden export file: '+name)
        if path.suffix.lower() in TEXT:
            text=path.read_text()
            if SECRET.search(text):raise ValueError('Private address or possible credential in: '+name)
            if APP_ORIGIN.search(text):raise ValueError('Environment-specific application URL in: '+name+'; use /go/app.')
            if re.search(r'(?:wp-login|admin-ajax|xmlrpc)\.php',text,re.I):raise ValueError('WordPress runtime dependency in: '+name)
            if path.suffix=='.html':
                parsed=Links(text);html[name]=parsed
                if parsed.inline_script:raise ValueError('Unreviewed inline script in: '+name)
                if '<title>' not in text or 'name="description"' not in text:raise ValueError('Missing page metadata: '+name)
    for name,doc in html.items():
        for tag,key,url in doc.links:
            if tag=='a' and key=='href' and url in EDGE_LINKS:continue
            split=urlsplit(url)
            if split.scheme in {'https','mailto','tel'}:continue
            if split.scheme or split.netloc:raise ValueError('Unsupported link scheme in: '+name)
            pathname=unquote(split.path)
            if release_id and pathname.startswith('/releases/'+release_id+'/'):pathname=pathname[len('/releases/'+release_id):]
            target=(PurePosixPath(name).parent / pathname).as_posix() if pathname and not pathname.startswith('/') else pathname.lstrip('/')
            target=target or (name if not pathname else 'index.html')
            if pathname=='/':target='index.html'
            if target.endswith('/'):target+='index.html'
            if target not in files and not PurePosixPath(target).suffix:target+='/index.html'
            if target not in files:raise ValueError('Broken local link in '+name+': '+url)
            if split.fragment and target in html and split.fragment not in html[target].ids:raise ValueError('Missing link target in '+name+': '+url)
    return files

GUIDE_PAGES = {
    'index.html', 'guides/index.html', 'guides/understanding-value/index.html',
    'guides/advisor-conversation/index.html', 'guides/planning-ahead/index.html',
    'privacy/index.html', 'terms/index.html', 'contact/index.html',
    'cookies/index.html', 'disclaimer/index.html',
}
PUBLIC_ROBOTS = 'User-agent: *\nAllow: /\nSitemap: https://www.myexit.com/sitemap.xml\n'
PRIVATE_META = '<meta name="robots" content="noindex, nofollow">'


def review_guides(site, files, *, before_freeze=False):
    """Only the ten reviewed pages can become indexable. Never mutate frozen releases."""
    pages = {name for name in files if name.endswith('.html')}
    if pages != GUIDE_PAGES | {'404.html'}:
        raise ValueError('Unexpected guides release page list.')
    robots = site / 'robots.txt'
    expected = 'User-agent: *\nDisallow: /\n' if before_freeze else PUBLIC_ROBOTS
    if robots.read_text() != expected:
        raise ValueError('Unexpected guides robots policy.')
    urls = {'https://www.myexit.com/' + page[:-len('index.html')] for page in GUIDE_PAGES}
    sitemap = ElementTree.parse(site / 'sitemap.xml')
    if {loc.text for loc in sitemap.iterfind('.//{*}loc')} != urls:
        raise ValueError('Unexpected public sitemap.')
    for name in pages:
        text = files[name].read_text()
        if re.search(r'/go/|start my valuation|valuation app|private preview|dev\.myexit\.com', text, re.I):
            raise ValueError('Unapproved app or preview content in ' + name)
        if name == '404.html':
            if PRIVATE_META not in text:
                raise ValueError('Missing noindex on error page.')
            continue
        url = 'https://www.myexit.com/' + name[:-len('index.html')]
        if f'<link rel="canonical" href="{url}">' not in text or f'property="og:url" content="{url}"' not in text:
            raise ValueError('Unexpected guides metadata in ' + name)
        if before_freeze:
            if text.count(PRIVATE_META) != 1:
                raise ValueError('Unexpected source robots metadata in ' + name)
            files[name].write_text(text.replace(PRIVATE_META, ''))
        elif re.search(r'noindex|nofollow', text, re.I):
            raise ValueError('Blocked indexing in public guides: ' + name)
    if before_freeze:
        robots.write_text(PUBLIC_ROBOTS)


def prepare(export,output):
    ready=json.loads((export/'ready.json').read_text());rid=ready.get('id','')
    if not RELEASE_ID.fullmatch(rid) or ready.get('status')!='exported':raise ValueError('A successful completed export is required.')
    target=output/rid
    if target.exists():raise ValueError('Release output already exists; completed releases are never overwritten.')
    target.mkdir(parents=True);site=target/'site'
    try:
        shutil.copytree(export/'site',site,symlinks=True)
        # Simply Static represents an explicitly included XML route as a directory.
        sitemap=site/'sitemap.xml/index.xml'
        if sitemap.exists():
            data=sitemap.read_bytes();shutil.rmtree(site/'sitemap.xml');(site/'sitemap.xml').write_bytes(data)
        files=validate(site)
        profile=ready.get('profile','private')
        if profile not in ('private','public-guides'):
            raise ValueError('Unknown export profile.')
        if profile=='public-guides':
            review_guides(site,files,before_freeze=True)
        assets=[name for name in files if Path(name).suffix not in {'.html','.xml','.txt'}]
        for path in files.values():
            if path.suffix not in TEXT:continue
            text=path.read_text()
            for name in sorted(assets,key=len,reverse=True):
                # WordPress exports root-relative asset URLs; keep old document assets intact during activation.
                text=re.sub(r'(?<=[\"\'\(])/'+re.escape(name)+r'(?=[\"\'\)?#])','/releases/'+rid+'/'+name,text)
            path.write_text(text)
        files=validate(site,rid)
        manifest={'schema':1,'id':rid,'source_revision':ready['source_revision'],'created_at':ready['completed_at'],'files':{n:{'sha256':digest(p.read_bytes()),'bytes':p.stat().st_size} for n,p in sorted(files.items())}}
        if profile=='public-guides':
            review_guides(site,files)
            manifest['profile']=profile
        manifest_data=(json.dumps(manifest,sort_keys=True,separators=(',',':'))+'\n').encode()
        (target/'manifest.json').write_bytes(manifest_data)
        with tarfile.open(target/'site.tar.gz','w:gz') as archive:
            for name in sorted(files):archive.add(files[name],arcname=name,recursive=False)
        print(json.dumps({'id':rid,'manifest_sha256':digest(manifest_data),'files':len(files),'bytes':sum(p.stat().st_size for p in files.values())}))
        return target
    except Exception:
        shutil.rmtree(target);raise

def unpack(archive,manifest_path,expected_digest,dest):
    raw=manifest_path.read_bytes()
    if digest(raw)!=expected_digest:raise ValueError('Manifest checksum mismatch.')
    manifest=json.loads(raw);rid=manifest.get('id','')
    if not RELEASE_ID.fullmatch(rid):raise ValueError('Invalid release ID.')
    with tarfile.open(archive,'r:gz') as tar:
        members=tar.getmembers()
        if len(members)>2000 or sum(m.size for m in members)>MAX_BYTES:raise ValueError('Archive exceeds limits.')
        names=[m.name for m in members]
        if len(set(names))!=len(names) or set(names)!=set(manifest['files']):raise ValueError('Archive/manifest file set mismatch.')
        for m in members:
            if not m.isfile() or not safe_name(m.name):raise ValueError('Unsafe archive entry.')
            data=tar.extractfile(m).read()
            record=manifest['files'][m.name]
            if digest(data)!=record['sha256'] or len(data)!=record['bytes']:raise ValueError('File checksum mismatch.')
            target=dest/m.name;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    files=validate(dest,rid)
    if manifest.get('profile')=='public-guides':
        review_guides(dest,files)
    return manifest

if __name__=='__main__':
    parser=argparse.ArgumentParser();sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('prepare');p.add_argument('export',type=Path);p.add_argument('output',type=Path)
    p=sub.add_parser('unpack');p.add_argument('archive',type=Path);p.add_argument('manifest',type=Path);p.add_argument('digest');p.add_argument('destination',type=Path)
    args=parser.parse_args()
    try:
        if args.command=='prepare':prepare(args.export,args.output)
        else:print(json.dumps({'verified_release':unpack(args.archive,args.manifest,args.digest,args.destination)['id']}))
    except (ValueError,OSError,KeyError,tarfile.TarError) as e:sys.exit(str(e))

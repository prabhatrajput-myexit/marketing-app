#!/usr/bin/env python3
"""Convert the accepted prototype into initial Gutenberg content; never updates the DB."""
from html.parser import HTMLParser
from html import escape
from pathlib import Path
import json, re, shutil

ROOT = Path(__file__).resolve().parents[1]
VOID = {'img','br','hr','input','meta','link','source','wbr','area','base','embed','param','track'}

class Node:
    def __init__(self, tag='', attrs=None, text=''):
        self.tag, self.attrs, self.text, self.children = tag, dict(attrs or []), text, []
    def html(self):
        if not self.tag: return self.text
        attrs = ''.join(' '+k+('="'+escape(v,quote=True)+'"' if v is not None else '') for k,v in self.attrs.items())
        return '<'+self.tag+attrs+'>'+''.join(c.html() for c in self.children)+('' if self.tag in VOID else '</'+self.tag+'>')
    def find(self, tag):
        if self.tag == tag: return self
        return next((found for c in self.children if (found := c.find(tag))), None)

class Parser(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=False); self.root=Node('root'); self.stack=[self.root]; self.feed(text)
    def handle_starttag(self,tag,attrs):
        node=Node(tag,attrs); self.stack[-1].children.append(node)
        if tag not in VOID:self.stack.append(node)
    def handle_startendtag(self,tag,attrs):
        self.handle_starttag(tag,attrs)
        if tag not in VOID:self.handle_endtag(tag)
    def handle_endtag(self,tag):
        for i in range(len(self.stack)-1,0,-1):
            if self.stack[i].tag==tag:self.stack=self.stack[:i];break
    def handle_data(self,text):self.stack[-1].children.append(Node(text=text))
    def handle_entityref(self,name):self.handle_data('&'+name+';')
    def handle_charref(self,name):self.handle_data('&#'+name+';')

def block(kind,attrs,html):
    return '<!-- wp:'+kind+(' '+json.dumps(attrs,ensure_ascii=False,separators=(',',':')) if attrs else '')+' -->\n'+html+'\n<!-- /wp:'+kind+' -->\n'

def convert(node):
    if not node.tag:return node.html()
    attrs={}
    if node.attrs.get('class'):attrs['className']=node.attrs['class']
    if node.attrs.get('id'):attrs['anchor']=node.attrs['id']
    if node.tag=='p':return block('paragraph',attrs,node.html())
    if re.fullmatch('h[1-6]',node.tag):
        attrs['level']=int(node.tag[1]);node.attrs['class']='wp-block-heading'+(' '+node.attrs['class'] if node.attrs.get('class') else '')
        return block('heading',attrs,node.html())
    if node.tag in {'section','div','article'} and not node.attrs.get('aria-hidden') and not node.attrs.get('role'):
        attrs.update(tagName=node.tag,layout={'type':'default'})
        node.attrs['class']='wp-block-group'+(' '+node.attrs['class'] if node.attrs.get('class') else '')
        opening=node.html().split('>',1)[0]+'>'
        return block('group',attrs,opening+'\n'+''.join(convert(c) for c in node.children)+'</'+node.tag+'>')
    if node.tag=='details':
        node.attrs['class']='wp-block-details'; opening='<details class="wp-block-details">'
        return block('details',{},opening+''.join(c.html() if c.tag=='summary' else convert(c) for c in node.children)+'</details>')
    return block('html',{},node.html())

pages=[('home','index.html'),('guides',None),('guides/understanding-value','guides/understanding-value/index.html'),('guides/planning-ahead','guides/planning-ahead/index.html'),('guides/advisor-conversation','guides/advisor-conversation/index.html')]
output=[]
for slug,source in pages:
    if not source:
        output.append(dict(path=slug,title='Guides',description='Explore MyExit guides to valuation and exit planning.',content=block('heading',{'level':1},'<h1 class="wp-block-heading">Explore the guides</h1>')+block('paragraph',{},'<p><a href="/guides/understanding-value/">Understanding value</a> · <a href="/guides/planning-ahead/">Planning ahead</a> · <a href="/guides/advisor-conversation/">Advisor conversations</a></p>')));continue
    text=(ROOT/'site'/source).read_text().replace('/assets/','/wp-content/themes/myexit/assets/').replace('starts<br>with a little clarity.','starts<br> with a little clarity.')
    tree=Parser(text).root
    title=re.sub('<[^>]+>','',tree.find('title').html()).split(' — ')[0]
    description=next(n.attrs['content'] for n in tree.find('head').children if n.tag=='meta' and n.attrs.get('name')=='description')
    output.append(dict(path=slug,title=title,description=description,content=''.join(convert(c) for c in tree.find('main').children)))
seed=ROOT/'wordpress/seed';seed.mkdir(parents=True,exist_ok=True)
# Apply the same reviewed text changes used for existing CMS pages. Never reseed a live DB.
# Policy pages have their own editorial source independent of the old Sites preview.
for slug, page in json.loads((seed/'policies.json').read_text()).items():
    label = 'CONTACT' if slug == 'contact' else 'UPDATED DECEMBER 21, 2026'
    parts = ['<a class="back-link" href="/">Back to MyExit</a>',
             f'<p class="eyebrow">{label}</p>', f'<h1>{escape(page["title"])}</h1>',
             f'<p class="article-intro">{escape(page["intro"])}</p>']
    for heading, paragraph in page['sections']:
        parts.extend([f'<h2>{escape(heading)}</h2>', f'<p>{paragraph}</p>'])
    if page.get('note'):
        parts.append(f'<p class="article-note">{escape(page["note"])}</p>')
    parts.append('<a class="button" href="/guides/">Explore the guides</a>')
    content = ''.join(convert(node) for node in Parser(''.join(parts)).root.children)
    output.append(dict(path=slug, title=page['title'], description=page['description'], content=content))
for filename in ['visitor-journeys.json', 'launch-copy.json', 'guides-only.json']:
    patches=json.loads((seed/filename).read_text())
    for page in output:
        if page['path'] == 'privacy' and filename != 'guides-only.json':
            continue  # Earlier migrations targeted the retired prototype policy.
        for change in patches.get(page['path'],[]):
            field=change.get('field','content')
            if page[field].count(change['before']) != 1:
                raise ValueError(f"Review {filename} replacement for {page['path']} {field}")
            page[field]=page[field].replace(change['before'],change['after'])
(seed/'content.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
assets=ROOT/'wordpress/theme/assets';assets.mkdir(parents=True,exist_ok=True)
for path in (ROOT/'site/assets').iterdir():shutil.copy2(path,assets/path.name)
dialog=Parser((ROOT/'site/index.html').read_text()).root.find('dialog').html()
(ROOT/'wordpress/theme/planner.php').write_text(dialog+'\n')
print(f'Prepared {len(output)} initial pages with editable text/group/details blocks. Existing CMS content is not changed.')

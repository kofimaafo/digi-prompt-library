"""Rebuild review-only discovery artifacts. No network, packaging or publishing.

Run from any directory. If this sparse checkout lacks modern source files, pass
--publisher and --shell (READ-ONLY inputs). Existing unrelated records survive.
"""
import argparse
import gzip
import json
import os
import re
from html import escape
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://digitransact.net'
PREFIX = '/vibe-coding'
NAME = 'Vibe Coding Academy'
REQUIRED = {'', 'learn', 'projects', 'assessment', 'prompts', 'commands', 'workflow', 'playground', 'builder', 'simulator', 'enhancer', 'tools', 'videos'}
GLOSSARY = '/ai-foundations/glossary/#term=vibe%20coding'
TERM = {'term': 'vibe coding', 'simpleDefinition': 'Building software by describing what you want to an AI coding assistant, trying the result and asking for changes.', 'example': 'A shop owner describes a stock list, tries adding a product, then asks the assistant to prevent negative quantities.', 'technical': 'The assistant proposes code; a person still checks the requirements, tests behaviour and decides whether it is safe to release.', 'related': ['generative AI', 'human-in-the-loop'], 'lessonSlug': 'ai-what-is', 'academyUrl': PREFIX + '/learn/'}


def one(text, needle, value):
    if text.count(needle) != 1:
        raise ValueError('Unexpected publisher markup: ' + needle)
    return text.replace(needle, value)


class Head(HTMLParser):
    def __init__(self):
        super().__init__(); self.title = ''; self.desc = ''; self.canonical = ''; self.in_title = False; self.robots = ''

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'title': self.in_title = True
        if tag == 'meta' and a.get('name') == 'description': self.desc = a.get('content', '')
        if tag == 'meta' and a.get('name') == 'robots': self.robots = a.get('content', '')
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical = a.get('href', '')

    def handle_endtag(self, tag):
        if tag == 'title': self.in_title = False

    def handle_data(self, data):
        if self.in_title: self.title += data


def run(args):
    changed = []
    output = ROOT
    if args.preview:
        if not args.publisher or not args.shell: raise ValueError('--preview needs --publisher and --shell')
        output = args.preview.resolve()
        if not output.is_relative_to(Path(os.environ['TMPDIR']).resolve()) or output.exists():
            raise ValueError('--preview must be a NEW directory under TMPDIR; never write into a publisher')
    def source(rel, base=None):
        if args.preview:
            f = args.shell / rel.removeprefix('unified-shell/') if rel.startswith('unified-shell/') else args.publisher / rel
        else: f = ROOT / rel
        if not f.is_file() and base: f = base / rel
        if not f.is_file(): raise ValueError(f'Missing {rel}; provide the documented read-only baseline.')
        return f.read_bytes().decode('utf-8').replace('\r\n','\n')

    def save(rel, value):
        p = output / rel
        data = value if isinstance(value, bytes) else value.encode('utf-8')
        old = p.read_bytes() if p.exists() else None
        if old is not None and isinstance(value,str) and b'\r\n' in old:
            if old.replace(b'\r\n',b'\n') == data: return
            data = data.replace(b'\n',b'\r\n')
        if old == data: return
        changed.append(rel)
        if not args.check:
            p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(data)

    def insert(rel, needle, snippet):
        text = source(rel, args.publisher)
        if snippet not in text: text = one(text, needle, snippet + needle)
        save(rel, text)

    def dump(j): return json.dumps(j, indent=2, ensure_ascii=False) + '\n'

    pages = []
    academy = ROOT / 'vibe-coding'
    for page in sorted(academy.rglob('index.html'), key=lambda p: (len(p.parts), p.as_posix())):
        path = '/' + page.parent.relative_to(ROOT).as_posix(); head = Head(); head.feed(page.read_text('utf-8'))
        if 'noindex' in head.robots.lower(): continue
        if not head.title or not head.desc or head.canonical not in [BASE+path, BASE+path+'/']:
            raise ValueError('Expected title, description and self canonical for '+str(page))
        pages.append((head.canonical[len(BASE):], head.title.strip(), head.desc.strip()))
    present = {p[0][len(PREFIX):].strip('/') for p in pages}
    if not args.partial and REQUIRED - present: raise ValueError('Missing academy routes: '+str(sorted(REQUIRED-present)))
    if not pages: raise ValueError('No public academy pages')

    insert('index.html', '<a href="/paths/">Professional learning paths</a>', '<a href="/vibe-coding/">Vibe Coding Academy</a>\n          ')
    insert('assets/js/nav.js', "    if (nav && !nav.querySelector('a[href=\"/tasks/\"]')) {", '''    var learningMenu = nav && nav.querySelector('.hv-dd-learn .hv-dd-panel');
    if (learningMenu && !learningMenu.querySelector('a[href="/vibe-coding/"]')) {
      var academy = document.createElement('a');
      academy.href = '/vibe-coding/';
      academy.textContent = 'Vibe Coding Academy';
      learningMenu.appendChild(academy);
    }
''')
    insert('unified-shell/workspaces.js', "[t('Placement','Test de niveau')", "[t('Vibe Coding Academy','Vibe Coding Academy (anglais)'),'/vibe-coding/'],")
    insert('category/coding-development/index.html', '<section class="cat-subs">', '<section class="cat-subs" aria-labelledby="vibe-collection"><h2 id="vibe-collection">Vibe Coding collection</h2><p>Start with a brief, build a small app and test what the assistant produces.</p><div class="cat-subs-grid"><a class="cat-sub" href="/vibe-coding/prompts/"><strong>Browse Vibe Coding prompts</strong><span>Adapt a development brief for your own project</span></a><a class="cat-sub" href="/vibe-coding/"><strong>Vibe Coding Academy</strong><span>Start the guided learning route</span></a></div></section>\n  ')
    insert('paths/index.html', '<section aria-labelledby="path-index-title">', '<section aria-labelledby="vibe-path"><h2 id="vibe-path">Build an application with AI</h2><p><a class="path-card" href="/vibe-coding/learn/"><strong>Vibe Coding learning path</strong><span>Go from a plain-language idea to a tested application.</span></a></p></section>\n  ')
    insert('paths/software-developers/index.html', '<section class="path-progress-card"', '<aside><p>Want to work through a complete build? <a href="/vibe-coding/projects/">Try a guided Vibe Coding project</a>.</p></aside>\n  ')
    insert('video-learning/index.html', '<div id="video-hub">', '<section aria-labelledby="vibe-videos"><h2 id="vibe-videos">Building software with AI</h2><p><a class="pt-btn" href="/vibe-coding/videos/">Explore Vibe Coding video tutorials</a></p></section>\n')

    rel = 'data/ai-foundations-glossary.json'; terms = json.loads(source(rel, args.publisher)); terms = [t for t in terms if t['term']!='vibe coding']+[TERM]; save(rel, dump(terms))
    rel = 'ai-foundations/glossary/index.html'; text = source(rel, args.publisher)
    if 'id="vibe-coding"' not in text:
        def e(key): return escape(TERM[key])
        card = f'<article id="vibe-coding" class="af-term-card" data-glossary-term="vibe coding"><h3>vibe coding</h3><p>{e("simpleDefinition")}</p><p><em>Example:</em> {e("example")}</p><p><em>Technical:</em> {e("technical")}</p><p><button type="button" class="pt-btn" data-read="Vibe coding. {e("simpleDefinition")} Example: {e("example")}">Read aloud</button></p><p><a href="/vibe-coding/learn/">Learn how vibe coding works</a></p></article>'
        text = one(text, '<div class="af-glossary">', '<div class="af-glossary">'+card)
        for phrase in ['150 AI and machine learning terms','150 plain-English terms','150 AI terms']: text = text.replace(phrase, phrase.replace('150',str(len(terms))))
    save(rel,text)
    for rel in ['assets/js/data-loader.js','assets/js/discovery-config.js','data/discovery-synonyms.json','assets/js/ai-foundations.js']:
        save(rel,source(rel,args.publisher))
    rel='assets/js/discovery.js'; js=source(rel,args.publisher)
    if 'index.academyPrompts' not in js:
        js=one(js,'var built = buildDocs(prompts)', 'var built = buildDocs(prompts.concat(index.academyPrompts || []))')
        js=one(js,"kind: 'prompt', title: title, url: '/p/' + String(p.id).toLowerCase() + '/',", "kind: 'prompt', title: p.academyUrl ? p.UseCase : title, url: p.academyUrl || '/p/' + String(p.id).toLowerCase() + '/',")
    save(rel,js)

    def owned(url): return url==PREFIX or url.startswith(PREFIX+'/')
    rel = 'data/discovery-index.json'; d = json.loads(source(rel, args.publisher))
    d['lessons'] = [r for r in d['lessons'] if not owned(r['url'])]
    d['paths'] = [r for r in d['paths'] if not owned(r['url'])]
    rows = []
    for url, title, desc in pages:
        short = re.split(r'\s+[|·]\s+',title,maxsplit=1)[0]
        root = url.rstrip('/')==PREFIX
        rows.append(['Path' if root else 'Lesson', short, url, (NAME+' · '+desc)[:299]])
        if root:
            d['paths'].append({'slug':'vibe-coding','url':url,'title':NAME,'audience':'People building software with AI coding assistants','summary':desc,'outcome':'Plan, build and test an application.','keywords':'vibe coding academy natural language software development'})
        else:
            d['lessons'].append({'id':url.strip('/').replace('/','-'),'title':short,'level':'Self-paced','type':NAME,'url':url})
    d['academyPrompts']=[]
    prompt_file=academy/'prompts/catalog.json'
    if prompt_file.exists():
        for prompt in json.loads(prompt_file.read_bytes()):
            slug=re.sub(r'[^a-z0-9]+','-',prompt['category'].lower()).strip('-')
            dest=academy/'prompts'/slug/'index.html'
            if not dest.exists() and args.partial: continue
            if not re.fullmatch(r'[a-z0-9-]+',prompt['id']) or f'id="{prompt["id"]}"' not in dest.read_text('utf-8'):
                raise ValueError('Missing prompt fragment: '+prompt['id'])
            d['academyPrompts'].append({'id':prompt['id'],'Category':'Vibe Coding','Subcategory':prompt['category'],'UseCase':prompt['title'],'Difficulty':prompt['difficulty'],'Prompt':prompt['description'],'academyUrl':f'{PREFIX}/prompts/{slug}/#{prompt["id"]}'})
    save(rel,dump(d)); rows.append(['Glossary','vibe coding',GLOSSARY,TERM['simpleDefinition']]);
    rel = 'unified-shell/catalog/index.json'; catfile = args.shell / 'catalog/index.json' if args.preview else ROOT / rel
    if not catfile.exists() and args.shell: catfile = args.shell / 'catalog/index.json'
    catalog = json.loads(catfile.read_bytes()); catalog['rows'] = [r for r in catalog['rows'] if not owned(r[2]) and r[2] not in (GLOSSARY,'/ai-foundations/glossary/#vibe-coding')]+rows
    raw = json.dumps(catalog,ensure_ascii=False,separators=(',',':')).encode(); save(rel, raw)
    packed = bytearray(gzip.compress(raw,compresslevel=9,mtime=0)); packed[9]=255; save(rel+'.gz',bytes(packed))

    rel = 'sitemap.xml'; text = source(rel); nl = '\r\n' if '\r\n' in text else '\n'
    start,end='<!-- Vibe Coding Academy -->','<!-- End Vibe Coding Academy -->'
    text = re.sub(re.escape(start)+'.*?'+re.escape(end)+r'\r?\n','',text,flags=re.S)
    # Local, version-controlled XML only. Refuse DTDs before parsing.
    if '<!DOCTYPE' in text.upper(): raise ValueError('Unexpected sitemap DTD')
    entries = [BASE+p[0] for p in pages]; existing = {e.text for e in ET.fromstring(text).findall('.//{*}loc')}
    block = nl.join([start]+['  <url><loc>'+escape(url)+'</loc></url>' for url in entries if url not in existing]+[end,''])
    save(rel,one(text,'</urlset>',block+'</urlset>'))
    robots=source('robots.txt',args.publisher)
    if 'Sitemap: '+BASE+'/sitemap.xml' not in robots:
        save('robots.txt',one(robots,'Sitemap: https://prompts.digitransact.net/sitemap.xml','Sitemap: '+BASE+'/sitemap.xml'))
    rel = 'llms.txt'; text = source(rel); heading='## Vibe Coding Academy'
    section = heading+'\n\n'+'\n'.join(f'- [{title}]({BASE}{url}): {desc}' for url,title,desc in pages)+'\n'
    pattern = r'(?ms)^'+re.escape(heading)+r'\r?\n.*?(?=^## |\Z)'
    save(rel,re.sub(pattern,lambda _:section+'\n' if _.end()<len(text) else section,text) if re.search(pattern,text) else text.rstrip()+'\n\n'+section)
    print(f'{len(pages)} academy pages, {len(terms)} glossary terms, {len(catalog["rows"])} palette rows; changed: {changed}')
    if args.check and changed: raise SystemExit(1)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__); parser.add_argument('--publisher',type=Path); parser.add_argument('--shell',type=Path); parser.add_argument('--preview',type=Path,help='Emit integration files from pristine publisher/shell sources into a NEW scratch directory.'); parser.add_argument('--check',action='store_true'); parser.add_argument('--partial',action='store_true',help='Development only: permit a partially assembled academy.'); run(parser.parse_args())

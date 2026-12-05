"""Local-only integration smoke test. Chromium reads real files via request interception.
Usage: uv run --with playwright python scripts/test_vibe_discovery.py --publisher PATH --shell PATH
No browser request escapes the handler, including requests using production-looking URLs.
"""
import argparse
import gzip
import json
import mimetypes
import re
from collections import Counter

from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree as ET
from playwright.sync_api import expect, sync_playwright
from vibe_discovery import BASE, PREFIX, Head

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'http://127.0.0.1:38182'


def test(publisher, shell, chromium, preview=None):
    site = preview or ROOT
    def data(root, path): return json.loads((root / path).read_bytes())
    original = data(shell,'catalog/index.json')['rows']
    current = data(site,'unified-shell/catalog/index.json')['rows']
    assert current[:len(original)] == original, 'A legacy palette record or its order changed'
    assert len({r[2] for r in current}) == len(current), 'Duplicate command destinations'
    assert gzip.decompress((site/'unified-shell/catalog/index.json.gz').read_bytes()) == (site/'unified-shell/catalog/index.json').read_bytes()
    for key in ['lessons','paths']:
        old = data(publisher,'data/discovery-index.json')[key]; new = data(site,'data/discovery-index.json')[key]
        assert new[:len(old)]==old
    old=data(publisher,'data/ai-foundations-glossary.json'); assert data(site,'data/ai-foundations-glossary.json')[:-1]==old
    print('Baseline preservation: all original palette, glossary and homepage discovery records unchanged.')
    pages={}; titles=set(); descriptions=set(); missing_schema=[]
    for f in (ROOT/'vibe-coding').rglob('index.html'):
        html=f.read_text('utf-8'); h=Head(); h.feed(html)
        if 'noindex' in h.robots.lower(): continue
        assert h.canonical.rstrip('/')==BASE+'/'+f.parent.relative_to(ROOT).as_posix(),f
        assert h.title and h.title not in titles and h.desc and h.desc not in descriptions, f'Duplicate/missing metadata: {f}'
        assert len(re.findall(r'<h1\b',html,re.I))==1 and re.search(r'<main\b',html,re.I),f
        structured=[json.loads(s) for s in re.findall(r'<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',html,re.S|re.I)]
        if not any(isinstance(s,dict) and s.get('@type') and s.get('@context') for s in structured): missing_schema.append(f.parent.relative_to(ROOT).as_posix())
        titles.add(h.title); descriptions.add(h.desc); pages[h.canonical.removeprefix(BASE)]=h.title
    sitemap=(site/'sitemap.xml').read_bytes(); assert b'<!DOCTYPE' not in sitemap.upper()  # local-only XML, no DTDs
    locs=Counter(e.text.removeprefix(BASE) for e in ET.fromstring(sitemap).findall('.//{*}loc') if e.text.startswith(BASE+PREFIX))
    indexed=data(site,'data/discovery-index.json'); want=Counter(pages.keys())
    assert want==locs==Counter(x[2] for x in current if x[2].startswith(PREFIX))==Counter(x['url'] for k in ['paths','lessons'] for x in indexed[k] if x['url'].startswith(PREFIX)), 'Stale discovery index: run vibe_discovery.py'
    llms=(site/'llms.txt').read_text('utf-8'); assert all(f'({BASE}{url})' in llms for url in pages)
    print(f'{len(pages)} distinct canonical pages with unique metadata; sitemap, LLM index and both searches agree.')

    def intercept(route):
        u = urlsplit(route.request.url)
        if route.request.method!='GET': return route.abort()
        if route.request.url == 'https://digitransact-blog.netlify.app/shared/command-index.json':
            return route.fulfill(path=str(site/'unified-shell/catalog/index.json'),content_type='application/json',headers={'Access-Control-Allow-Origin':'*'})
        if u.netloc not in {'127.0.0.1:38182','digitransact.net'}: return route.abort()
        rel = unquote(u.path).strip('/')
        if '..' in rel.split('/') or ':' in rel or '\\' in rel: return route.abort()
        for base in ((ROOT,) if rel.startswith('vibe-coding') else (site,publisher)):
            path=base/rel
            if path.is_dir(): path=path/'index.html'
            if path.is_file(): return route.fulfill(path=str(path),content_type=mimetypes.guess_type(path)[0] or 'application/octet-stream')
        return route.fulfill(status=404,body='Not in local snapshot')

    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=chromium); context = browser.new_context(service_workers='block',viewport={'width':1100,'height':780}); context.route('**/*',intercept)
        page = context.new_page(); page.goto(ORIGIN+'/'); link = page.locator('.hv-dd-learn a[href="/vibe-coding/"]'); expect(link).to_have_count(1)
        query=page.locator('[data-discovery-input]').first; query.fill('vibe coding academy'); query.press('Enter'); result=page.locator('.discovery-path a').first
        expect(result).to_have_text('Vibe Coding Academy'); result.click(); expect(page.locator('h1')).to_contain_text('Vibe Coding')
        print('Homepage discovery: real search form returned the new path; result opened the local academy.')
        sample=indexed['academyPrompts'][0]; page.goto(ORIGIN+'/'); query.fill(sample['UseCase']); query.press('Enter'); hit=page.locator(f'.discovery-list a[href="{sample["academyUrl"]}"]'); expect(hit).to_have_count(1); hit.click(); expect(page.locator('details[open][id="'+sample['id']+'"] summary')).to_contain_text(sample['UseCase'])
        print(f'{len(indexed["academyPrompts"])} academy prompts indexed by the existing homepage search; an exact title opened its own brief.')
        page.goto(ORIGIN+'/'); query.fill('quarterly business review'); query.press('Enter'); expect(page.locator('.discovery-list a[href^="/p/"]').first).to_be_visible()
        page.goto(ORIGIN+'/ai-foundations/glossary/'); page.locator('#af-glossary-search').fill('vibe coding'); card=page.locator('[data-glossary-term]:visible'); expect(card).to_have_count(1); expect(card.locator('h3')).to_have_text('vibe coding')
        print('Glossary: existing search isolates the new definition.')
        for path,href in [('category/coding-development/','/vibe-coding/prompts/'),('paths/','/vibe-coding/learn/'),('paths/software-developers/','/vibe-coding/projects/'),('video-learning/','/vibe-coding/videos/')]:
            page.goto(ORIGIN+'/'+path); target=page.locator(f'main a[href="{href}"]'); expect(target).to_have_count(1); expect(page.locator('.hv-dd-learn a[href="/vibe-coding/"]')).to_have_count(1); target.click(); expect(page.locator('main h1')).to_be_visible(); assert urlsplit(page.url).path==href
        print('Native menu, Coding & Development, learning paths and video hub links verified.')
        page.set_viewport_size({'width':390,'height':844}); page.emulate_media(reduced_motion='reduce'); page.goto(ORIGIN+'/');
        for script in [shell/'shell.js', site/'unified-shell/workspaces.js', shell/'catalog/arrival.js', shell/'palette.js']:
            page.add_script_tag(path=str(script))
        expect(page.locator('#dt-global-header details').filter(has=page.locator('summary',has_text='Learn')).locator('a[href$="/vibe-coding/"]').first).to_have_text('Vibe Coding Academy')
        page.keyboard.press('Control+k'); search=page.locator('#dt-palette input[role=combobox]'); search.fill('path vibe coding academy'); expect(page.locator('#dt-palette-results .dtp-name').first).to_have_text('Vibe Coding Academy'); search.press('Enter');expect(page.locator('h1')).to_contain_text('Vibe Coding');
        print('Shared Learn menu + keyboard-operated command palette: actual shell and palette opened the indexed academy.')
        browser.close()
    assert not missing_schema, 'JSON-LD missing from public pages: '+', '.join(missing_schema)
    print('Structured data present on every indexed academy page.')

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('--publisher',type=Path,required=True); p.add_argument('--shell',type=Path,required=True); p.add_argument('--preview',type=Path); p.add_argument('--chromium',help='Optional existing Chromium/Chrome executable'); a=p.parse_args(); test(a.publisher,a.shell,a.chromium,a.preview)

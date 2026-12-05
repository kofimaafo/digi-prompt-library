"""Offline contract test; run python vibe-coding/videos/check.py from the repo root."""
import json
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

root = Path(__file__).resolve().parents[1]
load = lambda rel: json.loads((root / rel).read_text(encoding='utf-8'))
class Page(HTMLParser):
    def __init__(self, rel):
        super().__init__(); self.tags = []; self.feed((root / rel).read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs): self.tags.append((tag, dict(attrs)))
    def attrs(self, tag, key): return [a[key] for t, a in self.tags if t == tag and key in a]

def check():
    guides, sources, videos = map(load, ('tools/tutorials.json', 'tools/sources.json', 'videos/catalog.json'))
    slugs = {g['slug'] for g in guides}; assert len(slugs) == len(guides) == 19
    assert {s['slug'] for s in sources} == slugs
    assert all(s['status'] == 200 and len(s['sha256']) == 64 and s['excerpt'] for s in sources)
    ids = {v['id'] for v in videos}; assert len(ids) == len(videos)
    hub = Page('videos/index.html'); directory = Page('tools/index.html')
    assert set(hub.attrs('article','id')) == {v['topic'] for v in videos}
    assert set(hub.attrs('button','data-embed')) == {v['id'] for v in videos if v['embed']}
    for v in videos:
        assert date.fromisoformat(v['published']) <= date.fromisoformat(v['verified'][:10])
        assert v['watchHttp'] == 200 and v['playerStatus'] == 'OK'
        assert v['url'] in hub.attrs('a','href') and v['captions'] and 'transcriptControl' in v
    for slug in slugs:
        assert '/vibe-coding/tools/'+slug+'/' in directory.attrs('a','href')
        guide = Page('tools/'+slug+'/index.html'); links = guide.attrs('a','href')
        assert len(set(guide.attrs('article','id')) & {slug}) == 1
        assert all(s['requested'] in links for s in sources if s['slug'] == slug)
        assert '/vibe-coding/academy.css' in guide.attrs('link','href')
    print(f'PASS: {len(slugs)} guides, {len(sources)} official source records, {len(ids)} unique videos; catalog, links, metadata and consent controls agree.')
if __name__ == '__main__': check()

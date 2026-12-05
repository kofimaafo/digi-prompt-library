"""Run: uv run --no-project --python 3.12 --with playwright python qa_design.py"""
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from functools import partial
from playwright.sync_api import sync_playwright, expect
import json

root=Path(__file__).resolve().parents[3]
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome'); p=browser.new_page(viewport={'width':1440,'height':940}); errors=[];p.on('pageerror',lambda e:errors.append(str(e)))
    p.goto(f'http://127.0.0.1:{server.server_port}/vibe-coding/playground/design/')
    assert p.locator('#palette button').count()==19,'19 available component types'
    for b in p.locator('#palette button').all(): b.click()
    assert p.locator('#canvas .tile').count()>=19
    p.locator('#pageName').fill('Checkout');p.locator('#addPage').click();p.locator('#palette button').get_by_text('Payment',exact=False).first.click();p.locator('#screens').select_option(index=0)
    p.locator('#canvas .tile').first.click();p.locator('#text').fill('Fictional market');p.locator('#text').press('Tab');p.locator('#to').select_option(index=1)
    p.locator('#preview').click(); f=p.frame_locator('#viewer');f.get_by_role('link',name='Open Checkout').first.click();expect(f.get_by_role('heading',name='Checkout',exact=True)).to_be_visible();p.locator('#closePreview').click()
    p.locator('#save').click();p.reload();expect(p.locator('#canvas')).to_contain_text('Fictional market')
    for v in ('html','css','components','architecture','prompt','json'):
        p.locator('#format').select_option(v);assert p.locator('#output').input_value().strip();
        with p.expect_download() as d:p.locator('#download').click()
        assert d.value.failure() is None
    p.set_viewport_size({'width':360,'height':800});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');
    assert not p.evaluate("sessionStorage.getItem('dt-vcp-transfer-v1')")
    p.route('**/vibe-coding/playground/',lambda r:r.fulfill(body='Workspace transfer target',content_type='text/html'));p.locator('#apply').click();p.wait_for_url('**/vibe-coding/playground/');transfer=json.loads(p.evaluate("sessionStorage.getItem('dt-vcp-transfer-v1')"));assert transfer['kind']=='design' and set(transfer['files'])=={'index.html','styles.css','app.js','project.json'} and transfer['prompt'];assert not errors,errors
    browser.close()
server.shutdown();print('PASS: palette, edit, flows, preview, persistence, six downloads, mobile and explicit transfer')

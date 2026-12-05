"""Run: uv run --with playwright python tests/browser.py (Chrome installed)."""
import os, tempfile, threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[4]
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
threading.Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/vibe-coding/playground/briefs/'
try:
 with sync_playwright() as p:
  browser=p.chromium.launch(channel='chrome'); page=browser.new_page(viewport={'width':375,'height':800}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.goto(url);page.set_default_timeout(2500)
  page.get_by_role('button',name='Use fictional example').click()
  for i in range(4): page.get_by_role('button',name='Continue',exact=True).click()
  page.get_by_role('button',name='Generate brief pack').click();assert 'Kumasi' in page.locator('#prompt').input_value();assert page.locator('#document option').count()==14
  page.locator('#focus').select_option('Database Development');page.get_by_role('button',name='Regenerate prompt').click();assert 'reversible migration' in page.locator('#prompt').input_value();page.get_by_role('button',name='Assess prompt').click();assert '/ 100' in page.locator('#score').inner_text()
  page.locator('#command').select_option('DEBUG');page.locator('#template').fill('Compare the result with a fixture.');page.get_by_role('button',name='Expand command').click();assert 'Compare the result' in page.locator('#commandOutput').value if False else 'Compare the result' in page.locator('#commandOutput').input_value()
  for cb in page.locator('#checks input').all(): cb.check()
  page.locator('#decision').fill('Scope agreed');page.locator('#result').fill('Fixture reviewed');assert '1 / 9' in page.locator('#progress').inner_text();page.get_by_role('button',name='Save on this device').click();page.reload();page.get_by_role('button',name='Restore saved draft').click();assert '1 / 9' in page.locator('#progress').inner_text();assert 'Fixture reviewed'==page.locator('#result').input_value()
  assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert not errors,errors
  assert page.evaluate("sessionStorage.getItem('dt-vcp-transfer-v1')") is None
  page.route('**/vibe-coding/playground/',lambda route:route.fulfill(body='Workspace receiver boundary',content_type='text/plain'));page.get_by_role('button',name='Open in workspace').click();page.wait_for_url('**/playground/');payload=page.evaluate("JSON.parse(sessionStorage.getItem('dt-vcp-transfer-v1'))");assert len(payload['documents'])==14 and payload['kind']=='brief' and 'Scope agreed' not in str(payload)
  browser.close();print('PASS: mobile wizard, all outputs, analyser, custom command, stage evidence, restore and explicit handoff')
finally: server.shutdown()

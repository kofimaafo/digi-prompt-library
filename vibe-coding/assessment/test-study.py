"""Run: uv run --with playwright python vibe-coding/assessment/test-study.py (Chrome installed)."""
from functools import partial
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from threading import Thread
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
from playwright.sync_api import sync_playwright
WEB=Path(__file__).resolve().parents[2]; V=WEB/'vibe-coding'; owned=[p for d in ('learn','projects','assessment') for p in (V/d).rglob('index.html')]
class Audit(HTMLParser):
 def handle_starttag(self,t,at):
  a=dict(at)
  for key in ('src','href'):
   route=urlsplit(a.get(key,''));
   if route.netloc or not route.path.startswith('/'):continue
   path=WEB/unquote(route.path).strip('/'); assert path.exists(),(self.page,route.path)
for path in owned:
 audit=Audit();audit.page=path;audit.feed(path.read_text(encoding='utf8'))
assert len(owned)==75,len(owned)
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*args):pass
srv=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(WEB)));Thread(target=srv.serve_forever,daemon=True).start();origin=f'http://127.0.0.1:{srv.server_port}';prefix=origin+'/vibe-coding/'
with sync_playwright() as pw:
 b=pw.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':360,'height':780});pg=c.new_page();errors=[];pg.on('pageerror',lambda err:errors.append(str(err)));pg.goto(prefix+'assessment/');assert pg.locator('#issuer').is_hidden();pg.locator('#snippet').fill('<input>');pg.locator('[data-kind=challenge] button').click();assert 'Not yet' in pg.locator('[data-kind=challenge] [role=status]').inner_text();pg.locator('#snippet').fill('<label for="amt">Amount in GHS</label><input id="amt" type="number" required min="0">');pg.locator('[data-kind=challenge] button').click();assert 'Check passed' in pg.locator('[data-kind=challenge] [role=status]').inner_text();syll=pg.evaluate('StudyRubric.syllabus');lookup={p.parent.name:p for p in owned}
 def visit(key): pg.goto(origin+'/'+lookup[key].parent.relative_to(WEB).as_posix()+'/')
 for i,(key,ans) in enumerate(syll['lessons']):
  visit(key);pg.locator('#observation').fill('I compared the fixture result with the specified acceptance rule.');radio=pg.locator('input[type=radio]');
  if i==0:
   radio.nth(1-ans).check();pg.locator('[data-save]').click();assert 'Not yet' in pg.locator('[role=status]').inner_text()
  radio.nth(ans).check();pg.locator('[data-save]').click();assert 'Check passed' in pg.locator('[role=status]').inner_text();
 for i in (0,5,10):
  visit(syll['projects'][i]);pg.locator('#artifact').fill('My local prototype renders the required output from fictional rows.');pg.locator('#result').fill('The missing row showed the expected fallback in the preview.');pg.locator('[data-save]').click();assert 'Check passed' in pg.locator('[role=status]').inner_text()
 visit('responsible-vibe-coding');
 for d in pg.locator('main>details').all():
  d.locator('summary').click();d.locator('textarea').fill('I reviewed the fictional fixture and documented the observed safeguard.');d.locator('button').click();assert 'Check passed' in d.locator('[role=status]').inner_text();d.locator('summary').click()
 pg.goto(prefix+'assessment/');assert '50/50' in pg.locator('#counts').inner_text();assert pg.locator('#issuer').is_hidden();fields=pg.locator('[data-kind=capstone] textarea');
 for f in fields.all():f.fill('The same repeated evidence must not unlock the record.')
 pg.locator('[data-kind=capstone] button').click();assert 'distinct' in pg.locator('[data-kind=capstone] [role=status]').inner_text();assert pg.locator('#issuer').is_hidden()
 for f in fields.all():f.fill('I recorded a separate fictional observation for '+f.get_attribute('id')+' in the local demo.')
 pg.locator('[data-kind=capstone] button').click();pg.reload();assert pg.locator('#issuer').is_visible();assert pg.locator('#badges li').count()==7;assert pg.evaluate('document.documentElement.scrollWidth<=innerWidth');pg.locator('#alias').fill('Practice Alias');pg.emulate_media(media='print');pg.evaluate("window.print=()=>{window.proof={sheet:document.querySelector('#sheet').innerText,hidden:getComputedStyle(document.querySelector('#progress')).display}}")
 pg.evaluate("document.querySelector('#print').click()");proof=pg.evaluate('window.proof');assert 'Practice Alias' in proof['sheet'] and 'Not accredited' in proof['sheet'] and proof['hidden']=='none';assert pg.locator('#sheet').is_hidden();pg.emulate_media(media='screen');pg.evaluate("localStorage.setItem('unrelated-demo','keep')");pg.locator('main>details summary').click();pg.once('dialog',lambda dialog:dialog.accept());pg.locator('#erase').click();pg.wait_for_load_state();assert pg.locator('#issuer').is_hidden();assert pg.evaluate("localStorage.getItem('unrelated-demo')")=='keep';assert not errors,errors;b.close()
srv.shutdown();print('PASS: 75 static pages and local link targets; 50 lesson quizzes including rejected answer; all 12 responsibility checks; 3 project tiers; negative/positive coding and capstone gates; reload, seven badges, narrow layout, local print isolation, scoped erase; no page errors.')

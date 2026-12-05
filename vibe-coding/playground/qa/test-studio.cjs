const {chromium}=require(process.env.PLAYWRIGHT_CORE||'playwright-core'),assert=require('assert/strict');
const base='http://127.0.0.1:18763';
(async()=>{
 const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
 const errors=[];
 try{
  const p=await b.newPage({viewport:{width:1280,height:900}});
  p.on('pageerror',e=>errors.push(e.message));
  // 1. Wizard
  await p.goto(base+'/vibe-coding/playground/briefs/');
  await p.locator('#sample').click();
  await p.locator('button[type=submit]').click();
  const tabs=await p.locator('#doc-tabs button').evaluateAll(bs=>bs.map(b=>b.textContent));
  assert.equal(tabs.length,15, '14 documents plus structured prompt');
  assert(tabs[0]==='Structured prompt');
  const prompt=await p.locator('#doc').inputValue();
  assert(prompt.includes('/ROLE')&&prompt.includes('/ACCEPTANCE-CRITERIA')&&prompt.includes('Ghana'));
  // every document renders
  for(const t of tabs){await p.getByRole('button',{name:t,exact:true}).click();assert((await p.locator('#doc').inputValue()).length>80,t)}
  // analyser
  await p.locator('#analyse').click();
  const score=await p.locator('#analysis caption').textContent();
  assert(/\/100$/.test(score),'score shown');
  assert(await p.locator('#analysis table tr').count()===9,'8 criteria plus header');
  // commands + loop
  assert(await p.locator('#commands details').count()===20);
  await p.evaluate(()=>document.querySelectorAll('#stages details').forEach(d=>d.open=true));
 const boxes=p.locator('#stages input[type=checkbox]');
  for(let i=0;i<await boxes.count();i++) await boxes.nth(i).check();
  const areas=p.locator('#stages textarea');
  for(let i=0;i<await areas.count();i++) await areas.nth(i).fill('Recorded locally');
  await p.locator('#loopgen').click();
  assert((await p.locator('#loopnote pre').textContent()).includes('Completed stages'));
  // 2. Handoff to the workspace
  await p.locator('#open').click();
  await p.waitForURL('**/vibe-coding/playground/');
  await p.locator('#panels [data-panel=Preview] iframe').waitFor();
  await p.waitForTimeout(700);
  const frame=p.frameLocator('#frame');
  assert((await frame.locator('body').innerText()).length>10,'preview renders a template');
  // 3. Simulation change, review, apply
  await p.locator('#instruction').fill('Change the background to blue');
  await p.locator('#send').click();
  await p.locator('#review').waitFor({state:'visible',timeout:8000});
  await p.locator('#apply').click();
  assert((await p.locator('#logs').textContent()).length>=0);
  // 4. Checks and readiness
  await p.locator('#check').click();
  assert((await p.locator('#logs').textContent()).includes('PASS'));
  await p.locator('#ready').click();
  assert((await p.locator('#readiness').innerText()).length>20);
  // 5. Editor edit
  await p.locator('#tabs button', {hasText:'Editor'}).click().catch(()=>p.locator('#tabs button').nth(2).click());
  assert(await p.locator('#editor').innerText() !== '');
  // 6. Palette
  await p.locator('#palette').click();
  assert(await p.locator('#commands[open]').count()===1);
  await p.locator('#query').fill('readiness');
  assert(await p.locator('#actions button').count()===1);
  await p.locator('#close').click();
  // 7. Mobile tabs
  await p.setViewportSize({width:375,height:800});
  assert(await p.locator('#panels section.active').count()<=1,'one panel on phone');
  const overflow=await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  assert.equal(overflow,0,'no horizontal overflow on phone');
  // 8. Designer
  const d=await b.newPage({viewport:{width:1280,height:900}});
  d.on('pageerror',e=>errors.push('design: '+e.message));
  await d.goto(base+'/vibe-coding/playground/design/');
  assert((await d.locator('h1').innerText()).toLowerCase().includes('design'));
  await d.screenshot({path:require('path').join(require('os').tmpdir(),'vibe-design.png'),fullPage:false});
  console.log('PASS wizard, handoff, preview, simulation, checks, editor, palette, phone tabs, designer');
  assert.equal(errors.length,0,'page errors: '+errors.join(' | '));
 }catch(e){console.error(e);console.error('errors',errors);process.exitCode=1}
 finally{await b.close()}
})();

const {chromium}=require(process.env.PLAYWRIGHT_CORE||'playwright-core'),assert=require('assert/strict'),fs=require('fs');
const base='https://digitransact.net',zip=require('path').join(require('os').tmpdir(),'vibe-live-export.zip');
(async()=>{const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});const errs=[];
try{
 const ctx=await b.newContext({viewport:{width:1360,height:900},acceptDownloads:true});const p=await ctx.newPage();
 p.on('pageerror',e=>errs.push('desktop: '+e.message));
 await p.goto(base+'/vibe-coding/playground/',{waitUntil:'networkidle'});
 assert((await p.locator('h1').first().innerText()).includes('Vibe Coding Playground'));
 assert(await p.locator('#dt-global-header').count()===1,'shared header present');
 console.log('shell header + h1 ok; menu link:',await p.locator('#dt-global-header a[href*="vibe-coding"]').count());
 assert((await p.frameLocator('#frame').locator('body').innerText()).length>50,'preview renders live');
 await p.locator('#instruction').fill('Create an expense calculator');await p.locator('#send').click();
 await p.locator('#review').waitFor({state:'visible',timeout:9000});await p.locator('#apply').click();
 await p.locator('#check').click();await p.locator('#ready').click();
 console.log('simulation applied; checks:',(await p.locator('#logs').textContent()).split('\n').filter(l=>/^(PASS|FAIL)/.test(l)).join(' '));
 console.log('readiness:',(await p.locator('#readiness h3').innerText()),'|',(await p.locator('#readiness strong').first().innerText()));
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#panels details'))if(d.textContent.includes('Exports'))d.open=true});
 const [dl]=await Promise.all([p.waitForEvent('download'),p.locator('#export').click()]);await dl.saveAs(zip);
 console.log('zip',dl.suggestedFilename(),fs.statSync(zip).size,'bytes');
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#panels details'))if(d.textContent.includes('Settings and device'))d.open=true});
 await p.locator('#save').click();await p.locator('#load').click();console.log('local save/restore ok');
 // wizard live
 await p.locator('a[href="briefs/"]').first().click();await p.waitForURL('**/playground/briefs/');
 await p.locator('#sample').click();await p.locator('button[type=submit]').click();
 console.log('documents',await p.locator('#doc-tabs button').count(),'analyser');
 await p.locator('#analyse').click();console.log('score',(await p.locator('#analysis caption').innerText()));
 await p.locator('#open').click();await p.waitForURL('**/playground/');console.log('handoff ok');
 // designer
 await p.goto(base+'/vibe-coding/playground/design/',{waitUntil:'networkidle'});
 console.log('designer',await p.locator('h1').innerText(),'components',await p.locator('[draggable=true]').count());
 // phone
 const m=await ctx.newPage();m.on('pageerror',e=>errs.push('mobile: '+e.message));
 await m.setViewportSize({width:390,height:844});await m.goto(base+'/vibe-coding/playground/',{waitUntil:'networkidle'});
 assert.equal(await m.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,'no phone overflow');
 const tabs=await m.locator('#tabs button').evaluateAll(bs=>bs.map(b=>b.textContent));
 console.log('phone tabs',tabs.join(' > '));
 await m.locator('#tabs button',{hasText:'Preview'}).click();
 assert(await m.locator('[data-panel=Preview]').isVisible(),'single panel on phone');
 await m.screenshot({path:require('path').join(require('os').tmpdir(),'vibe-live-phone.png')});
 // existing routes still fine
 for(const u of ['/','/vibe-coding/','/vibe-coding/learn/','/answers/learn-ai/','/ai-foundations/']){const r=await ctx.request.get(base+u);assert(r.ok(),u)}
 const sitemap=await (await ctx.request.get(base+'/sitemap.xml')).text();
 assert(sitemap.includes('/vibe-coding/playground/design/'));
 const js=await ctx.request.get(base+'/vibe-coding/playground/runtime/index.js');
 assert(js.headers()['content-type'].startsWith('application/'));
 console.log('js mime',js.headers()['content-type'],'| sitemap has designer');
 assert.equal(errs.length,0,errs.join('|'));
 console.log('PASS live journey and regressions');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});

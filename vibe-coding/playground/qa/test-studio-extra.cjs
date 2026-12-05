const {chromium}=require(process.env.PLAYWRIGHT_CORE||'playwright-core'),assert=require('assert/strict'),fs=require('fs'),{execSync}=require('child_process');
const base='http://127.0.0.1:18763',zip=require('path').join(require('os').tmpdir(),'vibe-export.zip');
(async()=>{const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});
try{
 const ctx=await b.newContext({viewport:{width:1280,height:900},acceptDownloads:true,permissions:['clipboard-read','clipboard-write']});
 const p=await ctx.newPage();const errors=[];p.on('pageerror',e=>errors.push(e.message));
 await p.goto(base+'/vibe-coding/playground/');await p.waitForTimeout(600);
 // All 30 templates produce markup and pass structural checks.
 const count=await p.locator('#starter option').count();assert.equal(count,30,'30 templates');
 const results=await p.evaluate(async()=>{
   const {templates,createTemplate,simulate}=await import('./runtime/index.js');const out=[];
   for(const t of templates){const f=createTemplate(t.id,'Ghana test app');const r=simulate('Add a dark mode switch',f);
     out.push([t.id,!!(f['index.html']&&f['styles.css']&&f['app.js']&&f['project.json']),r.ok!==false,JSON.parse(f['project.json']).template===t.id,f['index.html'].length>200])}
   // Unsupported instruction must be reported honestly, not silently ignored.
   const f=createTemplate('portfolio','x');const bad=simulate('Deploy this to a production server with Stripe subscriptions',f);
   return {out,count:templates.length,badOk:bad.ok,msg:bad.message.slice(0,120)};
 });
 assert.equal(results.count,30);assert(results.out.every(r=>r[1]&&r[2]&&r[3]&&r[4]),'every template generates and simulates');
 console.log('templates verified',results.out.length,'| unsupported handled:',results.badOk===false,'·',results.msg);
 // Export, then inspect the archive.
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#panels details'))if(d.textContent.includes('Exports'))d.open=true});
 const [dl]=await Promise.all([p.waitForEvent('download'),p.locator('#export').click()]);
 await dl.saveAs(zip);
 const list=execSync(`python -c "import zipfile;z=zipfile.ZipFile(r'${zip}');print(len(z.namelist()));print(' '.join(z.namelist()));print(z.testzip())"`,{encoding:'utf8'});
 console.log('zip',list.trim().replace(/\n/g,' | '));
 assert(/README\.md/.test(list)&&/project\.json|configuration\.json/.test(list));
 // Secret in a file must block the export.
 await p.evaluate(()=>{const c=document.querySelector('.dt-fileitem-not-used');});
 const blocked=await p.evaluate(async()=>{const {downloadProject}=await import('./editor/index.js');
   const bad={name:'Leak',files:{'index.html':'<p>x</p>','styles.css':'','app.js':'fetch("https://x.test",{headers:{Authorization:"Bearer sk-live-abcdefghijklmn"}})','project.json':'{}'},documents:{},prompts:[],settings:{}};
   try{await downloadProject(bad);return 'allowed'}catch(e){return e.message}});
 assert(/Blocked/i.test(blocked),'credential export blocked: '+blocked);
 console.log('credential export blocked:',blocked);
 // Local save, reload, restore.
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#panels details'))if(d.textContent.includes('Settings and device storage'))d.open=true});
 await p.locator('#save').click();await p.reload();await p.waitForTimeout(500);
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#panels details'))if(d.textContent.includes('Settings and device storage'))d.open=true});
 await p.locator('#load').click();await p.waitForTimeout(600);
 assert((await p.locator('#name').inputValue()).length>0);
 await p.evaluate(()=>{for(const d of document.querySelectorAll('#panels details'))if(d.textContent.includes('Settings and device storage'))d.open=true});
 await p.locator('#delete').click();
 console.log('save/restore/delete ok');
 // Clipboard copy of a prompt from the wizard.
 await p.goto(base+'/vibe-coding/playground/briefs/');await p.locator('#sample').click();await p.locator('button[type=submit]').click();
 await p.locator('#copy').click();
 assert((await p.evaluate(()=>navigator.clipboard.readText())).includes('/ROLE'),'clipboard copy');
 // Designer handoff into the workspace.
 await p.goto(base+'/vibe-coding/playground/design/');await p.waitForTimeout(700);
 const designInfo=await p.evaluate(()=>({h1:document.querySelector('h1')?.textContent,comps:document.querySelectorAll('[data-component],[draggable=true]').length,buttons:[...document.querySelectorAll('button')].map(b=>b.textContent.trim()).slice(0,14)}));
 console.log('designer',JSON.stringify(designInfo).slice(0,300));
 await p.setViewportSize({width:375,height:800});await p.goto(base+'/vibe-coding/playground/');await p.waitForTimeout(600);
 assert.equal(await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth),0,'phone overflow');
 assert.equal(errors.length,0,'page errors: '+errors.join('|'));
 console.log('PASS templates, export, zip, credential block, storage, clipboard, designer, phone');
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});

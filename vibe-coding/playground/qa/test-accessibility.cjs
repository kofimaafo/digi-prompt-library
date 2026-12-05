const {chromium}=require(process.env.PLAYWRIGHT_CORE||'playwright-core'),assert=require('assert/strict'),fs=require('fs');
const axe=fs.readFileSync(process.env.AXE_CORE||require.resolve('axe-core/axe.min.js'),'utf8');
const base='http://127.0.0.1:18763',pages=['/vibe-coding/playground/','/vibe-coding/playground/briefs/','/vibe-coding/playground/design/'];
(async()=>{const b=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe'});let bad=0;
try{for(const theme of ['light','dark'])for(const width of [375,1440])for(const url of pages){
 const ctx=await b.newContext({viewport:{width,height:860},colorScheme:theme,bypassCSP:true});const p=await ctx.newPage();
 await p.goto(base+url);await p.waitForTimeout(900);await p.addScriptTag({content:axe});
 // Open closed disclosures so their controls are measured too.
 await p.evaluate(()=>document.querySelectorAll('details').forEach((d,i)=>{if(i<3)d.open=true}));
 const r=await p.evaluate(async()=>await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']}}));
 const serious=r.violations.filter(v=>['serious','critical'].includes(v.impact));
 console.log(url,theme,width,'violations',r.violations.length,'serious',serious.length,serious.map(v=>v.id+':'+v.nodes.length).join(','));
 if(serious.length){bad++;console.log('   all:',r.violations.map(v=>v.id+'/'+v.impact).join(', '));for(const v of serious)console.log('   ·',v.id,v.help,'->',v.nodes[0].target.join(' '),'|',v.nodes[0].failureSummary?.split('\n')[1])}
 await ctx.close()}
 console.log(bad?'FAIL':'PASS axe: no serious or critical issues in two themes and two widths on three pages');
 assert.equal(bad,0);
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});

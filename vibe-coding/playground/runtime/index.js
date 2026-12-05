import {catalog,extras} from './catalog.js';
import {bindDemo} from './actions.js';
export const templates=Object.freeze(catalog.map(({id,name})=>Object.freeze({id,name})));
export const library=new Map([...catalog,...extras].map(x=>[x.id,x]));
export const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
export const trailer='\n// Portable starter library (fixed in restricted preview).\n'+bindDemo.toString()+'\n';
export const css=`body { font-family: system-ui; line-height: 1.55; color: #193e47; background-color: #eef6f4; margin: 0; padding: 16px; }
main { max-width: 640px; margin: auto; }
header, section { background-color: #ffffff; padding: 20px; margin: 0 0 14px; border-radius: 12px; }
h1, h2, p { margin: 0 0 10px; }
.kicker { color: #16695d; font-size: 13px; font-weight: 700; letter-spacing: 1px; }
label, input, select, button { display: block; }
label { font-weight: 600; }
input, select { color: #193e47; background-color: #ffffff; width: 100%; padding: 10px; margin: 4px 0 12px; border: 1px solid #708789; border-radius: 6px; box-sizing: border-box; }
button { background-color: #146051; color: white; border: 0; border-radius: 6px; padding: 10px 16px; font-size: 16px; }
.result { white-space: pre-line; margin: 12px 0; }
.dark, .dark header, .dark section { background-color: #152c36; color: #f3fbfb; }
.dark .kicker { color: #a9e6d3; }
`;
export function block(spec,prefix){let controls=spec.fields.map(([label,value,opts],i)=>{const id=prefix+'-f'+i;return `<label for="${id}">${esc(label)}</label>\n`+(opts?`<select id="${id}">${opts.map(o=>`<option>${esc(o)}</option>`).join('')}</select>`:`<input id="${id}" type="${typeof value==='number'?'number':'text'}" value="${esc(value)}">`);}).join('\n');return `<section id="${prefix}">\n<h2>${esc(spec.name)}</h2>\n<p>${esc(spec.setting)}</p>\n${controls}\n<button type="button" id="${prefix}-run">${esc(spec.action)}</button>\n<p class="result" id="${prefix}-out" aria-live="polite">Ready to try.</p>\n</section>`;}
export function simulate(instruction,files){
 const fail=message=>({ok:false,message,files});
 if(typeof instruction!=='string'||instruction.length>300)return fail('Use one short practice instruction at a time.');
 const q=instruction.trim().toLowerCase().replace(/[.!?]$/,'').replace(/\s+/g,' ');
 const next={...files}; if(!['index.html','app.js','styles.css','project.json'].every(k=>typeof next[k]==='string'&&next[k].length<=65536))return fail('Restore the four starter files (64 KiB text limit per file).');
 let change=''; const colors={blue:'#dcecff',green:'#e0f3e7',red:'#ffe3e3',purple:'#efe3ff',white:'#ffffff',black:'#121821'};
 const color=q.match(/^(?:change|set|make) (?:the )?background(?: colou?r)? (?:to )?(blue|green|red|purple|white|black)$/);
 if(color){change='Updated the preview background to '+color[1]+'.';next['styles.css']+='\nbody { background-color: '+colors[color[1]]+'; }\n';}
 else if(/^(?:make (?:the |this )?(?:application|app|page) mobile[- ]friendly|add (?:a )?responsive layout)$/.test(q)){next['styles.css']+='\nmain { width: 100%; box-sizing: border-box; }\nsection { padding: 12px; }\nbutton { width: 100%; min-height: 44px; }\n';change='Applied fluid sizing and full-width touch controls.';}
 else {const actions=[[/^(?:create|add|build) (?:a )?login (?:page|form|screen)$/,'login'],[/^(?:add|create) (?:a )?(?:navigation menu|navbar)$/,'navigation'],[/^(?:add|create) (?:a )?customer registration form$/,'registration'],[/^(?:create|add|build) (?:a )?sales (?:analytics )?dashboard$/,'sales'],[/^(?:add|create) (?:a )?dark mode (?:switch|toggle)$/,'theme'],[/^(?:create|add|build) (?:an? )?expense calculator$/,'expenses']];
 const id=actions.find(([re])=>re.test(q))?.[1];if(!id)return fail('Unsupported by the offline simulator. Try “Add a navigation menu”, “Add a dark mode switch”, or “Change the background to blue”. Nothing changed.');
 const prefix='exercise-'+id;if(next['index.html'].includes('id="'+prefix+'"'))return fail('This exercise is already on the page.');
 if(!next['index.html'].includes('</main>'))return fail('Restore the closing </main> before adding an exercise.');
 next['index.html']=next['index.html'].replace('</main>',()=>block(library.get(id),prefix)+'\n</main>');next['app.js']='bindDemo("'+id+'", "'+prefix+'");\n'+next['app.js'];if(!next['app.js'].endsWith(trailer))return fail('Restore the fixed starter library in app.js before adding interactive exercises.');change='Added '+library.get(id).name+' as a local practice section.';}
 if(Object.values(next).some(x=>typeof x==='string'&&x.length>65536))return fail('This change would exceed the 64 KiB file limit.');return {ok:true,message:change,files:next};
}
export function createTemplate(id,name){const spec=library.get(id);if(!spec)throw new Error('Unknown starter template.');const title=String(name||spec.name).trim().slice(0,100)||spec.name;return {'index.html':`<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>${esc(title)}</title><link rel="stylesheet" href="styles.css"></head><body>\n<main><header><p class="kicker">DIGITRANSACT · PRACTICE STUDIO</p><h1>${esc(title)}</h1><p>Fictional frontend prototype. Session only; no connected services.</p></header>\n${block(spec,'demo')}\n</main>\n<script src="app.js"></script></body></html>`, 'styles.css':css,'app.js':`// Edit the statement below. Reload the preview after changes.\nbindDemo("${id}", "demo");\nconsole.log("Starter ready");\n`+trailer,'project.json':JSON.stringify({name:title,template:id,mode:'frontend-simulation',currency:'GHS',locale:'en-GH'},null,2)};}

// Render a project into an opaque, script-only sandbox. Relative asset links become inline
// blocks so nothing is fetched, and a restrictive CSP blocks network, forms and framing.
const listeners=new WeakMap();
const POLICY="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data: 'unsafe-inline'; font-src data:; connect-src 'none'; form-action 'none'; frame-src 'none'; base-uri 'none'";
const BRIDGE=`<script>(function(){var p=parent;function send(m){try{p.postMessage({vcp:String(m).slice(0,800)},'*')}catch(e){}}['log','info','warn','error'].forEach(function(k){var o=console[k];console[k]=function(){send(k+': '+Array.prototype.map.call(arguments,String).join(' '));o.apply(console,arguments)}});window.addEventListener('error',function(e){send('error: '+(e.message||'Script error'))});window.addEventListener('unhandledrejection',function(e){send('error: '+String(e.reason))})})();<\/script>`;
export function render(frame,files,onLog=()=>{}){
 if(!frame||typeof frame.srcdoc!=='string')throw Error('Preview frame unavailable.');
 const html=String(files?.['index.html']??''),css=String(files?.['styles.css']??''),js=String(files?.['app.js']??'');
 if(html.length+css.length+js.length>120000)throw Error('Project is too large to preview.');
 let doc=html
  .replace(/<link\b[^>]*href=["']?styles\.css["']?[^>]*>/gi,()=>'<style>'+css.replace(/<\/style/gi,'<\/style')+'</style>')
  .replace(/<script\b[^>]*src=["']?app\.js["']?[^>]*>\s*<\/script>/gi,()=>'<script>'+js.replace(/<\/script/gi,'<\/script')+'<\/script>');
 if(!/<style[\s>]/i.test(doc)&&css)doc=doc.replace(/<\/head>/i,'<style>'+css.replace(/<\/style/gi,'<\/style')+'</style></head>');
 if(!/<script[\s>]/i.test(doc)&&js)doc=doc.replace(/<\/body>/i,'<script>'+js.replace(/<\/script/gi,'<\/script')+'<\/script></body>');
 const meta='<meta http-equiv="Content-Security-Policy" content="'+POLICY+'"><meta name="referrer" content="no-referrer">';
 doc=/<head[^>]*>/i.test(doc)?doc.replace(/<head[^>]*>/i,m=>m+meta+BRIDGE):'<!doctype html><html><head>'+meta+BRIDGE+'</head><body>'+doc+'</body></html>';
 if(!listeners.has(frame)){const handler=e=>{if(e.source!==frame.contentWindow||typeof e.data?.vcp!=='string')return;onLog(e.data.vcp)};window.addEventListener('message',handler);listeners.set(frame,handler)}
 frame.srcdoc=doc;return doc.length;
}

import {names} from './source.js';
// Portable project data is deliberately allowlisted; never serialize the workspace wholesale.
export function packageEntries(p){const entries=[];const add=(path,text)=>entries.push({path,text:String(text??'')});
 for(const name of names)if(typeof p.files?.[name]==='string')add(name,p.files[name]);
 (p.prompts||[]).forEach((v,i)=>{if(typeof v==='string')add(`prompts/prompt-${i+1}.txt`,v)});
 Object.entries(p.documents||{}).forEach(([title,v],i)=>{if(typeof v==='string')add(`documents/document-${i+1}.md`,`# ${title}\n\n${v}`)});
 const settings={};for(const k of ['theme','learningMode','mode','language']){const v=p.settings?.[k];if(typeof v==='string'&&/^[a-z -]{1,32}$/i.test(v))settings[k]=v}
 add('configuration.json',JSON.stringify({name:p.name||'Untitled',settings,sourceFiles:entries.map(x=>x.path).filter(n=>names.includes(n))},null,2));
 if(p.checks?.length)add('checks.json',JSON.stringify(p.checks.map(({name,passed,detail})=>({name,passed:passed===true,detail})),null,2));
 add('README.md',`# ${p.name||'Untitled'}\n\nExported from the DigiTransact AI Vibe Coding Playground.\n\n## Setup\n1. Extract the ZIP into a new folder.\n2. Inspect the source files in a text editor before opening any HTML.\n3. For a trusted static prototype, open index.html in a browser. Keep styles.css and app.js alongside it if referenced. The playground's restricted preview does not apply outside the playground.\n\nNo build tools are required for plain HTML, CSS and JavaScript. Plans, prompts and JSON specifications do not provision servers, databases, authentication or payment services. No deployment is performed.\n\n## Contents\nSource files are at the root. Saved prompts and documents are numbered in their own folders when present. configuration.json contains portable settings. Recorded checks, if present, are not independent verification. Private settings, local history and version snapshots are intentionally excluded. Review all contents before sharing.\n`);return entries;
}
const rules=[
 ['private key or provider credential',/-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|\b(?:sk-[A-Za-z0-9_-]{12,}|(?:gh[pousr]_|github_pat_|xox[baprs]-|AKIA|ASIA|AIza)[A-Za-z0-9_-]{12,}|eyJ[\w-]+\.eyJ[\w-]+\.[\w-]+)/i],
 ['credential or private configuration',/(?:[\w-]*(?:password|passwd|secret|token|api[_-]?key|access[_-]?key|private[_-]?key|database[_-]?url|connection[_-]?string|credential)[\w-]*)["']?\s*[:=]\s*(?:["'][^"'\n]+["']|[^\s,;}<>"']+)|\bBearer\s+[\w.+/=-]{6,}|\w+:\/\/[^\s/:@]+:[^\s/@]+@/i],
 ['private file or embedded data',/(?:[A-Z]:[\\/](?:Users|Documents and Settings)[\\/]|\/(?:Users|home)\/[^\s/]+\/|data:[\w+./-]+;base64,)/i],
 ['personal contact or identifier',/[\w.%+-]+@[\w.-]+\.[a-z]{2,}|\bGHA-\d{9}-\d\b|\b\d{3}-\d{2}-\d{4}\b|(?:\+233|\b0)[ -]?[25]\d(?:[ -]?\d){7}\b|\+\d(?:[\s().-]*\d){8,14}\b|\b(?:\d[ -]?){13,18}\d\b/i]
];
export function risk(s){for(const [name,re]of rules)if(re.test(s))return name;return ''}
const enc=new TextEncoder(),table=Uint32Array.from({length:256},(_,n)=>{for(let i=0;i<8;i++)n=n&1?0xedb88320^(n>>>1):n>>>1;return n>>>0});
function crc(bytes){let n=0xffffffff;for(const v of bytes)n=table[(n^v)&255]^(n>>>8);return(n^0xffffffff)>>>0}
function record(fields){const b=new Uint8Array(fields.reduce((s,[size])=>s+size,0)),v=new DataView(b.buffer);let p=0;for(const [size,n] of fields){if(size===2)v.setUint16(p,n,true);else v.setUint32(p,n,true);p+=size}return b}
export function zip(entries){if(entries.length>2000)throw Error('Export limit: 2,000 files.');let offset=0,centralSize=0;const local=[],central=[];
 for(const {path,text} of entries){if(risk(text)||risk(path))throw Error('Blocked: review flagged content.');const name=enc.encode(path),bytes=enc.encode(text);if(offset+bytes.length>16*1024*1024)throw Error('Export limit: 16 MiB.');const shared=[[2,20],[2,0x800],[2,0],[2,0],[2,0x21],[4,crc(bytes)],[4,bytes.length],[4,bytes.length],[2,name.length],[2,0]];const h=record([[4,0x04034b50],...shared]),c=record([[4,0x02014b50],[2,20],...shared,[2,0],[2,0],[2,0],[4,0],[4,offset]]);local.push(h,name,bytes);central.push(c,name);offset+=h.length+name.length+bytes.length;centralSize+=c.length+name.length}
 return new Blob([...local,...central,record([[4,0x06054b50],[2,0],[2,0],[2,entries.length],[2,entries.length],[4,centralSize],[4,offset],[2,0]])],{type:'application/zip'});
}

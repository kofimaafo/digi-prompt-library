// Public wire contract. No credentials, configuration or project state here.
export const names=Object.freeze(['index.html','styles.css','app.js','project.json']);
const utf8=new TextEncoder();
export const bytes=s=>utf8.encode(s).length;
const record=o=>o!==null && typeof o==='object' && !Array.isArray(o) && [Object.prototype,null].includes(Object.getPrototypeOf(o));
const exact=(o,keys)=>record(o)&&Object.keys(o).length===keys.length&&keys.every(k=>Object.hasOwn(o,k));
const text=(s,max)=>typeof s==='string' && s.length<=max && bytes(s)<=max && !s.includes('\0');
function fileSet(o,all){
 if(!record(o)||(all&&!exact(o,names))) return false;
 let total=0;
 return Object.entries(o).every(([k,v])=>names.includes(k)&&text(v,16384)&&(total+=bytes(v))<=32768);
}
export const validRequest=o=>exact(o,['consent','instruction','files'])&&o.consent===true&&text(o.instruction,6144)&&Boolean(o.instruction.trim())&&fileSet(o.files,true);
export const validDraft=o=>exact(o,['message','files'])&&text(o.message,8192)&&Boolean(o.message.trim())&&fileSet(o.files,false);
export class TooLarge extends Error {}
export async function boundedJSON(response,max,signal){
 if(Number(response.headers.get('content-length'))>max) throw new TooLarge();
 if(!response.body) throw Error('Missing body');
 const reader=response.body.getReader(), chunks=[];let size=0;
 const stop=()=>{void reader.cancel().catch(()=>{})};
 signal.addEventListener('abort',stop,{once:true});
 try{
  signal.throwIfAborted();
  for(;;){const {done,value}=await reader.read();signal.throwIfAborted();if(done)break;
   size+=value.length;if(size>max)throw new TooLarge();chunks.push(value);}
  const data=new Uint8Array(size);let at=0;for(const chunk of chunks){data.set(chunk,at);at+=chunk.length;}
  return JSON.parse(new TextDecoder('utf-8',{fatal:true}).decode(data));
 }catch(e){stop();throw e}finally{signal.removeEventListener('abort',stop);reader.releaseLock();}
}

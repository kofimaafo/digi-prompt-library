import test from 'node:test';
import assert from 'node:assert/strict';
import {handle} from './handler.mjs';
import {names} from '../../vibe-coding/playground/service/contract.js';
const origin='https://example.test', url=origin+'/.netlify/functions/vcp-assist';
const files=()=>Object.fromEntries(names.map(n=>[n,'']));
const env={VCP_ENABLED:'true',VCP_ORIGIN:origin,VCP_PROVIDER:'openai',VCP_MODEL:'test-model',VCP_PROVIDER_KEY:'dummy',VCP_DB_HOST:'example.turso.io',VCP_DB_TOKEN:'dummy',VCP_IP_SECRET:'x'.repeat(40),VCP_INPUT_USD_MICROS_PER_MTOK:'1000000',VCP_OUTPUT_USD_MICROS_PER_MTOK:'2000000',VCP_LIFETIME_USD_MICROS:'1000000'};
const data=()=>({instruction:'Explain the layout',files:files(),consent:true});
const opts={method:'POST',headers:{origin,'content-type':'application/json'}};
const post=(d=data(),o={})=>new Request(url,{...opts,body:JSON.stringify(d),...o});
const ctx={ip:'192.0.2.8'};
const ack=()=>Response.json({results:[{type:'ok',response:{type:'execute',result:{affected_row_count:0}}},{type:'ok',response:{type:'close'}}]});
const draft={message:'A suggestion.',files:{'index.html':'<main>Hello</main>'}};
const reply=(v=draft)=>Response.json({choices:[{finish_reason:'stop',message:{content:JSON.stringify(v)}}]});
const noNet=()=>{throw Error('unexpected transport')};
test('disabled or incomplete config never sends data',async()=>{
 for(const e of [{},{...env,VCP_IP_SECRET:''},{...env,VCP_PROVIDER:'untrusted'}]){
 assert.equal((await handle(post(),ctx,e,noNet)).status,503);
 assert.deepEqual(await (await handle(new Request(url),ctx,e,noNet)).json(),{available:false,vision:false});}
});
test('limits and origin/consent/schema are enforced before a reservation',async()=>{
 for(const [req,status,c] of [[post({...data(),consent:false}),400],[post({...data(),image:'unused'}),400],[post({...data(),files:{'other.txt':''}}),400],[post({...data(),instruction:'x'.repeat(70000)}),413],[post(data(),{headers:{origin:'https://other.test','content-type':'application/json'}}),403],[post(),503,{}],[post(data(),{headers:{origin,'content-type':'text/plain'}}),415]]){
 let calls=0; assert.equal((await handle(req,c??ctx,env,()=>{calls++;return noNet()})).status,status);assert.equal(calls,0);}
});
test('stateless suggestions require a confirmed reservation and return only reviewed data shape',async()=>{
 const calls=[];const result=await handle(post(),ctx,env,async(u,o)=>{calls.push([u,o]);return calls.length===1?ack():reply()});
 assert.deepEqual(await result.json(),draft);assert.equal(calls.length,2);
 assert.equal(calls[0][0],'https://example.turso.io/v2/pipeline');assert.ok(!calls[0][1].body.includes(ctx.ip));assert.ok(!calls[0][1].body.includes('Explain the layout'));
 assert.equal(calls[1][0],'https://api.openai.com/v1/chat/completions');assert.equal(calls[1][1].redirect,'error');assert.equal(JSON.parse(calls[1][1].body).max_completion_tokens,2048);
});
test('uncertain and denied writes never reach the model',async()=>{
 for(const [store,status] of [[()=>Response.json({}),503],[()=>Response.json({results:[{type:'error',error:{message:'vcp_limit'}}]}),429],[noNet,503]]){
 let count=0;assert.equal((await handle(post(),ctx,env,()=>{count++;return store()})).status,status);assert.equal(count,1);}
});
test('untrusted upstream responses do not leak errors or add files',async()=>{
 for(const out of [()=>reply({...draft,extra:true}),()=>reply({message:'Ok',files:{'other.txt':'x'}}),()=>new Response('private provider error',{status:401}),()=>new Response('x'.repeat(200000)),()=>Response.json({choices:[{finish_reason:'length',message:{content:JSON.stringify(draft)}}]})]){
 let count=0;const r=await handle(post(),ctx,env,()=>++count===1?ack():out());assert.equal(r.status,502);assert.equal(await r.text(),'{"error":"Suggestion unavailable."}');}
});

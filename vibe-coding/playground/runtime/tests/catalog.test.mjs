import test from 'node:test';
import assert from 'node:assert/strict';
import * as runtime from '../index.js';
test('30 distinct interactive projects include four portable files',()=>{
 assert.equal(runtime.templates.length,30);
 assert.equal(new Set(runtime.templates.map(t=>t.id)).size,30);
 const bodies=new Set();
 for(const {id} of runtime.templates){const f=runtime.createTemplate(id,'Accra & Co');assert.deepEqual(Object.keys(f).sort(),['app.js','index.html','project.json','styles.css']);assert.equal(JSON.parse(f['project.json']).name,'Accra & Co');assert.match(f['index.html'],/Accra &amp; Co/);assert.match(f['index.html'],/<button/);bodies.add(f['index.html']);}assert.equal(bodies.size,30);
});

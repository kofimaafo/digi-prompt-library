import test from 'node:test';
import assert from 'node:assert/strict';
import * as m from '../model.mjs';
const form={name:'Market ledger',problem:'Receipts go missing',users:'Traders in Kumasi',purpose:'Record sales',outcome:'Find a sale by date',features:['Search'],type:'Management dashboard'};
test('brief contains all required sections and distinct deliverables',()=>{const p=m.generate(form);assert.equal(p.match(/^\/[A-Z-]+$/gm).length,15);assert.match(p,/Traders in Kumasi/);const docs=m.documents(form);assert.equal(Object.keys(docs).length,14);assert.ok(Object.values(docs).every(d=>d.includes('Market ledger')))});

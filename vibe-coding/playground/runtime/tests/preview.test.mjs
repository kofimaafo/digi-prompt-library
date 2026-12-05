import assert from 'node:assert/strict'; import test from 'node:test'; import * as r from '../index.js';
test('preview interface',()=>assert.equal(typeof r.render,'function'));

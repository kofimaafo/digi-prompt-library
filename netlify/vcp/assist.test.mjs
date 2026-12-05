import test from 'node:test';
import assert from 'node:assert/strict';
import { handle, reserve, names } from '../functions/vcp-assist.mjs';

const origin = 'https://example.test', url = origin + '/.netlify/functions/vcp-assist';
const files = () => Object.fromEntries(names.map(n => [n, '']));
const env = {
  VCP_ENABLED: 'true', VCP_ORIGIN: origin, VCP_PROVIDER: 'deepseek', VCP_MODEL: 'deepseek-chat', VCP_PROVIDER_KEY: 'dummy',
  VCP_IP_SECRET: 'x'.repeat(40), VCP_INPUT_USD_MICROS_PER_MTOK: '280000', VCP_OUTPUT_USD_MICROS_PER_MTOK: '420000',
  VCP_DAILY_USD_MICROS: '100000', VCP_DAILY_REQUESTS_PER_IP: '3'
};
const memory = seed => {
  const m = new Map(Object.entries(seed || {}));
  return { m, read: async k => m.get(k) ?? null, write: async (k, v) => { m.set(k, v); } };
};
const data = () => ({ instruction: 'Explain the layout', files: files(), consent: true });
const post = (body = data(), headers = {}) => new Request(url, { method: 'POST', headers: { origin, 'content-type': 'application/json', ...headers }, body: JSON.stringify(body) });
const ctx = { ip: '192.0.2.8' };
const draft = { message: 'A suggestion.', files: { 'index.html': '<main>Hello</main>' } };
const reply = value => Response.json({ choices: [{ finish_reason: 'stop', message: { content: JSON.stringify(value) } }] });
const noNet = () => { throw Error('unexpected transport'); };
const today = () => new Date().toISOString().slice(0, 10);

test('disabled or incomplete config never sends data', async () => {
  for (const e of [{}, { ...env, VCP_IP_SECRET: '' }, { ...env, VCP_PROVIDER: 'untrusted' }, { ...env, VCP_ORIGIN: 'http://example.test' }]) {
    assert.equal((await handle(post(), ctx, e, noNet, { store: memory() })).status, 503);
    assert.deepEqual(await (await handle(new Request(url), ctx, e, noNet)).json(), { available: false, vision: false });
  }
});

test('enabled config reports availability and rejects foreign origin and media type', async () => {
  assert.deepEqual(await (await handle(new Request(url), ctx, env, noNet)).json(), { available: true, vision: false });
  assert.equal((await handle(post(data(), { origin: 'https://evil.test' }), ctx, env, noNet)).status, 403);
  assert.equal((await handle(new Request(url, { method: 'POST', headers: { origin, 'content-type': 'text/plain' }, body: '{}' }), ctx, env, noNet)).status, 415);
  assert.equal((await handle(post(), { ip: 'not-an-ip' }, env, noNet)).status, 503);
});

test('invalid body is rejected before any provider call', async () => {
  for (const body of [{ ...data(), consent: false }, { ...data(), files: { 'index.html': '' } }, { ...data(), instruction: '' }, { ...data(), extra: 1 }]) {
    let calls = 0;
    assert.equal((await handle(post(body), ctx, env, () => { calls++; return noNet(); }, { store: memory() })).status, 400);
    assert.equal(calls, 0);
  }
});

test('budget and per-IP limits fail closed', async () => {
  const spent = memory({ ['spend/' + today()]: { micros: 100000 } });
  assert.equal((await handle(post(), ctx, env, noNet, { store: spent })).status, 429);
  const tight = memory({ ['ip/' + 'a'.repeat(64) + '/' + today()]: { count: 3 } });
  assert.equal((await reserve(tight, { clientIpKey: 'a'.repeat(64), cost: 1, cfg: { daily: 100000, perIp: 3 } })).allowed, false);
  const broken = { read: async () => { throw Error('store'); }, write: async () => {} };
  assert.equal((await handle(post(), ctx, env, noNet, { store: broken })).status, 503);
});

test('deepseek uses its endpoint and max_tokens, then returns the reviewed shape', async () => {
  let seen;
  const res = await handle(post(), ctx, env, async (u, o) => { seen = { u, o }; return reply(draft); }, { store: memory() });
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), draft);
  assert.equal(seen.u, 'https://api.deepseek.com/chat/completions');
  const body = JSON.parse(seen.o.body);
  assert.equal(body.model, 'deepseek-chat');
  assert.equal(body.max_tokens, 2048);
  assert.equal(body.max_completion_tokens, undefined);
  assert.equal(body.response_format.type, 'json_object');
  assert.equal(seen.o.headers.authorization, 'Bearer dummy');
  assert.equal(seen.o.redirect, 'error');
  assert.ok(!seen.o.body.includes(ctx.ip));
});

test('provider errors, malformed drafts and tool calls become 502 without leaking detail', async () => {
  const bad = [
    () => new Response('private provider error', { status: 401 }),
    () => Response.json({ choices: [{ finish_reason: 'length', message: { content: '{}' } }] }),
    () => Response.json({ choices: [{ finish_reason: 'stop', message: { content: 'not json' } }] }),
    () => Response.json({ choices: [{ finish_reason: 'stop', message: { content: '{"message":"x","files":{},"extra":1}' } }] }),
    () => Response.json({ choices: [{ finish_reason: 'stop', message: { content: '{"message":"x","files":{"other.js":"x"}}' } }] }),
    () => new Response('x'.repeat(200000))
  ];
  for (const f of bad) {
    const r = await handle(post(), ctx, env, f, { store: memory() });
    assert.equal(r.status, 502);
    assert.equal(await r.text(), '{"error":"Suggestion unavailable."}');
  }
});

test('a passing reservation increments both counters', async () => {
  const store = memory();
  assert.equal((await reserve(store, { clientIpKey: 'b'.repeat(64), cost: 7, cfg: { daily: 1000, perIp: 2 } })).allowed, true);
  assert.equal(store.m.get('spend/' + today()).micros, 7);
  assert.equal(store.m.get('ip/' + 'b'.repeat(64) + '/' + today()).count, 1);
});

test('without its own key it reuses the site tutor credentials and infers deepseek', async () => {
  const e = { ...env, VCP_PROVIDER: '', VCP_MODEL: '', VCP_PROVIDER_KEY: '', TUTOR_API_URL: 'https://api.deepseek.com/chat/completions', TUTOR_API_KEY: 'tutor-key', TUTOR_MODEL: 'deepseek-flash' };
  assert.deepEqual(await (await handle(new Request(url), ctx, e, noNet)).json(), { available: true, vision: false });
  let seen;
  const res = await handle(post(), ctx, e, async (u, o) => { seen = { u, o }; return reply(draft); }, { store: memory() });
  assert.equal(res.status, 200);
  assert.equal(seen.u, 'https://api.deepseek.com/chat/completions');
  assert.equal(JSON.parse(seen.o.body).model, 'deepseek-flash');
  assert.equal(seen.o.headers.authorization, 'Bearer tutor-key');
});

test('a foreign tutor endpoint is never treated as deepseek', async () => {
  const e = { ...env, VCP_PROVIDER: '', VCP_MODEL: '', VCP_PROVIDER_KEY: '', TUTOR_API_URL: 'https://example.test/v1/chat', TUTOR_API_KEY: 'k', TUTOR_MODEL: 'm' };
  assert.deepEqual(await (await handle(new Request(url), ctx, e, noNet)).json(), { available: false, vision: false });
  assert.equal((await handle(post(), ctx, e, noNet)).status, 503);
});

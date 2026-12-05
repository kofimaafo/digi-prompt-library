// Opt-in live assistant adapter. The provider key stays on the server.
const url = '/.netlify/functions/vcp-assist';
const names = ['index.html', 'styles.css', 'app.js', 'project.json'];
const bounded = (s, max) => typeof s === 'string' && s.length <= max;

export async function available() {
  try {
    const r = await fetch(url, { method: 'GET', headers: { accept: 'application/json' }, credentials: 'omit' });
    if (!r.ok) return false;
    const d = await r.json();
    return d?.available === true && d?.vision === false;
  } catch { return false; }
}

export async function suggest(instruction, files) {
  if (!bounded(instruction, 6144) || !instruction.trim()) throw Error('Write a shorter instruction.');
  if (!files || names.some(n => !bounded(files[n], 16384))) throw Error('Only the four project files can be sent, up to 16 KB each.');
  const r = await fetch(url, {
    method: 'POST',
    headers: { 'content-type': 'application/json', accept: 'application/json' },
    credentials: 'omit',
    body: JSON.stringify({ consent: true, instruction, files: Object.fromEntries(names.map(n => [n, files[n]])) })
  });
  if (!r.ok) throw Error(r.status === 429 ? 'Too many requests. Try again later.' : 'Live mode is unavailable.');
  const d = await r.json();
  if (!bounded(d?.message, 8192)) throw Error('Unexpected response.');
  const out = {};
  for (const [k, v] of Object.entries(d.files || {})) if (names.includes(k) && bounded(v, 16384)) out[k] = v;
  return { message: d.message, files: Object.keys(out).length ? { ...files, ...out } : null };
}

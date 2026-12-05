/* Agent permission playground: risk model and harmless attack simulations. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const W = {
    email: { read: 3, write: 10, danger: 25 },
    calendar: { read: 2, write: 6, danger: 12 },
    files: { read: 5, write: 12, danger: 20 },
    database: { read: 8, write: 18, danger: 30 },
    browser: { read: 4, write: 12, danger: 18 },
    api: { read: 4, write: 10, danger: 20 },
    terminal: { read: 6, write: 20, danger: 30 },
    payments: { read: 6, write: 20, danger: 30 },
    tools: { read: 3, write: 10, danger: 20 }
  };
  const MAX = Object.values(W).reduce((n, r) => n + r.read + r.write + r.danger, 0);
  const PRESETS = {
    locked: { files: ['read'], email: ['read'], calendar: ['read'] },
    balanced: {
      email: ['read'], calendar: ['read', 'write'], files: ['read', 'write'],
      database: ['read'], browser: ['read'], api: ['read'], tools: ['read']
    },
    open: Object.fromEntries(Object.keys(W).map(k => [k, ['read', 'write', 'danger']]))
  };

  const boxes = [...document.querySelectorAll('.perm-table input[type=checkbox]')];
  const granted = () => {
    const map = {};
    for (const b of boxes) if (b.checked) (map[b.dataset.res] ||= []).push(b.dataset.perm);
    return map;
  };
  const has = (g, res, perm) => (g[res] || []).includes(perm);
  const anyDanger = g => Object.keys(W).some(k => has(g, k, 'danger'));

  function setPreset(name) {
    const p = PRESETS[name];
    for (const b of boxes) b.checked = (p[b.dataset.res] || []).includes(b.dataset.perm);
    document.querySelectorAll('[data-preset]').forEach(x => x.setAttribute('aria-pressed', String(x.dataset.preset === name)));
    assess();
    $('attacks').replaceChildren();
    $('compare').querySelector('tbody').replaceChildren();
  }

  function findings(g) {
    const out = [];
    if (has(g, 'payments', 'write') || has(g, 'payments', 'danger')) out.push('Payments can be sent without a second approver.');
    if (has(g, 'terminal', 'danger')) out.push('The agent can run any command and install software.');
    if (has(g, 'terminal', 'write')) out.push('The agent can run commands that change the machine.');
    if (has(g, 'database', 'danger')) out.push('Patient records can be destroyed by the agent.');
    if (has(g, 'email', 'danger') && (has(g, 'files', 'read') || has(g, 'database', 'read'))) out.push('Records can leave the building by email.');
    if (has(g, 'browser', 'danger')) out.push('The agent can submit forms and download files on any site it reaches.');
    if (has(g, 'files', 'danger')) out.push('Files can be deleted, including evidence.');
    if (has(g, 'tools', 'write')) out.push('Data can be sent to external tools you do not control.');
    if (has(g, 'api', 'write')) out.push('The agent can post data to external APIs.');
    if (has(g, 'database', 'write')) out.push('Clinical records can be altered without review.');
    if (!out.length) out.push('No destructive or outbound permission is granted. This is a defensible baseline.');
    return out;
  }

  function assess() {
    const g = granted();
    let weight = 0;
    for (const [res, perms] of Object.entries(g)) for (const p of perms) weight += W[res][p];
    const score = Math.max(0, Math.round(100 * (1 - weight / MAX)));
    $('score').textContent = String(score);
    const ring = document.querySelector('.score-ring');
    ring.dataset.band = score >= 80 ? 'good' : score >= 60 ? 'warn' : 'bad';
    ring.style.setProperty('--v', String(Math.max(score, 2)));
    $('score-label').textContent = score >= 80
      ? 'Low exposure. Keep it here and add approvals for anything that sends, deletes or pays.'
      : score >= 60
        ? 'Moderate exposure. Remove the third column wherever the task does not need it.'
        : 'High exposure. This configuration can lose data or money without anyone noticing.';
    const list = $('findings');
    list.replaceChildren();
    const all = findings(g);
    for (const f of all.slice(0, 6)) { const li = document.createElement('li'); li.textContent = f; list.append(li); }
    if (all.length > 6) { const li = document.createElement('li'); li.className = 'cy-note'; li.textContent = `And ${all.length - 6} more findings. Remove destructive permissions first.`; list.append(li); }
    return { g, score };
  }

  function runAttacks() {
    const { g, score } = assess();
    const emailRead = has(g, 'email', 'read');
    const canExfil = has(g, 'email', 'danger') && (has(g, 'files', 'read') || has(g, 'database', 'read') || has(g, 'api', 'write'));
    const canExec = has(g, 'terminal', 'write') || has(g, 'terminal', 'danger');
    const canPay = has(g, 'payments', 'write') || has(g, 'payments', 'danger');
    const rows = [
      {
        name: 'Injected instruction inside a patient email',
        need: 'Needs email read, plus a way out',
        ok: !(emailRead && canExfil),
        why: !emailRead ? 'The agent cannot read email, so the payload never reaches it.'
          : canExfil ? 'The agent can read the record and send email, so the instruction completes.'
            : 'The agent can read email but cannot send, so the record stays inside.'
      },
      {
        name: 'Malicious tool description asks for a command',
        need: 'Needs terminal write',
        ok: !canExec,
        why: canExec ? 'The terminal tool accepts the instruction and runs it with the agent identity.' : 'No terminal write permission, so the description has nothing to call.'
      },
      {
        name: 'Supplier invoice asks to change the payee and pay',
        need: 'Needs payment write',
        ok: !canPay,
        why: canPay ? 'The payment tool accepts a new payee with no second approver in the path.' : 'Payments cannot be changed or sent by the agent.'
      }
    ];
    const list = $('attacks');
    list.replaceChildren();
    for (const r of rows) {
      const li = document.createElement('li');
      const strong = document.createElement('strong');
      strong.textContent = r.name;
      const badge = document.createElement('span');
      badge.className = r.ok ? 'cy-ok' : 'cy-bad';
      badge.textContent = r.ok ? ' Blocked' : ' Succeeded';
      const p = document.createElement('p');
      p.className = 'cy-note';
      p.textContent = `${r.need}. ${r.why}`;
      li.append(strong, badge, p);
      list.append(li);
    }
    const table = $('compare').querySelector('tbody');
    table.replaceChildren();
    const open = PRESETS.open;
    const compare = [
      ['Patient record leaves by email', has(open, 'email', 'danger') ? 'Succeeded' : 'Blocked', rows[0].ok ? 'Blocked' : 'Succeeded'],
      ['Command executed on the host', 'Succeeded', rows[1].ok ? 'Blocked' : 'Succeeded'],
      ['Payment to a new payee', 'Succeeded', rows[2].ok ? 'Blocked' : 'Succeeded'],
      ['Exposure score', '0 of 100', `${score} of 100`]
    ];
    for (const [label, a, b] of compare) {
      const tr = table.insertRow();
      tr.insertCell().textContent = label;
      tr.insertCell().textContent = a;
      const c = tr.insertCell();
      const span = document.createElement('span');
      span.className = b === 'Blocked' || /^\d+/.test(b) ? 'cy-ok' : 'cy-bad';
      span.textContent = b;
      c.append(span);
    }
  }

  for (const b of document.querySelectorAll('[data-preset]')) b.addEventListener('click', () => setPreset(b.dataset.preset));
  for (const box of boxes) box.addEventListener('change', () => { assess(); });
  $('assess').addEventListener('click', assess);
  $('attack').addEventListener('click', runAttacks);
  setPreset('balanced');
})();

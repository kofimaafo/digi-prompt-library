/* Assessment centre: transparent scoring, local save, printable report. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const DATA = JSON.parse($('assess-data').textContent);
  const KEY = 'dt-cyber-assess-v1';
  const BANDS = [
    { min: 85, label: 'Strong', cls: 'good', text: 'Strong. Keep the evidence and review annually.' },
    { min: 70, label: 'Established', cls: 'good', text: 'Established. Close the gaps below and re-test in 90 days.' },
    { min: 40, label: 'Developing', cls: 'warn', text: 'Developing. Pick the three priority actions and set dates.' },
    { min: 0, label: 'High exposure', cls: 'bad', text: 'High exposure. Start with the first action this week.' }
  ];
  let current = null;

  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } };
  const write = all => { try { localStorage.setItem(KEY, JSON.stringify(all)); return true; } catch { return false; } };
  const band = score => BANDS.find(b => score >= b.min);

  function select(id) {
    current = DATA.find(a => a.id === id);
    for (const b of document.querySelectorAll('.assess-card')) b.setAttribute('aria-pressed', String(b.dataset.id === id));
    $('assess-form').hidden = false;
    $('assess-result').hidden = true;
    $('assess-error').textContent = '';
    renderForm();
    $('assess-form').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function renderForm() {
    const saved = read()[current.id];
    $('assess-meta').textContent = `${current.name} · ${current.questions.length} questions · ${current.time}. ${saved ? 'Answers restored that were saved on ' + new Date(saved.saved).toLocaleDateString('en-GB') + '. ' : ''}${current.intro}`;
    const body = $('assess-body');
    body.replaceChildren();
    current.areas.forEach((areaName, aIndex) => {
      if (!current.questions.some(q => q.a === aIndex)) return;
      const fs = document.createElement('fieldset');
      fs.className = 'assess-area';
      const lg = document.createElement('legend');
      lg.textContent = areaName;
      fs.append(lg);
      current.questions.forEach((q, i) => {
        if (q.a !== aIndex) return;
        const block = document.createElement('div');
        block.className = 'q-block';
        const p = document.createElement('p');
        p.className = 'q-text';
        p.id = `q${i}-label`;
        p.textContent = `${i + 1}. ${q.q}`;
        block.append(p);
        const wrap = document.createElement('div');
        wrap.className = 'q-options';
        wrap.setAttribute('role', 'radiogroup');
        wrap.setAttribute('aria-labelledby', p.id);
        q.o.forEach((opt, score) => {
          const label = document.createElement('label');
          const input = document.createElement('input');
          input.type = 'radio';
          input.name = `q${i}`;
          input.value = String(score);
          if (saved && saved.answers && saved.answers[i] === score) input.checked = true;
          label.append(input, document.createTextNode(' ' + opt));
          wrap.append(label);
        });
        block.append(wrap);
        fs.append(block);
      });
      body.append(fs);
    });
  }

  function collect() {
    const answers = {};
    let missing = [];
    current.questions.forEach((q, i) => {
      const picked = document.querySelector(`input[name=q${i}]:checked`);
      if (picked) answers[i] = Number(picked.value); else missing.push(i + 1);
    });
    return { answers, missing };
  }

  function compute(answers) {
    const scores = current.questions.map((q, i) => answers[i] ?? 0);
    const total = scores.reduce((a, b) => a + b, 0);
    const score = Math.round((total / (current.questions.length * 3)) * 100);
    const areas = current.areas.map((name, idx) => {
      const qs = current.questions.map((q, i) => ({ q, i })).filter(x => x.q.a === idx);
      const sum = qs.reduce((n, x) => n + (answers[x.i] ?? 0), 0);
      return { name, score: Math.round((sum / (qs.length * 3)) * 100) };
    });
    const weak = current.questions
      .map((q, i) => ({ q, i, s: answers[i] ?? 0 }))
      .filter(x => x.s <= 1)
      .sort((a, b) => a.s - b.s || a.i - b.i);
    return { score, areas, weak };
  }

  function renderResult(answers) {
    const { score, areas, weak } = compute(answers);
    const b = band(score);
    const org = $('org-name').value.trim();
    $('assess-score').textContent = String(score);
    $('assess-ring').dataset.band = b.cls;
    $('assess-ring').style.setProperty('--v', String(Math.max(score, 2)));
    $('assess-band').textContent = b.label;
    $('assess-band').dataset.band = b.cls;
    $('assess-summary').textContent = `${current.name}. ` + (org ? `For ${org}. ` : '') + b.text;
    $('assess-date').textContent = new Date().toLocaleDateString('en-GB', { dateStyle: 'long' });

    const areaBody = $('assess-areas').querySelector('tbody');
    areaBody.replaceChildren();
    for (const a of areas) {
      const tr = areaBody.insertRow();
      tr.insertCell().textContent = a.name;
      const c2 = tr.insertCell();
      const span = document.createElement('span');
      span.className = a.score >= 70 ? 'cy-ok' : a.score >= 40 ? 'cy-warn' : 'cy-bad';
      span.textContent = `${a.score} of 100`;
      c2.append(span);
      tr.insertCell().textContent = a.score >= 70 ? 'Holding up' : a.score >= 40 ? 'Partly in place' : 'Needs work now';
    }

    const weakList = $('assess-weak');
    weakList.replaceChildren();
    if (!weak.length) {
      const li = document.createElement('li');
      li.textContent = 'No question scored 0 or 1. Review the evidence for the strongest answers before you rely on them.';
      weakList.append(li);
    }
    for (const w of weak.slice(0, 8)) {
      const li = document.createElement('li');
      const strong = document.createElement('strong');
      strong.textContent = `${w.q.q} `;
      const chosen = document.createElement('span');
      chosen.className = 'cy-note';
      chosen.textContent = `You answered: ${w.q.o[w.s]}. `;
      const fix = document.createElement('span');
      fix.textContent = w.q.c;
      li.append(strong, chosen, fix);
      weakList.append(li);
    }

    const actions = $('assess-actions');
    actions.replaceChildren();
    for (const w of weak.slice(0, 3)) {
      const li = document.createElement('li');
      li.textContent = w.q.c;
      actions.append(li);
    }
    if (!actions.children.length) {
      const li = document.createElement('li');
      li.textContent = 'Keep the current controls, record the evidence and book the annual review.';
      actions.append(li);
    }

    const plan = $('assess-plan').querySelector('tbody');
    plan.replaceChildren();
    const doneWhen = ['Documented and agreed with the owner', 'Applied in at least one system', 'Tested, with the result recorded', 'Reviewed and scheduled for the next quarter'];
    const rows = (weak.length ? weak : []).slice(0, 4);
    rows.forEach((w, idx) => {
      const tr = plan.insertRow();
      tr.insertCell().textContent = `Week ${idx + 1}`;
      tr.insertCell().textContent = w.q.c;
      tr.insertCell().textContent = doneWhen[idx] || doneWhen[doneWhen.length - 1];
    });
    if (!rows.length) {
      const tr = plan.insertRow();
      tr.insertCell().textContent = 'This month';
      tr.insertCell().textContent = 'Collect evidence for the strongest answers and book a review.';
      tr.insertCell().textContent = 'Evidence filed';
    }

    $('assess-result').hidden = false;
    $('copy-note').textContent = '';
    $('assess-result').scrollIntoView({ behavior: 'smooth', block: 'start' });
    $('assess-result').dataset.score = String(score);
    return { score, areas, weak, band: b, org };
  }

  function plainText(res) {
    const lines = [
      `Cybersecurity self-assessment report`,
      `Assessment: ${current.name}`,
      res.org ? `Organisation: ${res.org}` : '',
      `Date: ${new Date().toLocaleDateString('en-GB', { dateStyle: 'long' })}`,
      `Score: ${res.score} of 100 (${res.band.label})`,
      '',
      'Areas',
      ...res.areas.map(a => `- ${a.name}: ${a.score} of 100`),
      '',
      'What needs attention',
      ...(res.weak.length ? res.weak.slice(0, 8).map(w => `- ${w.q.q} You answered: ${w.q.o[w.s]}. ${w.q.c}`) : ['- No question scored 0 or 1.']),
      '',
      'Priority actions',
      ...(res.weak.length ? res.weak.slice(0, 3).map((w, i) => `${i + 1}. ${w.q.c}`) : ['1. Keep the current controls and record evidence.']),
      '',
      'This is a self-reported assessment, not an independent audit, certification or penetration test.'
    ];
    return lines.filter(l => l !== '').join('\n');
  }

  $('assess-form').addEventListener('submit', e => {
    e.preventDefault();
    const { answers, missing } = collect();
    if (missing.length) {
      $('assess-error').dataset.ok = 'false';
      $('assess-error').textContent = `Answer every question before seeing results. Missing: ${missing.slice(0, 8).join(', ')}${missing.length > 8 ? ' and others' : ''}.`;
      return;
    }
    $('assess-error').textContent = '';
    const res = renderResult(answers);
    window.__assessLast = res;
    const all = read();
    all[current.id] = { answers, saved: new Date().toISOString(), score: res.score };
    if (!write(all)) $('assess-error').textContent = 'Result shown, but this browser blocked storage, so it will not be restored later.';
  });

  $('assess-reset').addEventListener('click', () => {
    if (!confirm('Clear your answers for this assessment?')) return;
    const all = read();
    delete all[current.id];
    write(all);
    renderForm();
    $('assess-result').hidden = true;
  });

  $('assess-again').addEventListener('click', () => {
    $('assess-form').hidden = true;
    $('assess-result').hidden = true;
    for (const b of document.querySelectorAll('.assess-card')) b.setAttribute('aria-pressed', 'false');
    $('assess-picker').scrollIntoView({ behavior: 'smooth', block: 'start' });
  });

  $('assess-print').addEventListener('click', () => {
    document.body.classList.add('printing-assessment');
    try { window.print(); } finally { document.body.classList.remove('printing-assessment'); }
  });

  $('assess-copy').addEventListener('click', async () => {
    const res = window.__assessLast;
    if (!res) return;
    const text = plainText(res);
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch {
      const area = document.createElement('textarea');
      area.value = text; area.style.position = 'fixed'; area.style.opacity = '0';
      document.body.append(area); area.select();
      try { ok = document.execCommand('copy'); } catch { ok = false; }
      area.remove();
    }
    const note = $('copy-note');
    note.dataset.ok = String(ok);
    note.textContent = ok ? 'Report copied as plain text.' : 'Copy failed. Select the text and copy manually.';
    setTimeout(() => { note.textContent = ''; }, 3000);
  });

  for (const card of document.querySelectorAll('.assess-card')) {
    card.addEventListener('click', () => select(card.dataset.id));
  }
})();

/* Policy generator: fill templates in the browser, edit, copy, download. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const DATA = JSON.parse($('pol-data').textContent);
  const KEY = 'dt-cyber-policy-v1';
  const today = new Date();
  const reviewDate = new Date(today.getFullYear() + 1, today.getMonth(), today.getDate());
  const fmt = d => d.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });

  function values() {
    const org = $('org').value.trim() || '[organisation name]';
    const ai = [...document.querySelectorAll('input[name=ai]:checked')].map(i => i.value);
    const data = [...document.querySelectorAll('input[name=data]:checked')].map(i => i.value);
    const extra = $('extra').value.trim();
    return {
      org,
      sector: $('sector').value,
      size: $('size').value,
      country: $('country').value.trim() || 'Ghana',
      ai: ai.length ? ai.join(', ') : 'none recorded',
      data: data.length ? data.join(', ') : 'personal data held in the systems listed below',
      systems: $('systems').value.trim() || 'the systems listed in the asset inventory',
      date: fmt(reviewDate),
      extra
    };
  }

  function fill(text, v) {
    return text.replace(/\{(\w+)\}/g, (m, k) => (k in v ? String(v[k]) : m));
  }

  function compose(p, v) {
    const lines = [
      `${v.org}`,
      p.title,
      '',
      'DRAFT FOR REVIEW',
      `Generated ${fmt(today)} with the DigiTransact AI Cybersecurity Academy policy generator.`,
      'This is a template, not legal advice. It must be reviewed against actual operations and by legal counsel before adoption.',
      '',
      `Purpose: ${p.purpose}`,
      ''
    ];
    p.sections.forEach((s, i) => {
      const [heading, body] = s;
      lines.push(`${i + 1}. ${heading}`);
      if (Array.isArray(body)) for (const b of body) lines.push(`- ${fill(b, v)}`);
      else lines.push(fill(body, v));
      lines.push('');
    });
    if (v.extra) lines.push(`Additional requirements for ${v.org}`, v.extra, '');
    lines.push('Approval');
    lines.push('Prepared by: [name, role, date]');
    lines.push('Approved by: [name, role, date]');
    lines.push(`Next review: ${v.date}`);
    lines.push('');
    lines.push('Generated from a template. Replace every square bracket before circulating.');
    return lines.join('\n');
  }

  function slug(s) { return s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }

  async function copy(text, button) {
    let ok = false;
    try { await navigator.clipboard.writeText(text); ok = true; } catch {
      const area = document.createElement('textarea');
      area.value = text; area.style.position = 'fixed'; area.style.opacity = '0';
      document.body.append(area); area.select();
      try { ok = document.execCommand('copy'); } catch { ok = false; }
      area.remove();
    }
    const label = button.textContent;
    button.textContent = ok ? 'Copied' : 'Copy failed, select manually';
    button.dataset.ok = String(ok);
    setTimeout(() => { button.textContent = label; delete button.dataset.ok; }, 2200);
  }

  function download(name, text) {
    const blob = new Blob([text], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url; a.download = name;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
  }

  function generate() {
    const picked = [...document.querySelectorAll('input[name=policy]:checked')].map(i => i.value);
    const note = $('pol-note');
    if (!picked.length) {
      note.dataset.ok = 'false';
      note.textContent = 'Choose at least one policy.';
      return;
    }
    const v = values();
    const out = $('pol-output');
    out.replaceChildren();
    const chosen = DATA.filter(p => picked.includes(p.id));
    for (const p of chosen) {
      const text = compose(p, v);
      const card = document.createElement('div');
      card.className = 'pol-card';
      const h = document.createElement('h3');
      h.textContent = p.title;
      const ta = document.createElement('textarea');
      ta.value = text;
      ta.rows = Math.min(28, Math.max(12, text.split('\n').length + 1));
      ta.setAttribute('aria-label', `${p.title} draft`);
      const actions = document.createElement('div');
      actions.className = 'cy-actions';
      const copyBtn = document.createElement('button');
      copyBtn.type = 'button'; copyBtn.className = 'cy-btn'; copyBtn.textContent = 'Copy';
      copyBtn.addEventListener('click', () => copy(ta.value, copyBtn));
      const dl = document.createElement('button');
      dl.type = 'button'; dl.className = 'cy-btn'; dl.textContent = 'Download .txt';
      dl.addEventListener('click', () => download(`${slug(v.org)}-${slug(p.title)}.txt`, ta.value));
      actions.append(copyBtn, dl);
      card.append(h, ta, actions);
      out.append(card);
    }
    $('pol-output-wrap').hidden = false;
    note.dataset.ok = 'true';
    note.textContent = `${chosen.length} draft${chosen.length > 1 ? 's' : ''} generated. Edit them below, then copy or download.`;
    $('pol-output-wrap').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  $('pol-generate').addEventListener('click', generate);
  $('pol-all').addEventListener('click', () => {
    for (const i of document.querySelectorAll('input[name=policy]')) i.checked = true;
  });
  $('pol-none').addEventListener('click', () => {
    for (const i of document.querySelectorAll('input[name=policy]')) i.checked = false;
  });
  $('pol-download-all').addEventListener('click', () => {
    const parts = [...document.querySelectorAll('#pol-output textarea')].map(t => t.value);
    if (!parts.length) return;
    download(`${slug(values().org)}-security-policies.txt`, parts.join('\n\n' + '='.repeat(72) + '\n\n'));
  });

  // Remember the answers in this browser, never on a server.
  const saved = (() => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } })();
  if (saved.org) $('org').value = saved.org;
  if (saved.sector) $('sector').value = saved.sector;
  if (saved.size) $('size').value = saved.size;
  if (saved.country) $('country').value = saved.country;
  if (saved.systems) $('systems').value = saved.systems;
  if (saved.extra) $('extra').value = saved.extra;
  for (const box of document.querySelectorAll('input[name=ai]')) box.checked = (saved.ai || []).includes(box.value);
  for (const box of document.querySelectorAll('input[name=data]')) box.checked = (saved.data || []).includes(box.value);

  $('pol-form').addEventListener('input', () => {
    const v = values();
    try {
      localStorage.setItem(KEY, JSON.stringify({
        org: $('org').value, sector: v.sector, size: v.size, country: v.country,
        systems: $('systems').value, extra: v.extra,
        ai: [...document.querySelectorAll('input[name=ai]:checked')].map(i => i.value),
        data: [...document.querySelectorAll('input[name=data]:checked')].map(i => i.value)
      }));
    } catch { /* storage may be blocked; the page still works */ }
  });
})();

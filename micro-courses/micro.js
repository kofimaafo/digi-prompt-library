/* Seven-day micro-course engine. Local progress, no network calls. */
(() => {
  'use strict';
  const KEY = 'dt-micro-v1';
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const slug = location.pathname.split('/').filter(Boolean).pop() || '';
  const store = {
    read() { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch { return {}; } },
    write(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch { return false; } }
  };
  let done = store.read()[slug] || {};
  const tabs = $$('[data-tab]'), panels = $$('[data-day-panel]');
  let current = 1;

  function paintProgress() {
    const n = Object.keys(done).filter(k => done[k]).length;
    const bar = $('[data-progress-bar]'), text = $('[data-progress-text]');
    if (bar) bar.style.width = `${(n / 7) * 100}%`;
    if (text) text.textContent = `${n} of 7 days complete in this browser.`;
    for (const t of tabs) t.dataset.done = String(Boolean(done[t.dataset.tab]));
    for (const b of $$('[data-micro-mark]')) {
      const k = b.dataset.microMark;
      b.textContent = done[k] ? `Day ${k} complete` : `Mark day ${k} complete`;
      b.setAttribute('aria-pressed', String(Boolean(done[k])));
      const note = $(`[data-micro-mark-note="${k}"]`);
      if (note) note.textContent = done[k] ? 'Saved in this browser.' : '';
    }
    const note = $('[data-done-note]');
    if (note) {
      const all = n === 7;
      note.hidden = !all;
      if (all) note.textContent = 'All seven days complete. Print this page to keep a copy. This record is not accredited and is not verified.';
    }
  }
  function show(n) {
    current = Math.min(7, Math.max(1, n));
    for (const t of tabs) t.setAttribute('aria-selected', String(Number(t.dataset.tab) === current));
    for (const p of panels) p.hidden = Number(p.dataset.dayPanel) !== current;
    const active = tabs.find(t => Number(t.dataset.tab) === current);
    if (active) active.scrollIntoView({ block: 'nearest', inline: 'center' });
  }

  document.addEventListener('click', e => {
    const tab = e.target.closest('[data-tab]');
    if (tab) { show(Number(tab.dataset.tab)); return; }
    if (e.target.closest('[data-next]')) { show(current + 1); return; }
    if (e.target.closest('[data-prev]')) { show(current - 1); return; }
    if (e.target.closest('[data-print]')) { window.print(); return; }
    if (e.target.closest('[data-reset]')) {
      done = {};
      const all = store.read(); delete all[slug]; store.write(all);
      paintProgress(); return;
    }
    const mark = e.target.closest('[data-micro-mark]');
    if (mark) {
      const k = mark.dataset.microMark;
      done[k] = !done[k];
      const all = store.read(); all[slug] = done; store.write(all);
      paintProgress();
      if (done[k] && Number(k) < 7) show(Number(k) + 1);
      return;
    }
    const copy = e.target.closest('[data-copy]');
    if (copy) {
      const text = copy.dataset.copy;
      const doneCopy = () => { const old = copy.textContent; copy.textContent = 'Copied'; setTimeout(() => { copy.textContent = old; }, 1400); };
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(text).then(doneCopy).catch(() => fallback(text, doneCopy));
      } else fallback(text, doneCopy);
    }
  });

  function fallback(text, doneCopy) {
    const ta = document.createElement('textarea');
    ta.value = text; ta.setAttribute('readonly', ''); ta.style.position = 'fixed'; ta.style.opacity = '0';
    document.body.append(ta); ta.select();
    try { document.execCommand('copy'); doneCopy(); } catch { /* ignore */ }
    ta.remove();
  }

  document.addEventListener('change', e => {
    const input = e.target.closest('.edu-opt input');
    if (!input) return;
    const q = input.closest('.edu-q'), fb = q.querySelector('.edu-feedback');
    const opts = [...q.querySelectorAll('input')];
    const chosen = opts.find(o => o.checked);
    const ok = chosen && chosen.dataset.correct === '1';
    fb.hidden = false; fb.dataset.ok = String(Boolean(ok));
    fb.textContent = (ok ? 'Correct. ' : 'Not quite. ') + (fb.dataset.reason || '');
    for (const o of opts) o.disabled = false;
  });

  document.addEventListener('keydown', e => {
    if (!e.target.matches('[data-tab]')) return;
    if (e.key === 'ArrowRight') { show(current + 1); tabs.find(t => Number(t.dataset.tab) === current)?.focus(); }
    if (e.key === 'ArrowLeft') { show(current - 1); tabs.find(t => Number(t.dataset.tab) === current)?.focus(); }
  });

  if (tabs.length) { paintProgress(); show(1); }
})();

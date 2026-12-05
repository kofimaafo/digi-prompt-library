/* DigiTransact AI Cybersecurity Academy: theme, progress, checks, reveal. */
(() => {
  'use strict';
  const root = document.documentElement;
  const THEME = 'dt-cyber-theme', PROGRESS = 'dt-cyber-progress-v1';
  const store = {
    get(k, fallback) { try { return JSON.parse(localStorage.getItem(k)) ?? fallback; } catch { return fallback; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } }
  };

  // Theme: follow the visitor's system setting until they choose, then remember the choice.
  const media = matchMedia('(prefers-color-scheme: dark)');
  const preference = () => store.get(THEME, 'system');
  function paint() {
    const mode = preference();
    if (mode === 'system') delete root.dataset.vcTheme; else root.dataset.vcTheme = mode;
    const dark = mode === 'dark' || (mode === 'system' && media.matches);
    for (const b of document.querySelectorAll('[data-theme-toggle]')) {
      b.setAttribute('aria-pressed', String(dark));
      b.setAttribute('aria-label', 'Colour mode: switch to ' + (dark ? 'light' : 'dark'));
      b.title = b.getAttribute('aria-label');
    }
  }
  paint();
  media.addEventListener('change', () => { if (preference() === 'system') paint(); });
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-theme-toggle]');
    if (!b) return;
    const dark = b.getAttribute('aria-pressed') === 'true';
    store.set(THEME, dark ? 'light' : 'dark');
    paint();
  });

  // Lesson progress, kept in this browser only.
  const done = () => store.get(PROGRESS, {});
  function paintProgress() {
    const map = done();
    for (const box of document.querySelectorAll('.cy-lesson[data-lesson]')) {
      const on = Boolean(map[box.dataset.lesson]);
      box.dataset.done = on ? 'yes' : 'no';
      const btn = box.querySelector('[data-mark]');
      if (btn) btn.textContent = on ? 'Mark as not done' : 'Mark as done';
    }
    const total = document.querySelectorAll('.cy-lesson[data-lesson]').length;
    const count = Object.keys(map).filter(k => map[k]).length;
    for (const el of document.querySelectorAll('[data-progress-count]')) el.textContent = String(count);
    for (const el of document.querySelectorAll('[data-progress-total]')) el.textContent = String(el.dataset.progressTotal || total);
    for (const bar of document.querySelectorAll('[data-progress-bar]')) {
      const max = Number(bar.dataset.progressBar) || total || 1;
      bar.style.width = Math.min(100, Math.round((count / max) * 100)) + '%';
    }
  }
  document.addEventListener('click', e => {
    const b = e.target.closest('[data-mark]');
    if (!b) return;
    const box = b.closest('.cy-lesson');
    const map = done();
    if (map[box.dataset.lesson]) delete map[box.dataset.lesson]; else map[box.dataset.lesson] = Date.now();
    const saved = store.set(PROGRESS, map);
    paintProgress();
    const note = box.querySelector('[data-save-note]');
    if (note) note.textContent = saved ? 'Saved in this browser.' : 'This browser blocked storage, so progress will not persist.';
  });
  paintProgress();
  window.addEventListener('storage', e => { if (e.key === PROGRESS) paintProgress(); });

  // Knowledge checks with an explanation for each answer.
  document.addEventListener('change', e => {
    const input = e.target.closest('.cy-check input[type=radio]');
    if (!input) return;
    const box = input.closest('.cy-check');
    const ok = input.value === box.dataset.answer;
    const out = box.querySelector('.cy-feedback');
    out.dataset.ok = String(ok);
    out.textContent = ok ? box.dataset.yes : box.dataset.no;
    const map = done();
    if (ok) { map[box.dataset.check + ':check'] = Date.now(); store.set(PROGRESS, map); }
  });
  for (const box of document.querySelectorAll('.cy-check')) {
    const chosen = box.querySelector('input[type=radio]:checked');
    if (chosen) {
      const ok = chosen.value === box.dataset.answer;
      const out = box.querySelector('.cy-feedback');
      out.dataset.ok = String(ok);
      out.textContent = ok ? box.dataset.yes : box.dataset.no;
    }
  }

  // Gentle reveal on scroll, disabled for reduced motion and in older browsers.
  const items = [...document.querySelectorAll('[data-reveal]')];
  if (items.length && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    root.classList.add('js-reveal');
    const io = new IntersectionObserver(entries => {
      for (const en of entries) if (en.isIntersecting) { en.target.classList.add('is-in'); io.unobserve(en.target); }
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    for (const el of items) io.observe(el);
    // Safety net: never leave content hidden if the observer does not fire.
    setTimeout(() => { for (const el of items) el.classList.add('is-in'); }, 1500);
  }

  // Filterable lists (glossary, prompts, tools).
  for (const input of document.querySelectorAll('[data-filter]')) {
    const target = document.querySelector(input.dataset.filter);
    if (!target) continue;
    const rows = [...target.querySelectorAll('[data-filter-item]')];
    const count = document.querySelector(input.dataset.filterCount || '');
    const apply = () => {
      const q = input.value.trim().toLowerCase();
      let shown = 0;
      for (const row of rows) {
        const hit = !q || row.textContent.toLowerCase().includes(q);
        row.hidden = !hit; if (hit) shown++;
      }
      if (count) count.textContent = String(shown);
    };
    input.addEventListener('input', apply);
    apply();
  }
})();

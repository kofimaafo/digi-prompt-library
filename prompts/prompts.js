/* Prompt library: search, filter and copy. */
(() => {
  'use strict';
  const list = document.querySelector('[data-list]');
  if (!list) return;
  const items = [...list.querySelectorAll('.pr-prompt')];
  const search = document.getElementById('pr-search');
  const chips = [...document.querySelectorAll('[data-chips] .cy-chip')];
  const count = document.querySelector('[data-count]');
  let cat = 'All';

  function apply() {
    const q = (search?.value || '').trim().toLowerCase();
    let shown = 0;
    for (const el of items) {
      const okCat = cat === 'All' || el.dataset.cat === cat;
      const okText = !q || el.dataset.text.includes(q);
      const show = okCat && okText;
      el.hidden = !show;
      if (show) shown += 1;
    }
    if (count) count.textContent = `${shown} prompt${shown === 1 ? '' : 's'} shown.`;
    for (const c of chips) c.setAttribute('aria-pressed', String(c.dataset.cat === cat));
  }

  search?.addEventListener('input', apply);
  for (const c of chips) c.addEventListener('click', () => { cat = c.dataset.cat; apply(); });

  document.addEventListener('click', e => {
    const b = e.target.closest('[data-copy]');
    if (!b) return;
    const text = b.dataset.copy;
    const done = () => { const old = b.textContent; b.textContent = 'Copied'; setTimeout(() => { b.textContent = old; }, 1400); };
    if (navigator.clipboard) navigator.clipboard.writeText(text).then(done).catch(done); else done();
  });
  apply();
})();

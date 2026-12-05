/* Tools academy: filtering and prompt copy. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const cards = [...document.querySelectorAll('#tl-list .pr-card')];
  const chips = [...document.querySelectorAll('[data-cat-filter]')];
  let category = 'all';

  function apply() {
    const q = $('tl-search').value.trim().toLowerCase();
    let shown = 0;
    for (const card of cards) {
      const okCat = category === 'all' || card.dataset.cat === category;
      const okText = !q || card.textContent.toLowerCase().includes(q);
      const hit = okCat && okText;
      card.hidden = !hit;
      if (hit) shown += 1;
    }
    $('tl-count').textContent = String(shown);
    $('tl-empty').hidden = shown !== 0;
  }

  $('tl-search').addEventListener('input', apply);
  for (const chip of chips) {
    chip.addEventListener('click', () => {
      category = chip.dataset.catFilter;
      for (const other of chips) other.setAttribute('aria-pressed', String(other === chip));
      apply();
    });
  }
  $('tl-clear').addEventListener('click', () => {
    $('tl-search').value = '';
    category = 'all';
    for (const chip of chips) chip.setAttribute('aria-pressed', String(chip.dataset.catFilter === 'all'));
    apply();
  });

  document.addEventListener('click', async e => {
    const b = e.target.closest('[data-copy]');
    if (!b) return;
    const text = document.getElementById(b.dataset.copy).textContent;
    let done = false;
    try { await navigator.clipboard.writeText(text); done = true; } catch {
      const area = document.createElement('textarea');
      area.value = text;
      area.setAttribute('readonly', '');
      area.style.position = 'fixed';
      area.style.opacity = '0';
      document.body.append(area);
      area.select();
      try { done = document.execCommand('copy'); } catch { done = false; }
      area.remove();
    }
    const label = b.textContent;
    b.textContent = done ? 'Copied' : 'Select and copy manually';
    b.dataset.ok = String(done);
    setTimeout(() => { b.textContent = label; delete b.dataset.ok; }, 2200);
  });

  apply();
})();

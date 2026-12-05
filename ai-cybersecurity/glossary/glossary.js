/* Glossary: search and letter filter. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const cards = [...document.querySelectorAll('.gl-card')];
  const letters = [...document.querySelectorAll('.gl-letter')];
  let letter = 'all';

  function apply() {
    const q = $('gl-search').value.trim().toLowerCase();
    let shown = 0;
    for (const card of cards) {
      const okLetter = letter === 'all' || card.dataset.letter === letter;
      const okText = !q || card.textContent.toLowerCase().includes(q);
      const hit = okLetter && okText;
      card.hidden = !hit;
      if (hit) shown += 1;
    }
    $('gl-count').textContent = String(shown);
    $('gl-empty').hidden = shown !== 0;
  }

  $('gl-search').addEventListener('input', apply);
  for (const b of letters) {
    b.addEventListener('click', () => {
      letter = b.dataset.letter;
      for (const other of letters) other.setAttribute('aria-pressed', String(other === b));
      apply();
    });
  }
  apply();
})();

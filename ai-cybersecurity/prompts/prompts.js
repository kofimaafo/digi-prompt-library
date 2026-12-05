/* Prompt library: filtering, copy, and variable customisation. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const list = $('pr-list');
  const cards = [...list.querySelectorAll('.pr-card')];
  const count = $('pr-count');
  const chips = [...document.querySelectorAll('[data-cat-filter]')];
  let category = 'all';

  function apply() {
    const q = $('pr-search').value.trim().toLowerCase();
    const level = $('level-filter').value;
    let shown = 0;
    for (const card of cards) {
      const okCat = category === 'all' || card.dataset.cat === category;
      const okLevel = level === 'all' || card.dataset.level === level;
      const okText = !q || card.textContent.toLowerCase().includes(q);
      const hit = okCat && okLevel && okText;
      card.hidden = !hit;
      if (hit) shown += 1;
    }
    count.textContent = String(shown);
    $('pr-empty').hidden = shown !== 0;
  }

  $('pr-search').addEventListener('input', apply);
  $('level-filter').addEventListener('change', apply);
  for (const chip of chips) {
    chip.addEventListener('click', () => {
      category = chip.dataset.catFilter;
      for (const other of chips) other.setAttribute('aria-pressed', String(other === chip));
      apply();
    });
  }
  $('pr-clear').addEventListener('click', () => {
    $('pr-search').value = '';
    $('level-filter').value = 'all';
    category = 'all';
    for (const chip of chips) chip.setAttribute('aria-pressed', String(chip.dataset.catFilter === 'all'));
    apply();
  });

  async function copy(text, button) {
    let done = false;
    try {
      await navigator.clipboard.writeText(text);
      done = true;
    } catch {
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
    const label = button.textContent;
    button.textContent = done ? 'Copied' : 'Select and copy manually';
    button.dataset.ok = String(done);
    setTimeout(() => { button.textContent = label; delete button.dataset.ok; }, 2200);
  }

  document.addEventListener('click', e => {
    const c = e.target.closest('[data-copy]');
    if (c) {
      const code = document.getElementById(c.dataset.copy);
      copy(code.textContent, c);
      return;
    }
    const cust = e.target.closest('[data-customise]');
    if (cust) {
      const card = cust.closest('.pr-card');
      const panel = card.querySelector('.pr-custom');
      if (!panel.hidden) { panel.hidden = true; panel.replaceChildren(); return; }
      buildCustomiser(panel, cust.dataset.customise, cust.dataset.vars.split('|'));
      panel.hidden = false;
      panel.querySelector('input')?.focus();
    }
  });

  function buildCustomiser(panel, id, vars) {
    panel.replaceChildren();
    const code = document.getElementById(id);
    const raw = code.textContent;
    const title = document.createElement('p');
    title.className = 'cy-note';
    title.textContent = 'Fill the variables. The preview updates as you type.';
    panel.append(title);
    const inputs = {};
    for (const v of vars) {
      const label = document.createElement('label');
      label.textContent = v.replace(/_/g, ' ');
      label.htmlFor = `${id}-${v}`;
      const input = document.createElement('input');
      input.type = 'text';
      input.id = `${id}-${v}`;
      input.autocomplete = 'off';
      input.addEventListener('input', paint);
      inputs[v] = input;
      panel.append(label, input);
    }
    const preview = document.createElement('pre');
    preview.className = 'pr-prompt';
    const actions = document.createElement('div');
    actions.className = 'pr-actions';
    const copyBtn = document.createElement('button');
    copyBtn.type = 'button';
    copyBtn.textContent = 'Copy filled prompt';
    const close = document.createElement('button');
    close.type = 'button';
    close.textContent = 'Close';
    close.addEventListener('click', () => { panel.hidden = true; panel.replaceChildren(); });
    actions.append(copyBtn);
    panel.append(preview, actions, close);
    copyBtn.addEventListener('click', () => copy(preview.textContent, copyBtn));

    function paint() {
      let text = raw;
      for (const [k, input] of Object.entries(inputs)) {
        const value = input.value.trim() || `[${k.replace(/_/g, ' ')}]`;
        text = text.split(`{{${k}}}`).join(value);
      }
      preview.textContent = text;
    }
    paint();
  }

  apply();
})();

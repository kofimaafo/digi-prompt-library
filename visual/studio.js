/* Visual production studio. Deterministic prompt composition. */
(() => {
  'use strict';
  const form = document.querySelector('[data-vis-form]');
  const out = document.querySelector('[data-vis-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const clean = s => (s || '').trim().replace(/\s+/g, ' ');

  function block(title, text) {
    const wrap = el('div');
    wrap.append(el('h4', null, title));
    const pre = el('pre'); pre.textContent = text; pre.tabIndex = 0;
    wrap.append(pre);
    return wrap;
  }

  function render() {
    const subject = clean(form.subject.value) || 'a subject';
    const place = clean(form.place.value);
    const light = form.light.value, lens = form.lens.value, style = form.style.value;
    const ratio = form.ratio.value, motion = form.motion.value;
    const dur = Math.max(2, Math.min(15, Number(form.duration.value) || 5));
    const negative = clean(form.negative.value);

    const base = [subject, place, light, lens, style].filter(Boolean).join(', ');
    const imagePrompt = `${base}, ${ratio} aspect ratio.` + (negative ? `\n\nAvoid: ${negative}.` : '');
    const videoPrompt = `${base}, ${motion}, ${dur} seconds, ${ratio} aspect ratio, consistent lighting and wardrobe across the shot.` + (negative ? `\n\nAvoid: ${negative}.` : '');
    const shot = `Shot 01 | ${subject} | ${lens} | ${motion} | ${dur}s | ${ratio} | audio: ambient only`;

    const checklist = [
      'Product colours and packaging match the real item.',
      'Hands, faces, reflections and text inspected at full size.',
      'No recognisable real person without written consent.',
      'Synthetic media labelled where the audience could be misled.',
      'Platform terms checked for commercial use today.',
      'Format, safe areas and captions checked on a phone.'
    ];
    const ul = el('ul');
    checklist.forEach(c => ul.append(el('li', null, c)));

    out.replaceChildren(
      el('h4', null, 'Image prompt'),
      block('Paste into your image tool', imagePrompt),
      el('h4', null, 'Video prompt'),
      block('Paste into your video tool', videoPrompt),
      el('h4', null, 'Shot list line'),
      block('Add to the shot list', shot),
      el('h4', null, 'Before you publish'),
      ul
    );
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

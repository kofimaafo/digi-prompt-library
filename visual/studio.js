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
    wrap.append(el('p', 'cy-small', title));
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
      block('One line for your shot list', shot),
      el('h4', null, 'Before you publish'),
      ul
    );
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

/* Storyboard builder: frames, timings and a shot list that adds up. */
(() => {
  'use strict';
  const form = document.querySelector('[data-sb-form]');
  const out = document.querySelector('[data-sb-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const clean = s => (s || '').trim().replace(/\s+/g, ' ');
  const clamp = (n, lo, hi) => Math.max(lo, Math.min(hi, n));

  const SIZES = ['establishing wide', 'wide', 'medium', 'medium close', 'close-up', 'insert', 'over-shoulder'];
  const CAMERA = {
    documentary: ['handheld follow', 'static locked off', 'slow pan right', 'static locked off', 'slow push in'],
    cinematic: ['slow push in', 'dolly left', 'crane up', 'static locked off', 'slow pull out'],
    'social advert': ['fast push in', 'whip pan', 'handheld follow', 'static locked off', 'quick zoom out'],
    explainer: ['static locked off', 'slow pan right', 'static locked off', 'slow push in', 'static locked off']
  };
  const AUDIO = ['ambient only', 'nat sound and dialogue', 'voiceover line', 'ambient and music bed', 'nat sound only'];

  const stamp = tenths => {
    const s = tenths / 10;
    return `${Math.floor(s / 60)}:${String(Math.floor(s % 60)).padStart(2, '0')}.${tenths % 10}`;
  };

  function clausesOf(brief) {
    const parts = brief.split(/\s*[,;]\s*|\s+then\s+|\s+and\s+/).map(s => s.trim()).filter(Boolean);
    return parts.length ? parts : [brief || 'the main action'];
  }

  function render() {
    const brief = clean(form.brief.value) || 'a scene';
    const shots = clamp(Math.round(Number(form.shots.value) || 6), 3, 12);
    const total = clamp(Math.round(Number(form.total.value) || 30), 6, 180);
    const style = form.style.value, ratio = form.ratio.value;
    const clauses = clausesOf(brief);

    // First and last frames carry slightly more time; the rest split evenly.
    const weights = Array.from({ length: shots }, (_, i) => (i === 0 ? 1.2 : i === shots - 1 ? 1.15 : 1));
    const sum = weights.reduce((a, b) => a + b, 0);
    let remaining = Math.round(total * 10);
    const tenths = weights.map((w, i) => {
      if (i === shots - 1) return remaining;
      const t = Math.max(4, Math.round((w / sum) * total * 10));
      remaining -= t;
      return t;
    });

    let clock = 0;
    const lines = [];
    const blocks = [];
    for (let i = 0; i < shots; i++) {
      const start = clock, end = clock + tenths[i];
      clock = end;
      const size = SIZES[i % SIZES.length];
      const camera = CAMERA[style][i % CAMERA[style].length];
      const audio = AUDIO[i % AUDIO.length];
      const clause = clauses[i % clauses.length];
      const action = i < clauses.length ? clause : `detail of ${clause}`;
      lines.push(`${String(i + 1).padStart(2, '0')}  ${stamp(start)}-${stamp(end)}  ${(tenths[i] / 10).toFixed(1)}s  ${size}  ${action}  | camera: ${camera} | audio: ${audio}`);

      const box = el('div');
      box.append(el('h4', null, `Frame ${String(i + 1).padStart(2, '0')} · ${stamp(start)} to ${stamp(end)} · ${(tenths[i] / 10).toFixed(1)}s`));
      box.append(el('p', null, `${size}. ${action}. Camera: ${camera}. Audio: ${audio}.`));
      blocks.push(box);
    }

    const summary = el('p');
    summary.append(el('strong', null, `${shots} frames · ${total} seconds · ${(total / shots).toFixed(1)}s average · ${ratio} · `));
    summary.append(document.createTextNode(style));

    const pre = el('pre');
    pre.textContent = `Storyboard · ${style} · ${ratio} · ${total}s\n\n` + lines.join('\n') + `\n\nTotal ${total}s, planned ${(clock / 10).toFixed(1)}s.`;
    pre.tabIndex = 0;

    out.replaceChildren();
    out.append(summary);
    out.append(el('h4', null, 'Shot list'));
    out.append(pre);
    out.append(el('h4', null, 'Frame by frame'));
    blocks.forEach(b => out.append(b));
    out.append(el('p', 'cy-small', 'Timings are a plan, not a render. Check the cut against the audio before you generate.'));
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

/* Rights and disclosure check: questions that must be answered before publishing. */
(() => {
  'use strict';
  const form = document.querySelector('[data-rr-form]');
  const out = document.querySelector('[data-rr-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };

  function render() {
    const use = form.use.value, people = form.people.value;
    const brands = form.brands.value, place = form.place.value, mislead = form.mislead.value;
    const useLabel = form.use.options[form.use.selectedIndex].textContent;
    const must = [], check = [], stop = [];

    if (people === 'none-consent') stop.push('A recognisable real person appears without consent. Do not publish until you have written consent or the person is removed or replaced.');
    if (people === 'consented') must.push('Keep the signed release with the scope, term and territory, and do not use the image outside it.');
    if (people === 'synthetic') {
      must.push('Confirm the synthetic person does not reproduce a real, identifiable individual.');
      must.push('Label the image as synthetic wherever a viewer could mistake it for a photograph.');
    }
    if (people === 'none') check.push('Check reflections, background crowds and screens for faces you did not intend to include.');
    if (brands === 'yes') check.push('Third-party logos and trade dress need a licence or removal. Do not imply endorsement.');
    if (place === 'private') check.push('Private property needs the owner\'s permission, and some venues also restrict photography in their terms.');
    if (place === 'sacred') check.push('A site of cultural or religious importance needs a community review before the image is used commercially.');
    if (use === 'ad') {
      must.push('Apply the advertising platform\'s synthetic media rules for the placement you will buy.');
      must.push('Keep evidence for every claim the image makes, because the ad is a commercial communication.');
    }
    if (use === 'editorial') check.push('Editorial use does not cover commercial reuse. Check the tool\'s terms before it appears in an advert.');
    if (use === 'social') check.push('Check the account\'s own rules on synthetic media and paid partnership disclosure.');
    if (mislead === 'yes') must.push('Add a disclosure line in the caption and, where possible, on the image.');
    must.push('Record the tool, model version, prompt, date and reviewer with the file.');
    check.push('Read the tool\'s commercial terms as they stand today, not as they stood when you subscribed.');

    const disclosure = `Image created with [tool name] for ${useLabel.toLowerCase()}. It is a synthetic image, not a photograph of a real event.`;

    out.replaceChildren();
    const verdict = el('h4', null, stop.length ? 'Stop: a consent problem' : must.length ? 'Fix before publishing' : 'Clear to review');
    verdict.dataset.tone = stop.length ? 'bad' : must.length ? 'warn' : 'ok';
    out.append(verdict);
    out.append(el('p', null, stop.length
      ? 'One item below blocks publication. Clear it before anything else.'
      : `${must.length} must-do items and ${check.length} checks for ${useLabel.toLowerCase()}.`));

    if (stop.length) {
      out.append(el('h4', null, 'Blocks publication'));
      const ul = el('ul'); stop.forEach(s => ul.append(el('li', null, s))); out.append(ul);
    }
    if (must.length) {
      out.append(el('h4', null, 'Must do'));
      const ul = el('ul'); must.forEach(s => ul.append(el('li', null, s))); out.append(ul);
    }
    if (check.length) {
      out.append(el('h4', null, 'Check'));
      const ul = el('ul'); check.forEach(s => ul.append(el('li', null, s))); out.append(ul);
    }
    if (mislead === 'yes' || people === 'synthetic') {
      const pre = el('pre'); pre.textContent = disclosure; pre.tabIndex = 0;
      out.append(el('h4', null, 'Disclosure line to adapt'));
      out.append(pre);
    }
    out.append(el('p', 'cy-small', 'This is a checklist, not legal advice. A rights holder or a lawyer decides the hard cases.'));
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

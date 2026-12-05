/* Audio studio: voiceover plan, SRT subtitles and localisation checklist. */
(() => {
  'use strict';
  const form = document.querySelector('[data-vo-form]');
  const out = document.querySelector('[data-vo-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const block = (title, text) => {
    const wrap = el('div');
    wrap.append(el('p', 'cy-small', title));
    const pre = el('pre'); pre.textContent = text; pre.tabIndex = 0;
    wrap.append(pre);
    return wrap;
  };
  const pad = n => String(n).padStart(2, '0');
  const stamp = s => `${pad(Math.floor(s / 3600))}:${pad(Math.floor((s % 3600) / 60))}:${pad(Math.floor(s % 60))},${String(Math.round((s % 1) * 1000)).padStart(3, '0')}`;

  function sentences(text) {
    return text.replace(/\s+/g, ' ').trim().split(/(?<=[.!?])\s+/).filter(Boolean);
  }
  function wrapWords(text, maxLines = 2, maxChars = 42) {
    const words = text.split(' ');
    const lines = [];
    let line = '';
    for (const w of words) {
      if ((line + ' ' + w).trim().length > maxChars && line) { lines.push(line.trim()); line = w; }
      else line = (line + ' ' + w).trim();
    }
    if (line) lines.push(line.trim());
    const caps = [];
    for (let i = 0; i < lines.length; i += maxLines) {
      const chunk = lines.slice(i, i + maxLines);
      if (chunk.length === 1 && chunk[0].length < 12 && caps.length) caps[caps.length - 1] += ' ' + chunk[0];
      else caps.push(chunk.join('\n'));
    }
    return caps;
  }

  function render() {
    const text = form.text.value || '';
    const voice = form.voice.value;
    const cps = Math.max(8, Math.min(25, Number(form.cps.value) || 15));
    const lang = form.lang.value;
    const sents = sentences(text);
    const words = text.trim().split(/\s+/).filter(Boolean).length;

    const voLines = [];
    for (const s of sents) {
      const bits = s.split(/(?<=,)\s+/);
      let line = '';
      for (const b of bits) {
        if ((line + ' ' + b).split(/\s+/).length > 14) { voLines.push(line.trim()); line = b; }
        else line = (line + ' ' + b).trim();
      }
      if (line) voLines.push(line.trim());
    }
    const vo = voLines.join('\n/ ') + '\n\n[breath] end';
    const tts = `Voice: ${voice}. Language: ${lang}. Pace: ${cps} characters per second. Read names and figures as written. Pause at each slash. Do not add words.`;

    let srt = '', t = 0, n = 1;
    for (const s of sents) {
      for (const cap of wrapWords(s)) {
        const dur = Math.max(1.5, Math.round((cap.replace(/\n/g, ' ').length / cps) * 10) / 10);
        srt += `${n}\n${stamp(t)} --> ${stamp(t + dur)}\n${cap}\n\n`;
        t += dur; n += 1;
      }
    }

    const checklist = [
      'Test speech recognition, translation and voice generation for ' + lang + ' on the platform you will use, today.',
      'Have a native ' + lang + ' speaker review the translation and the recorded track.',
      'Build a glossary of names, places and local terms before translation.',
      'Keep the source script and the reviewed translation side by side.',
      'Record consent before cloning any real voice, with scope and an end date.',
      'Label synthetic voice where a listener could be misled.',
      'Check music and sound-effect licences separately from the voice tool.'
    ];
    const ul = el('ul'); checklist.forEach(c => ul.append(el('li', null, c)));

    out.replaceChildren();
    const head = el('p');
    head.append(el('strong', null, `${words} words · ${sents.length} sentences · `));
    head.append(document.createTextNode(`about ${Math.ceil(words / 2.5)} seconds at a natural pace.`));
    out.append(head);
    out.append(el('h4', null, 'Voiceover script'));
    out.append(block('Read with breath marks', vo));
    out.append(block('Direction for text to speech', tts));
    out.append(el('h4', null, 'Subtitles (SRT)'));
    out.append(block('Save as .srt and check against the audio', srt));
    out.append(el('h4', null, 'Localisation checklist'));
    out.append(ul);
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

/* Dub length estimator: what a translation does to the running time. */
(() => {
  'use strict';
  const form = document.querySelector('[data-dl-form]');
  const out = document.querySelector('[data-dl-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const mmss = s => `${Math.floor(s / 60)}:${String(Math.round(s % 60)).padStart(2, '0')}`;
  const clamp = (n, lo, hi) => Math.max(lo, Math.min(hi, n));

  function render() {
    const mins = clamp(Number(form.mins.value) || 0, 0, 600);
    const secs = clamp(Number(form.secs.value) || 0, 0, 59);
    const source = Math.round(mins * 60 + secs);
    const expansion = clamp(Number(form.expansion.value) || 0, 0, 60);
    const tolerance = clamp(Number(form.tolerance.value) || 0, 0, 30);
    const lang = form.lang.value;

    const dubbed = source * (1 + expansion / 100);
    const over = dubbed - source;
    const overPct = source ? (over / source) * 100 : 0;
    const fits = overPct <= tolerance;
    const cutShare = dubbed > 0 ? (over / dubbed) * 100 : 0;
    const paceFactor = source > 0 ? dubbed / source : 1;
    const perMinute = source > 0 ? over / (source / 60) : 0;

    out.replaceChildren();
    const verdict = el('h4', null, fits ? 'Fits the tolerance' : 'Over the tolerance');
    verdict.dataset.tone = fits ? 'ok' : 'warn';
    out.append(verdict);

    if (!source) {
      out.append(el('p', null, 'Enter the source duration to calculate.'));
      return;
    }

    const head = el('p');
    head.append(el('strong', null, `${mmss(source)} source → ${mmss(dubbed)} in ${lang}`));
    head.append(document.createTextNode(` · ${over >= 0 ? '+' : ''}${over.toFixed(1)}s (${overPct.toFixed(1)}%) · ${perMinute.toFixed(1)}s per source minute.`));
    out.append(head);

    const pre = el('pre');
    pre.textContent = [
      `Source            ${mmss(source)} (${source}s)`,
      `Expansion         ${expansion}% planning assumption`,
      `Target language   ${lang}`,
      `Dubbed estimate   ${mmss(dubbed)} (${dubbed.toFixed(1)}s)`,
      `Overrun           ${over >= 0 ? '+' : ''}${over.toFixed(1)}s, ${overPct.toFixed(1)}%`,
      `Tolerance         ${tolerance}% (${(source * tolerance / 100).toFixed(1)}s)`,
      `Verdict           ${fits ? 'within tolerance' : 'exceeds tolerance'}`
    ].join('\n');
    pre.tabIndex = 0;
    out.append(pre);

    out.append(el('h4', null, 'Three ways to close the gap'));
    const options = el('ul');
    options.append(el('li', null, `Raise the pace by ${((paceFactor - 1) * 100).toFixed(1)}% to fit the original duration. Above about 10% listeners start to notice, so test it.`));
    options.append(el('li', null, `Cut ${cutShare.toFixed(1)}% of the translated script, which is roughly ${Math.max(1, Math.round(cutShare / 100 * source / 2.5))} words at a natural pace.`));
    options.append(el('li', null, `Keep the full translation and let the item run ${over.toFixed(1)}s longer, then re-cut the picture or shift what follows.`));
    out.append(options);

    out.append(el('p', 'cy-small', 'The expansion figure is a planning assumption, not a measurement. Time a 60-second sample in the real language pair before you commit to a locked cut.'));
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

/* Session plan builder: a recording run sheet with clock times. */
(() => {
  'use strict';
  const form = document.querySelector('[data-sp-form]');
  const out = document.querySelector('[data-sp-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const clamp = (n, lo, hi) => Math.max(lo, Math.min(hi, n));

  function render() {
    const raw = (form.start.value || '09:00').split(':');
    const start = clamp(Number(raw[0]) || 0, 0, 23) * 60 + clamp(Number(raw[1]) || 0, 0, 59);
    const segments = clamp(Math.round(Number(form.segments.value) || 3), 1, 12);
    const segMin = clamp(Math.round(Number(form.segMin.value) || 25), 5, 120);
    const buffer = clamp(Math.round(Number(form.buffer.value) || 10), 0, 60);
    const guests = clamp(Math.round(Number(form.guests.value) || 2), 0, 8);

    const clock = m => `${String(Math.floor((m % 1440) / 60)).padStart(2, '0')}:${String(m % 60).padStart(2, '0')}`;
    let t = start;
    const rows = [];
    for (let i = 1; i <= segments; i++) {
      const from = t;
      t += segMin;
      rows.push(`${String(i).padStart(2, '0')}  ${clock(from)}-${clock(t)}  ${segMin} min  segment ${i}`);
      if (i < segments && buffer) {
        const bs = t;
        t += buffer;
        rows.push(`    ${clock(bs)}-${clock(t)}  ${buffer} min  buffer: reset, water, check levels`);
      }
    }
    const totalMin = t - start;
    const crosses = t >= 1440;

    out.replaceChildren();
    const head = el('p');
    head.append(el('strong', null, `${clock(start)} to ${clock(t)} · ${totalMin} minutes booked · ${segments} segments · ${guests} guest${guests === 1 ? '' : 's'}`));
    out.append(head);
    if (crosses) out.append(el('p', 'cy-small', 'This plan runs past midnight. Check the venue and the team.'));

    const pre = el('pre');
    pre.textContent = `Session plan · ${clock(start)} start\n\n` + rows.join('\n') + `\n\nEnd ${clock(t)}. Booked ${totalMin} minutes including ${buffer} minute buffers.`;
    pre.tabIndex = 0;
    out.append(el('h4', null, 'Run sheet'));
    out.append(pre);

    const checks = [
      `${guests} consent form${guests === 1 ? '' : 's'} signed before recording, with scope and withdrawal explained.`,
      `${Math.max(1, guests + 1)} local recordings, one per microphone, not only the call recorder.`,
      'Backup copied to a second drive before anyone leaves the room.',
      `Files named ${clock(start).replace(':', '')}-segment-number-guest-name from the start, not afterwards.`,
      'Levels checked on speech, not on a test tone, with peaks below clipping.',
      'A five-minute test recording played back before the first real take.'
    ];
    const ul = el('ul'); checks.forEach(c => ul.append(el('li', null, c)));
    out.append(el('h4', null, 'Before the first take'));
    out.append(ul);
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

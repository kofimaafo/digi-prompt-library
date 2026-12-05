/* Audio studio: voiceover plan, SRT subtitles and localisation checklist. */
(() => {
  'use strict';
  const form = document.querySelector('[data-vo-form]');
  const out = document.querySelector('[data-vo-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const block = (title, text) => {
    const wrap = el('div');
    wrap.append(el('h4', null, title));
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

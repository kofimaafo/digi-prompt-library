/* Portfolio builder. Local storage only, export by download. */
(() => {
  'use strict';
  const KEY = 'dt-portfolio-v1';
  const form = document.querySelector('[data-pf-form]');
  const out = document.querySelector('[data-pf-out]');
  const note = document.querySelector('[data-pf-note]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const read = () => { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch { return []; } };
  const write = v => { try { localStorage.setItem(KEY, JSON.stringify(v)); return true; } catch { return false; } };
  let items = read();

  function say(msg, good = true) {
    if (!note) return;
    note.hidden = !msg;
    note.dataset.ok = String(good);
    note.textContent = msg;
  }

  function card(it, i) {
    const wrap = el('article', 'edu-lesson');
    wrap.append(el('h3', null, it.title));
    const meta = el('p', 'cy-small', [it.course, it.date].filter(Boolean).join(' · ') || 'No course recorded');
    wrap.append(meta);
    if (it.problem) wrap.append(el('p', null, 'Problem: ' + it.problem));
    if (it.desc) wrap.append(el('p', null, it.desc));
    if (it.tools?.length) wrap.append(el('p', 'cy-small', 'Tools: ' + it.tools.join(', ')));
    if (it.skills?.length) wrap.append(el('p', 'cy-small', 'Skills: ' + it.skills.join(', ')));
    if (it.prompt) wrap.append(el('p', 'cy-small', 'Prompt: ' + it.prompt));
    const del = el('button', 'cy-btn', 'Remove'); del.type = 'button';
    del.addEventListener('click', () => {
      items = items.filter((_, j) => j !== i);
      write(items); render(); say('Project removed.');
    });
    wrap.append(del);
    return wrap;
  }

  function render() {
    out.replaceChildren();
    const count = el('p');
    count.append(el('strong', null, `${items.length} project${items.length === 1 ? '' : 's'} `));
    count.append(document.createTextNode('saved in this browser.'));
    out.append(count);
    if (!items.length) { out.append(el('p', 'cy-small', 'No projects yet. Add one above.')); return; }
    items.forEach((it, i) => out.append(card(it, i)));
  }

  function add() {
    const title = form.title.value.trim();
    if (title.length < 3) { say('Enter a project title of at least three characters.', false); form.title.focus(); return; }
    const it = {
      title,
      course: form.course.value.trim(),
      problem: form.problem.value.trim(),
      desc: form.desc.value.trim(),
      tools: form.tools.value.split(',').map(s => s.trim()).filter(Boolean),
      skills: form.skills.value.split(',').map(s => s.trim()).filter(Boolean),
      prompt: form.prompt.value.trim(),
      date: form.date.value || new Date().toISOString().slice(0, 10)
    };
    items.push(it);
    const ok = write(items);
    form.reset(); form.date.value = it.date;
    render();
    say(ok ? 'Project added. It stays in this browser.' : 'Added, but this browser blocked storage, so it will disappear.', ok);
  }

  function download(text, name, type) {
    const blob = new Blob([text], { type });
    const a = el('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 2000);
  }

  function markdown() {
    const lines = ['# Portfolio', '', `${items.length} project${items.length === 1 ? '' : 's'} recorded.`, ''];
    for (const it of items) {
      lines.push(`## ${it.title}`);
      if (it.course) lines.push(`*Course: ${it.course}*`);
      if (it.date) lines.push(`*Completed: ${it.date}*`);
      if (it.problem) lines.push('', `**Problem.** ${it.problem}`);
      if (it.desc) lines.push('', it.desc);
      if (it.tools?.length) lines.push('', `**Tools.** ${it.tools.join(', ')}`);
      if (it.skills?.length) lines.push('', `**Skills.** ${it.skills.join(', ')}`);
      if (it.prompt) lines.push('', '**Prompt.**', '', '> ' + it.prompt.replace(/\n/g, '\n> '));
      lines.push('');
    }
    lines.push('---', 'Generated from the DigiTransact AI portfolio builder. This record is self-declared and is not verified.');
    download(lines.join('\n'), 'portfolio.md', 'text/markdown');
  }

  document.querySelector('[data-pf-add]')?.addEventListener('click', add);
  document.querySelector('[data-pf-export]')?.addEventListener('click', () => {
    download(JSON.stringify(items, null, 2), 'portfolio.json', 'application/json');
    say('Exported as JSON.');
  });
  document.querySelector('[data-pf-markdown]')?.addEventListener('click', () => { markdown(); say('Downloaded as Markdown.'); });
  document.querySelector('[data-pf-print]')?.addEventListener('click', () => window.print());
  form.date.value = new Date().toISOString().slice(0, 10);
  render();
})();

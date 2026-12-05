/* Chunk and lexical retrieval explorer. No network calls. */
(() => {
  'use strict';
  const form = document.querySelector('[data-rag-form]');
  const out = document.querySelector('[data-rag-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const STOP = new Set(('a an and are as at be been but by can could do does for from has have how i if in into is it its may me my no not of on or our so than that the their them then there these they this to was we were what when where which who why will with within would you your').split(' '));

  function words(text) { return text.trim().split(/\s+/).filter(Boolean); }

  function chunksOf(text, size, overlap) {
    const w = words(text);
    const step = Math.max(1, size - Math.min(overlap, size - 1));
    const chunks = [];
    for (let i = 0; i < w.length; i += step) {
      const part = w.slice(i, i + size);
      if (!part.length) break;
      chunks.push({ start: i + 1, end: i + part.length, text: part.join(' ') });
      if (i + size >= w.length) break;
    }
    return chunks;
  }

  function terms(q) {
    return [...new Set(words(q.toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, ' ')).filter(t => t.length > 2 && !STOP.has(t)))];
  }

  function score(chunk, termsArr) {
    const lower = ' ' + chunk.text.toLowerCase() + ' ';
    let hits = 0, tf = 0;
    for (const t of termsArr) {
      const m = lower.match(new RegExp('\\b' + t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '\\b', 'g'));
      if (m) { hits += 1; tf += m.length; }
    }
    return { hits, score: hits + Math.min(0.9, tf * 0.1) };
  }

  function render() {
    const text = form.text.value || '';
    const size = Math.max(10, Number(form.size.value) || 30);
    const overlap = Math.max(0, Math.min(Number(form.overlap.value) || 0, size - 1));
    const query = form.query.value || '';
    const chunks = chunksOf(text, size, overlap);
    const termsArr = terms(query);
    const totalWords = words(text).length;
    const avg = chunks.length ? Math.round(chunks.reduce((s, c) => s + (c.end - c.start + 1), 0) / chunks.length) : 0;

    const ranked = chunks.map((c, i) => ({ ...c, n: i + 1, ...score(c, termsArr) }))
      .filter(c => c.hits > 0).sort((a, b) => b.score - a.score).slice(0, 3);

    out.replaceChildren();
    const summary = el('p');
    summary.append(el('strong', null, `${chunks.length} chunks `));
    summary.append(document.createTextNode(`from ${totalWords} words, average ${avg} words per chunk, about ${Math.ceil(totalWords * 1.3)} tokens. Overlap ${overlap} words.`));
    out.append(summary);

    const top = el('div');
    top.append(el('h4', null, ranked.length ? 'Passages that would be cited' : 'No passage matches'));
    if (!ranked.length) {
      top.append(el('p', null, 'Every chunk scored zero against this question. A grounded system should abstain here rather than answer from general knowledge.'));
    } else {
      const ol = el('ol');
      for (const c of ranked) {
        const li = el('li');
        li.append(el('strong', null, `Chunk ${c.n} · words ${c.start} to ${c.end} · score ${c.score.toFixed(2)}`));
        li.append(el('p', null, c.text));
        ol.append(li);
      }
      top.append(ol);
      top.append(el('p', 'cy-small', `Cited as [${ranked.map(c => c.n).join('], [')}] in this demonstration. A real system would rerank these and check each sentence against the passage.`));
    }
    out.append(top);

    const all = el('details');
    all.append(el('summary', null, `Show all ${chunks.length} chunks`));
    const ol2 = el('ol');
    for (const c of chunks) {
      const li = el('li');
      li.append(el('strong', null, `Words ${c.start} to ${c.end}`));
      li.append(el('p', null, c.text));
      ol2.append(li);
    }
    all.append(ol2);
    out.append(all);
  }
  form.addEventListener('input', render);
  render();
})();

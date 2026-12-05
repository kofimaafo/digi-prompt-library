/* Smart task discovery: client-side keyword + synonym ranking. No paid API. */
(function () {
  'use strict';
  var CFG = window.DISCOVERY_CONFIG || { suggestPromptFormEnabled: false, embeddingsEndpoint: null };
  var INDEX_URL = '/data/discovery-index.json';
  var SYN_URL = '/data/discovery-synonyms.json';
  var NO_RESULT_KEY = 'digiprompt.noResultSearches.v1';
  var cache = { index: null, syn: null };
  var roots = [];
  var embeddings = null; // Future interface: set a function returning [{url,score}] for a query.

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function norm(text) {
    return String(text || '').toLowerCase()
      .replace(/[’']/g, '')
      .replace(/[^a-z0-9\s-]/g, ' ')
      .replace(/\s+/g, ' ').trim();
  }
  var STOP = { a: 1, an: 1, the: 1, to: 1, for: 1, and: 1, or: 1, of: 1, in: 1, on: 1, with: 1, my: 1, our: 1, no: 1, not: 1, match: 1, please: 1, help: 1, need: 1, want: 1, how: 1, do: 1, i: 1, is: 1, it: 1, this: 1, that: 1 };
  function tokens(text) { return norm(text).split(' ').filter(function (w) { return w.length > 1 && !STOP[w]; }); }
  function fetchJson(url) { return fetch(url, { cache: 'no-store' }).then(function (r) { if (!r.ok) throw new Error('Could not load ' + url); return r.json(); }); }
  function loadIndex() {
    if (cache.index) return Promise.resolve(cache.index);
    return Promise.all([fetchJson(INDEX_URL), fetchJson(SYN_URL)]).then(function (r) {
      cache.index = r[0]; cache.syn = r[1]; return cache.index;
    });
  }
  function loadPrompts() {
    if (window.PROMPTS && window.PROMPTS.length) return Promise.resolve(window.PROMPTS);
    if (window.PromptData) return window.PromptData.load();
    return Promise.reject(new Error('Prompt data is unavailable.'));
  }
  function expand(tokensIn) {
    var out = {};
    tokensIn.forEach(function (t) { out[t] = true; });
    (cache.syn && cache.syn.groups || []).forEach(function (group) {
      if (group.some(function (g) { return out[g]; })) group.forEach(function (g) { out[g] = true; });
    });
    return Object.keys(out);
  }
  function scoreFields(fields, tokenList) {
    var text = norm(fields.join(' '));
    var score = 0;
    tokenList.forEach(function (t) { if (text.indexOf(t) !== -1) score += 1; });
    return score;
  }
  function promptResult(p) {
    var title = (p.UseCase || '') + ' prompt for ' + (p.Subcategory || '');
    return {
      kind: 'prompt', title: p.academyUrl ? p.UseCase : title, url: p.academyUrl || '/p/' + String(p.id).toLowerCase() + '/',
      meta: [p.Category, p.Subcategory, p.Difficulty].filter(Boolean).join(' · '),
      snippet: String(p.Prompt || '').slice(0, 140) + (String(p.Prompt || '').length > 140 ? '…' : ''),
      score: 0,
    };
  }

  function stem(w) { return w.replace(/(ing|ies|es|s)$/, ''); }
  var docCache = null;
  function buildDocs(prompts) {
    if (docCache && docCache.n === prompts.length) return docCache;
    var docs = prompts.map(function (p) {
      var hi = {}, body = {};
      tokens([p.UseCase, p.Subcategory, p.Category].join(' ')).forEach(function (t) { hi[stem(t)] = true; });
      tokens(p.Prompt).forEach(function (t) { body[stem(t)] = true; });
      return { p: p, hi: hi, body: body };
    });
    var df = {};
    docs.forEach(function (d) {
      var seen = {};
      Object.keys(d.hi).concat(Object.keys(d.body)).forEach(function (w) { if (!seen[w]) { seen[w] = true; df[w] = (df[w] || 0) + 1; } });
    });
    docCache = { n: prompts.length, docs: docs, df: df };
    return docCache;
  }
  function weightedTerms(query) {
    var base = tokens(query), out = {};
    base.forEach(function (t) { out[stem(t)] = 1; });
    (cache.syn && cache.syn.groups || []).forEach(function (group) {
      if (group.some(function (g) { return base.indexOf(g) !== -1; })) {
        group.forEach(function (g) { var s = stem(g); if (!(s in out)) out[s] = 0.5; });
      }
    });
    return out;
  }

  function rank(query, index, prompts) {
    var exp = expand(tokens(query));
    var built = buildDocs(prompts.concat(index.academyPrompts || [])), N = built.docs.length;
    var terms = weightedTerms(query);
    function idf(w) { return Math.log(1 + N / (1 + (built.df[w] || 0))); }

    var scored = built.docs.map(function (d) {
      var s = 0;
      Object.keys(terms).forEach(function (t) {
        if (d.hi[t]) s += 2 * terms[t] * idf(t);
        else if (d.body[t]) s += terms[t] * idf(t);
      });
      return { d: d, s: s };
    }).filter(function (r) { return r.s > 0; });
    scored.sort(function (a, b) { return b.s - a.s; });

    var seen = {}, promptRows = [];
    for (var i = 0; i < scored.length && promptRows.length < 5; i++) {
      var p = scored[i].d.p, key = (p.UseCase || '') + '|' + (p.Subcategory || '');
      if (seen[key]) continue;
      seen[key] = true;
      var r = promptResult(p); r.score = scored[i].s; promptRows.push(r);
    }

    var lessonRows = index.lessons.map(function (l) { return { kind: 'lesson', title: l.title, url: l.url, meta: l.type + ' · ' + l.level, snippet: l.level + ' · ' + l.type, score: scoreFields([l.title, l.level, l.type], exp) }; }).filter(function (r) { return r.score > 0; });
    lessonRows.sort(function (a, b) { return b.score - a.score; });
    var pathRows = index.paths.map(function (p) { return { kind: 'path', title: p.title, url: p.url, meta: p.audience, snippet: p.summary, score: scoreFields([p.title, p.audience, p.summary, p.outcome, p.keywords, p.steps ? p.steps.join(' ') : ''], exp) }; }).filter(function (r) { return r.score > 0; });
    pathRows.sort(function (a, b) { return b.score - a.score; });
    return { prompts: promptRows, lessons: lessonRows.slice(0, 2), path: pathRows[0] || null, bestPrompt: promptRows.length ? promptRows[0].score : 0 };
  }
  function rememberNoResult(query) {
    try {
      var rows = JSON.parse(localStorage.getItem(NO_RESULT_KEY) || '[]');
      rows = rows.filter(function (r) { return r.query !== query; });
      rows.unshift({ query: query, page: location.pathname, at: new Date().toISOString() });
      localStorage.setItem(NO_RESULT_KEY, JSON.stringify(rows.slice(0, 30)));
    } catch (e) {}
  }
  function renderResults(root, result, query) {
    var out = root.querySelector('[data-discovery-results]');
    out.hidden = false;
    var html = '';
    if (result.prompts.length) {
      html += '<h3>Top prompts</h3><ol class="discovery-list">' + result.prompts.map(function (r) { return '<li><a href="' + esc(r.url) + '"><strong>' + esc(r.title) + '</strong></a><span>' + esc(r.meta) + '</span><small>' + esc(r.snippet) + '</small></li>'; }).join('') + '</ol>';
    }
    if (result.lessons.length) {
      html += '<h3>Lessons</h3><ol class="discovery-list">' + result.lessons.map(function (r) { return '<li><a href="' + esc(r.url) + '"><strong>' + esc(r.title) + '</strong></a><span>' + esc(r.meta) + '</span></li>'; }).join('') + '</ol>';
    }
    if (result.path) {
      html += '<h3>Best path</h3><div class="discovery-path"><a href="' + esc(result.path.url) + '"><strong>' + esc(result.path.title) + '</strong></a><p>' + esc(result.path.meta) + '</p><p>' + esc(result.path.snippet) + '</p></div>';
    }
    if (!html) html = '<p class="discovery-empty">No good match yet. Try describing the outcome, the audience and the format you need.</p>';
    out.innerHTML = html;
    root.querySelector('[data-discovery-status]').textContent = html ? 'Results for “' + query + '”.' : 'No good result found.';
    var suggest = root.querySelector('[data-discovery-suggest]');
    if (result.bestPrompt < 3 && suggest && CFG.suggestPromptFormEnabled) {
      suggest.hidden = false;
      var form = suggest.querySelector('form');
      var hidden = form && form.querySelector('input[name="query"]');
      if (hidden) hidden.value = query;
    }
  }
  async function run(root, query) {
    query = String(query || '').trim();
    var status = root.querySelector('[data-discovery-status]');
    var out = root.querySelector('[data-discovery-results]');
    if (!query) { status.textContent = 'Describe a task to get suggestions.'; out.hidden = true; return; }
    status.textContent = 'Searching prompts, lessons and paths…';
    try {
      var index = await loadIndex();
      var prompts = await loadPrompts();
      var result = rank(query, index, prompts);
      if (embeddings) {
        var semantic = await embeddings(query, index);
        // Future embeddings can be merged here; the keyword result remains the fallback.
        if (semantic && semantic.length) result = semantic[0] || result;
      }
      if (result.bestPrompt < 3) rememberNoResult(query);
      renderResults(root, result, query);
    } catch (e) {
      status.textContent = 'Search is unavailable right now. Check your connection and try again.';
      out.hidden = true;
      rememberNoResult(query);
    }
  }
  function mount(root) {
    if (root.getAttribute('data-discovery-mounted')) return;
    root.setAttribute('data-discovery-mounted', '1');
    var form = root.querySelector('form');
    if (form) form.addEventListener('submit', function (e) { e.preventDefault(); run(root, root.querySelector('[data-discovery-input]').value); });
    var suggest = root.querySelector('[data-discovery-suggest]');
    if (suggest && !CFG.suggestPromptFormEnabled) suggest.hidden = true;
  }
  document.addEventListener('DOMContentLoaded', function () {
    roots = Array.prototype.slice.call(document.querySelectorAll('[data-discovery]'));
    roots.forEach(mount);
  });
  window.Discovery = {
    search: function (query) { return roots[0] ? run(roots[0], query) : Promise.reject(new Error('No discovery box')); },
    load: loadIndex,
    rankings: rank,
    embeddings: embeddings,
    setEmbeddings: function (fn) { embeddings = typeof fn === 'function' ? fn: null; },
    noResultKey: NO_RESULT_KEY,
    config: CFG,
  };
})();

/* Digi Prompt Library — client-side app
 * Renders the home page (search results, categories, use-cases, difficulty)
 * and per-category browsing using the dataset shipped in data.js.
 */
(function () {
  'use strict';

  // ---------- helpers ----------
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.from((root || document).querySelectorAll(sel)); }
  function bindCopy(button, text) {
    if (!button) return;
    var label = button.textContent, timer;
    button.addEventListener('click', async function () {
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) await navigator.clipboard.writeText(text);
        else {
          var ta = document.createElement('textarea');
          ta.value = text; document.body.appendChild(ta); ta.select();
          try { if (!document.execCommand('copy')) throw Error('copy'); }
          finally { ta.remove(); button.focus(); }
        }
        button.textContent = 'Copied';
      } catch (e) { button.textContent = 'Select and copy the text'; }
      clearTimeout(timer); timer = setTimeout(function () { button.textContent = label; }, 1800);
    });
  }
  var guidePrompt = $('#guide-prompt');
  if (guidePrompt) { bindCopy($('#copy-btn'), guidePrompt.textContent); return; }
  function getParam(name) {
    var m = new RegExp('[?&]' + name + '=([^&]*)').exec(window.location.search);
    return m ? decodeURIComponent(m[1].replace(/\+/g, ' ')) : '';
  }
  function esc(s) {
    if (s === undefined || s === null) return '';
    return String(s).replace(/[&<>"']/g, function (c) {
      return ({ '&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;' })[c];
    });
  }
  function highlight(text, query) {
    var t = esc(text);
    if (!query) return t;
    var q = query.trim();
    if (!q) return t;
    try {
      var re = new RegExp('(' + q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig');
      return t.replace(re, '<mark>$1</mark>');
    } catch (e) { return t; }
  }
  function getDataset() {
    // data.js defines window.PROMPTS and window.SUMMARY
    return (window.PROMPTS || []);
  }
  function getSummary() {
    return window.SUMMARY || null;
  }

  // ---------- Home ----------
  window.renderHome = function () {
    var summary = getSummary();
    var dataset = getDataset();
    var subtitle = 'A curated collection of ' + dataset.length.toLocaleString() +
      ' production-grade prompts.';
    var subEl = $('#hero-subtitle');
    if (subEl) subEl.textContent = subtitle;

    // stats
    var stats = [
      { num: dataset.length.toLocaleString(), lbl: 'Prompts' },
      { num: summary ? Object.keys(summary.byCategory).length : 0, lbl: 'Categories' },
      { num: summary ? summary.subcategoriesCount : 0, lbl: 'Subcategories' },
      { num: summary ? summary.useCasesCount : 0, lbl: 'Use cases' }
    ];
    var statRow = $('#stat-row');
    if (statRow) {
      statRow.innerHTML = stats.map(function (s) {
        return '<div class="stat-card"><div class="num">' + s.num + '</div><div class="lbl">' + s.lbl + '</div></div>';
      }).join('');
    }

    // category grid
    var CAT_IMAGES = {
      'Coding & Development':         'assets/images/cat-coding.jpg',
      'Content Creation & Writing':   'assets/images/cat-writing.jpg',
      'Analysis & Research':          'assets/images/cat-analysis.jpg',
      'Learning & Education':         'assets/images/cat-learning.jpg',
      'Strategy & Planning':          'assets/images/cat-strategy.jpg',
      'Communication & Interpersonal':'assets/images/cat-communication.jpg'
    };
    var grid = $('#cat-grid');
    if (grid && summary) {
      var cats = Object.keys(summary.byCategory);
      grid.innerHTML = cats.map(function (cat) {
        var n = summary.byCategory[cat];
        var subs = (summary.byCategorySubs[cat] || []).slice(0, 4).join(' · ');
        var href = 'category.html?cat=' + encodeURIComponent(cat);
        var img = CAT_IMAGES[cat] || 'assets/images/hero.jpg';
        return '<a class="cat-card" href="' + href + '">' +
                 '<div class="img" style="background-image:url(\'' + img + '\')"></div>' +
                 '<div class="body">' +
                   '<div class="name">' + esc(cat) + '</div>' +
                   '<div class="count">' + n + ' prompts</div>' +
                   '<div class="subs">' + esc(subs || '') + '</div>' +
                   '<div class="arrow" aria-hidden="true">→</div>' +
                 '</div>' +
               '</a>';
      }).join('');
    }

    // use case chips — only show chips with a meaningful count, link to category not use-case
    var chips = $('#use-case-chips');
    if (chips && summary) {
      var useCases = Object.keys(summary.byUseCase)
        .map(function (k) { return { name: k, n: summary.byUseCase[k] }; })
        .filter(function (x) { return x.n >= 5; })
        .sort(function (a, b) { return b.n - a.n; })
        .slice(0, 30);
      chips.innerHTML = useCases.map(function (uc) {
        return '<a class="chip" href="category.html?cat=__all__&q=' + encodeURIComponent(uc.name) + '">' +
                 esc(uc.name) + '<span class="n">' + uc.n + '</span>' +
               '</a>';
      }).join('');
    }

    // difficulty bars
    var diffBars = $('#diff-bars');
    if (diffBars && summary) {
      var total = dataset.length || 1;
      diffBars.innerHTML = Object.keys(summary.byDifficulty).map(function (d) {
        var n = summary.byDifficulty[d];
        var pct = Math.round((n / total) * 100);
        return '<div class="diff-bar">' +
                 '<div>' + esc(d) + '</div>' +
                 '<div class="track"><div class="fill" style="width:' + pct + '%"></div></div>' +
                 '<div style="text-align:right;color:var(--muted)">' + n + ' (' + pct + '%)</div>' +
               '</div>';
      }).join('');
    }

    // search wiring
    var form = $('#global-search');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var q = $('#q', form).value.trim();
        var d = $('#diff', form).value;
        var url = 'category.html?cat=__all__&q=' + encodeURIComponent(q);
        if (d) url += '&diff=' + encodeURIComponent(d);
        window.location.href = url;
      });
    }
  };

  // ---------- Category page ----------
  window.renderCategory = function () {
    var dataset = getDataset();
    var catParam = getParam('cat') || '__all__';
    var qParam = getParam('q') || '';
    var diffParam = getParam('diff') || '';
    var subParam = getParam('sub') || '';
    var pageSize = 25;
    var currentPage = parseInt(getParam('page') || '1', 10);
    if (!currentPage || currentPage < 1) currentPage = 1;

    var inCat;
    if (catParam === '__all__') {
      inCat = dataset;
      $('#crumb-cat').textContent = 'All prompts';
      $('#cat-title').textContent = 'All prompts';
      $('#cat-summary').textContent = 'Showing every prompt in the library.';
    } else {
      inCat = dataset.filter(function (r) { return r.Category === catParam; });
      $('#crumb-cat').textContent = catParam;
      $('#cat-title').textContent = catParam;
      $('#cat-summary').textContent = inCat.length + ' prompts in this category.';
    }

    // populate subcategory dropdown
    var subs = Array.from(new Set(inCat.map(function (r) { return r.Subcategory; }))).sort();
    var subSel = $('#sub');
    if (subSel) {
      subSel.innerHTML = '<option value="">Any subcategory</option>' +
        subs.map(function (s) { return '<option value="' + esc(s) + '"' + (s === subParam ? ' selected' : '') + '>' + esc(s) + '</option>'; }).join('');
    }

    // apply filters
    var filtered = inCat;
    if (diffParam) filtered = filtered.filter(function (r) { return r.Difficulty === diffParam; });
    if (subParam) filtered = filtered.filter(function (r) { return r.Subcategory === subParam; });
    if (qParam) {
      var ql = qParam.toLowerCase();
      filtered = filtered.filter(function (r) {
        return (r.Prompt || '').toLowerCase().indexOf(ql) !== -1
          || (r.Subcategory || '').toLowerCase().indexOf(ql) !== -1
          || (r.UseCase || '').toLowerCase().indexOf(ql) !== -1
          || (r.InputRequired || '').toLowerCase().indexOf(ql) !== -1;
      });
    }

    // paginate
    var totalPages = Math.max(1, Math.ceil(filtered.length / pageSize));
    if (currentPage > totalPages) currentPage = totalPages;
    var startIdx = (currentPage - 1) * pageSize;
    var pageItems = filtered.slice(startIdx, startIdx + pageSize);

    var list = $('#prompt-list');
    if (!pageItems.length) {
      list.innerHTML = '<li class="empty">No prompts match your filters.</li>';
    } else {
      list.innerHTML = pageItems.map(function (r, i) {
        var snippet = (r.Prompt || '').length > 220 ? r.Prompt.slice(0, 220) + '…' : r.Prompt;
        var href = 'prompt.html?id=' + encodeURIComponent(r.id);
        return '<li class="prompt-card">' +
                 '<div class="head">' +
                   '<span class="title">#' + (startIdx + i + 1) + ' ' + esc(r.Subcategory || '') + '</span>' +
                   '<span class="badge diff-' + esc(r.Difficulty) + '">' + esc(r.Difficulty) + '</span>' +
                   '<span class="badge">' + esc(r.UseCase || '') + '</span>' +
                 '</div>' +
                 '<div class="snippet"><a href="' + href + '" style="color:var(--text)">' + highlight(snippet, qParam) + '</a></div>' +
                 '<div class="meta">Category: ' + esc(r.Category) + '</div>' +
               '</li>';
      }).join('');
    }

    // result count + pager
    var count = $('#result-count');
    if (count) {
      var filterDesc = [];
      if (diffParam) filterDesc.push('Difficulty = ' + diffParam);
      if (subParam) filterDesc.push('Subcategory = ' + subParam);
      if (qParam) filterDesc.push('Query = "' + qParam + '"');
      count.textContent = filtered.length + ' result' + (filtered.length === 1 ? '' : 's') +
        (filterDesc.length ? ' (' + filterDesc.join(', ') + ')' : '');
    }

    var pageInfo = $('#page-info');
    if (pageInfo) pageInfo.textContent = 'Page ' + currentPage + ' of ' + totalPages;

    var prev = $('#prev');
    var next = $('#next');
    if (prev) {
      prev.disabled = currentPage <= 1;
      prev.onclick = function () { goPage(currentPage - 1); };
    }
    if (next) {
      next.disabled = currentPage >= totalPages;
      next.onclick = function () { goPage(currentPage + 1); };
    }

    function goPage(p) {
      var url = new URL(window.location.href);
      url.searchParams.set('page', String(p));
      window.location.href = url.toString();
    }

    // search wiring
    var form = $('#cat-search');
    if (form) {
      form.addEventListener('submit', function (e) {
        e.preventDefault();
        var q = $('#q', form).value.trim();
        var d = $('#diff', form).value;
        var s = $('#sub', form).value;
        var url = new URL(window.location.href);
        url.searchParams.set('page', '1');
        if (q) url.searchParams.set('q', q); else url.searchParams.delete('q');
        if (d) url.searchParams.set('diff', d); else url.searchParams.delete('diff');
        if (s) url.searchParams.set('sub', s); else url.searchParams.delete('sub');
        window.location.href = url.toString();
      });
    }
    var clear = $('#clear');
    if (clear) {
      clear.onclick = function () {
        var url = new URL(window.location.href);
        url.searchParams.delete('q');
        url.searchParams.delete('diff');
        url.searchParams.delete('sub');
        url.searchParams.set('page', '1');
        window.location.href = url.toString();
      };
    }

    // initialize form values from URL
    var qInput = $('#q');
    if (qInput) qInput.value = qParam;
    var diffSel = $('#diff');
    if (diffSel) diffSel.value = diffParam;
  };

  // ---------- Prompt detail ----------
  window.renderPromptDetail = function () {
    var id = getParam('id');
    var dataset = getDataset();
    var rec = dataset.find(function (r) { return r.id === id; });

    if (!rec) {
      $('#crumbs').innerHTML = '<a href="index.html">Home</a> &rsaquo; Not found';
      $('#prompt-title').textContent = 'Prompt not found';
      var related = $('#related-list');
      if (related) related.innerHTML = '<li class="empty">That prompt id does not exist in this catalog.</li>';
      return;
    }

    $('#crumbs').innerHTML = '<a href="index.html">Home</a> &rsaquo; ' +
      '<a href="category.html?cat=' + encodeURIComponent(rec.Category) + '">' + esc(rec.Category) + '</a> &rsaquo; ' +
      esc(rec.Subcategory);

    $('#prompt-title').textContent = rec.Subcategory + ' — prompt #' + rec.id;

    $('#prompt-meta').innerHTML = [
      '<span class="badge diff-' + esc(rec.Difficulty) + '">' + esc(rec.Difficulty) + '</span>',
      '<span class="badge">' + esc(rec.UseCase || '') + '</span>',
      '<span class="badge">' + esc(rec.Category) + '</span>'
    ].join('');

    $('#prompt-text').textContent = rec.Prompt || '';
    $('#prompt-input').textContent = rec.InputRequired || '—';

    bindCopy($('#copy-btn'), rec.Prompt || '');

    var back = $('#back-link');
    if (back) back.href = 'category.html?cat=' + encodeURIComponent(rec.Category);

    // related: same category, exclude current
    var related = dataset.filter(function (r) { return r.Category === rec.Category && r.id !== rec.id; }).slice(0, 12);
    var rl = $('#related-list');
    if (rl) {
      rl.innerHTML = related.map(function (r) {
        var snip = (r.Prompt || '').length > 180 ? r.Prompt.slice(0, 180) + '…' : r.Prompt;
        return '<li class="prompt-card">' +
                 '<div class="head">' +
                   '<span class="title">' + esc(r.Subcategory || '') + '</span>' +
                   '<span class="badge diff-' + esc(r.Difficulty) + '">' + esc(r.Difficulty) + '</span>' +
                   '<span class="badge">' + esc(r.UseCase || '') + '</span>' +
                 '</div>' +
                 '<div class="snippet"><a href="prompt.html?id=' + encodeURIComponent(r.id) + '" style="color:var(--text)">' + esc(snip) + '</a></div>' +
               '</li>';
      }).join('');
    }
  };
})();

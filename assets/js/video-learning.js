/* Video Learning Hub and end-of-lesson Deepen sections. */
(function () {
  'use strict';
  var CATALOG_URL = '/api/videos';
  var SEED_URL = '/data/video-catalog.json';
  var ROUTE_MAP_URL = '/data/video-route-map.json';
  var TOPICS_URL = '/data/video-topics.json';
  var SAVED_KEY = 'digiprompt.videoSaved.v1';
  var WATCHED_KEY = 'digiprompt.videoWatched.v1';
  function $(id) { return document.getElementById(id); }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function read(key) { try { return JSON.parse(localStorage.getItem(key) || '[]'); } catch { return []; } }
  function write(key, arr) { try { localStorage.setItem(key, JSON.stringify([...new Set(arr)])); } catch {} }
  function savedIds() { return read(SAVED_KEY); }
  function watchedIds() { return read(WATCHED_KEY); }
  function toggleSaved(id) { var a = savedIds(); a = a.indexOf(id) > -1 ? a.filter(x => x !== id) : a.concat(id); write(SAVED_KEY, a); return a; }
  function toggleWatched(id) { var a = watchedIds(); a = a.indexOf(id) > -1 ? a.filter(x => x !== id) : a.concat(id); write(WATCHED_KEY, a); return a; }
  function groupOf(v) {
    var id = v.canonicalTopicId || '';
    if (id.indexOf('lesson:') === 0 || id.indexOf('module:') === 0 || id.indexOf('category:') === 0) return id.indexOf('category:') === 0 ? 'Prompt library' : 'AI Foundations';
    if (id.indexOf('path:') === 0) return 'Professional paths';
    if (id.indexOf('tool:') === 0) return 'AI tools';
    return 'Courses & guides';
  }
  function labelOf(v) { return groupOf(v); }
  function formatDuration(sec) { if (!sec) return ''; var m = Math.round(sec / 60); return m + ' min'; }
  function card(v, featured) {
    var saved = savedIds().indexOf(v.videoId) > -1;
    var watched = watchedIds().indexOf(v.videoId) > -1;
    var title = esc(v.title);
    var author = esc(v.channel);
    var button = '<button type="button" class="pt-btn' + (featured ? ' pt-primary' : '') + '" data-video-id="' + esc(v.videoId) + '" data-video-title="' + title + '" data-video-author="' + author + '">Watch in App</button>';
    return '<article class="vh-card" data-video-card="' + esc(v.videoId) + '" data-topic="' + esc(v.canonicalTopicId) + '" data-group="' + esc(groupOf(v)) + '">' +
      '<div class="vh-media">' + (v.thumbnail ? '<img loading="lazy" width="480" height="270" src="' + esc(v.thumbnail) + '" alt="">' : '') +
      '<button type="button" class="vh-thumb" data-video-id="' + esc(v.videoId) + '" data-video-title="' + title + '" data-video-author="' + author + '" aria-label="Play ' + title + ' in this page"><span aria-hidden="true">▶</span></button>' +
      (v.duration ? '<span class="vh-duration">' + esc(formatDuration(v.duration)) + '</span>' : '') + '</div>' +
      '<div class="vh-card-body"><p class="vh-kicker">' + esc(labelOf(v)) + '</p><h3>' + title + '</h3><p class="vh-card-meta">' + author + ' · YouTube' + (v.captionAvailable === true ? ' · Captions' : '') + '</p>' +
      '<div class="vh-card-actions">' + button +
      '<button type="button" class="pt-btn" data-save-video="' + esc(v.videoId) + '" aria-pressed="' + saved + '">' + (saved ? 'Saved ✓' : 'Save') + '</button>' +
      '<button type="button" class="pt-btn" data-watched-video="' + esc(v.videoId) + '" aria-pressed="' + watched + '">' + (watched ? 'Watched ✓' : 'Mark watched') + '</button></div>' +
      '<p class="vh-card-meta">Checked ' + esc((v.lastVerified || v.lastChecked || 'date unknown').slice(0, 10)) + ' · <a href="' + esc(v.sourceUrl) + '" target="_blank" rel="noopener">YouTube source</a></p></div></article>';
  }
  function resolve(data) { return (data && data.videos ? data.videos : []).filter(v => v.status !== 'unavailable' && v.embeddingStatus !== 'disabled' && v.embeddingStatus !== 'excluded'); }
  function fetchCatalog(topic) {
    var url = CATALOG_URL + (topic ? '?topic=' + encodeURIComponent(topic) : '');
    return fetch(url, { headers: { Accept: 'application/json' } }).then(function (r) { if (!r.ok) throw new Error('api'); return r.json(); })
      .then(function (d) { return { videos: resolve(d), source: d.source }; }).catch(function () {
        return fetch(SEED_URL).then(r => r.json()).then(function (d) { return { videos: resolve(d), source: d.source }; }).catch(function () { return { videos: [], source: 'unavailable' }; });
      });
  }
  function hydrateThumbs(root) {
    if (!root) return;
    root.querySelectorAll('img').forEach(function (img) { img.addEventListener('error', function () { img.style.display = 'none'; }); });
  }

  var hub = document.getElementById('video-hub');
  if (hub) {
    var state = { all: [], group: 'all', q: '', savedOnly: false, source: '' };
    function render() {
      var list = state.all.filter(function (v) {
        if (state.group !== 'all' && groupOf(v) !== state.group) return false;
        if (state.savedOnly && savedIds().indexOf(v.videoId) === -1) return false;
        if (state.q && ((v.title || '') + ' ' + (v.channel || '') + ' ' + labelOf(v)).toLowerCase().indexOf(state.q) === -1) return false;
        return true;
      });
      var grid = document.getElementById('video-grid');
      if (grid) { grid.innerHTML = list.map(function (v) { return card(v, false); }).join('') || '<p class="vh-empty">No video resources match these filters. The written lessons remain complete without video.</p>'; hydrateThumbs(grid); }
      var count = document.getElementById('video-count'); if (count) count.textContent = list.length + ' video resource' + (list.length === 1 ? '' : 's');
      var groups = [...new Set(state.all.map(groupOf))];
      var select = document.getElementById('video-groups');
      if (select) select.innerHTML = '<option value="all">All learning areas</option>' + groups.map(function (g) { return '<option value="' + esc(g) + '">' + esc(g) + '</option>'; }).join('');
      var stats = document.getElementById('vh-video-stat'); if (stats) stats.textContent = state.all.length;
      var feature = document.getElementById('vh-feature');
      if (feature && state.all[0]) {
        var v = state.all[0];
        feature.innerHTML = '<div class="vh-feature-media">' + (v.thumbnail ? '<img src="' + esc(v.thumbnail) + '" alt="" loading="lazy">' : '') + '<button type="button" class="vh-play" data-video-id="' + esc(v.videoId) + '" data-video-title="' + esc(v.title) + '" data-video-author="' + esc(v.channel) + '" aria-label="Play ' + esc(v.title) + ' in this page"><span aria-hidden="true">▶</span></button></div>' +
          '<div class="vh-feature-body"><p class="vh-kicker">Featured tutorial · ' + esc(labelOf(v)) + '</p><h2>' + esc(v.title) + '</h2><p>' + esc(v.channel) + ' · YouTube · checked ' + esc((v.lastVerified || 'date unknown').slice(0, 10)) + '</p><button type="button" class="pt-btn pt-primary" data-video-id="' + esc(v.videoId) + '" data-video-title="' + esc(v.title) + '" data-video-author="' + esc(v.channel) + '">Watch in App</button> <a class="pt-btn" href="' + esc(v.sourceUrl) + '" target="_blank" rel="noopener">YouTube source</a></div>';
        hydrateThumbs(feature);
      }
      var note = document.getElementById('vh-source-note');
      if (note) note.textContent = state.source === 'verified-seed' ? 'Showing manually verified seed resources. Automatic discovery is waiting for its first maintenance run.' : 'Resources are loaded from the verified server catalog.';
    }
    fetchCatalog().then(function (r) { state.all = r.videos; state.source = r.source; render(); });
    fetch(TOPICS_URL).then(r => r.json()).then(function (d) { var el = document.getElementById('vh-topic-stat'); if (el) el.textContent = (d.topics || []).length; }).catch(function () {});
    var search = document.getElementById('video-search'); if (search) search.addEventListener('input', function (e) { state.q = e.target.value.toLowerCase(); render(); });
    var groups = document.getElementById('video-groups'); if (groups) groups.addEventListener('change', function (e) { state.group = e.target.value; render(); });
    var saved = document.getElementById('video-saved'); if (saved) saved.addEventListener('change', function (e) { state.savedOnly = e.target.checked; render(); });
  }

  /* End-of-lesson section for routes with a canonical topic mapping. */
  if (!document.querySelector('.af-video-tutorial') && document.querySelector('main') && !document.getElementById('video-hub')) {
    fetch(ROUTE_MAP_URL).then(r => r.json()).then(function (map) {
      var path = location.pathname.replace(/\.html$/, '').replace(/\/$/, '') || '/';
      var topic = map[path] || map[location.pathname.replace(/\/$/, '')];
      if (!topic) return;
      return fetchCatalog(topic).then(function (r) {
        if (!r.videos.length) return;
        var m = document.querySelector('main'); var sec = document.createElement('section');
        sec.className = 'af-video-tutorial'; sec.id = 'deepen-your-understanding';
        sec.innerHTML = '<h2>Deepen Your Understanding</h2><p>Reinforce what you have learned with recommended video tutorials from trusted educational creators.</p><div class="af-video-grid">' + r.videos.slice(0, 3).map(function (v) { return card(v, false); }).join('') + '</div>';
        m.appendChild(sec); hydrateThumbs(sec);
      });
    }).catch(function () {});
  }

  document.addEventListener('click', function (e) {
    var save = e.target.closest('[data-save-video]');
    if (save) { var id = save.getAttribute('data-save-video'); var a = toggleSaved(id); save.setAttribute('aria-pressed', a.indexOf(id) > -1); save.textContent = a.indexOf(id) > -1 ? 'Saved ✓' : 'Save'; return; }
    var watched = e.target.closest('[data-watched-video]');
    if (watched) { var id2 = watched.getAttribute('data-watched-video'); var w = toggleWatched(id2); watched.setAttribute('aria-pressed', w.indexOf(id2) > -1); watched.textContent = w.indexOf(id2) > -1 ? 'Watched ✓' : 'Mark watched'; }
  });
})();

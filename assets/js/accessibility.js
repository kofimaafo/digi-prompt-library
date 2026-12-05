/* DigiTransact AI Education Centre — accessibility toolbar, settings, read aloud, keyboard support.
   Loaded on every page. No framework, no overlay vendor. */
(function () {
  'use strict';

  var KEY = 'digiprompt.a11y.v1';
  var root = document.documentElement;
  var store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { store = {}; }

  var defaults = {
    theme: 'dark',
    contrast: 'default',
    textSize: '100',
    lineSpacing: 'normal',
    letterSpacing: 'normal',
    motion: 'auto',
    largeCursor: false,
    strongFocus: false,
    simplified: false,
    screenReaderMode: false,
    ttsRate: '1',
    voice: '',
    voiceConfirm: true
  };
  var s = Object.assign({}, defaults, store);

  function save() { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {} }
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $$(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  /* ---------- live regions ---------- */
  function liveRegions() {
    if ($('#a11y-live-polite')) return;
    var wrap = document.createElement('div');
    wrap.className = 'a11y-visually-hidden';
    wrap.innerHTML = '<div id="a11y-live-polite" role="status" aria-live="polite" aria-atomic="true"></div>' +
      '<div id="a11y-live-assertive" role="alert" aria-live="assertive" aria-atomic="true"></div>';
    document.body.appendChild(wrap);
  }
  var announceTimer;
  function announce(message, assertive) {
    var el = document.getElementById(assertive ? 'a11y-live-assertive' : 'a11y-live-polite');
    if (!el || !message) return;
    clearTimeout(announceTimer);
    el.textContent = '';
    announceTimer = setTimeout(function () { el.textContent = message; }, 60);
  }

  /* ---------- settings application ---------- */
  function systemTheme() {
    return window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  }
  function apply() {
    var theme = s.theme === 'system' ? systemTheme() : s.theme;
    root.setAttribute('data-a11y-theme', theme);
    root.setAttribute('data-a11y-contrast', s.contrast === 'default' ? 'normal' : s.contrast);
    if (s.textSize === '100') root.removeAttribute('data-a11y-text'); else root.setAttribute('data-a11y-text', s.textSize);
    if (s.lineSpacing === 'normal') root.removeAttribute('data-a11y-line'); else root.setAttribute('data-a11y-line', s.lineSpacing);
    if (s.letterSpacing === 'normal') root.removeAttribute('data-a11y-letter'); else root.setAttribute('data-a11y-letter', s.letterSpacing);
    root.setAttribute('data-a11y-motion', s.motion);
    root.setAttribute('data-a11y-cursor', s.largeCursor ? 'large' : 'normal');
    root.setAttribute('data-a11y-focus', s.strongFocus ? 'strong' : 'normal');
    root.setAttribute('data-a11y-simple', s.simplified ? 'on' : 'off');
    root.setAttribute('data-a11y-sr', s.screenReaderMode ? 'on' : 'off');
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute('content', theme === 'light' ? '#f4f7ff' : '#0a3fa8');
    document.dispatchEvent(new CustomEvent('digiprompt: a11y-change', { detail: s }));
  }

  /* ---------- dialog markup ---------- */
  function selectField(id, label, options, value, help) {
    var opts = options.map(function (o) {
      var val = Array.isArray(o) ? o[0] : o;
      var text = Array.isArray(o) ? o[1] : o;
      return '<option value="' + val + '"' + (String(val) === String(value) ? ' selected' : '') + '>' + text + '</option>';
    }).join('');
    return '<label class="a11y-field" for="' + id + '"><span>' + label + '</span><select id="' + id + '">' + opts + '</select>' +
      (help ? '<span class="a11y-help">' + help + '</span>' : '') + '</label>';
  }

  function buildDialog() {
    var d = document.createElement('dialog');
    d.className = 'a11y-panel';
    d.id = 'a11y-panel';
    d.setAttribute('aria-labelledby', 'a11y-panel-title');
    d.setAttribute('aria-modal', 'true');
    d.innerHTML =
      '<div class="a11y-panel-head"><h2 id="a11y-panel-title">Accessibility settings</h2>' +
      '<button type="button" class="a11y-btn" id="a11y-close">Close</button></div>' +
      '<div class="a11y-panel-body">' +
      '<p class="a11y-help">These settings apply across DigiTransact AI Education Centre and are saved on this device. The site works without them. ' +
      'Use <span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">A</span> to open this panel, and <span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">R</span> to read the page.</p>' +
      '<fieldset><legend>Appearance</legend><div class="a11y-grid">' +
      selectField('a11y-theme', 'Colour theme', [['system', 'Match device'], ['dark', 'Dark'], ['light', 'Light']], s.theme) +
      selectField('a11y-contrast', 'Contrast', [['default', 'Default'], ['high', 'High contrast'], ['enhanced', 'Enhanced contrast']], s.contrast) +
      selectField('a11y-text', 'Text size', [['100', '100%'], ['125', '125%'], ['150', '150%'], ['175', '175%'], ['200', '200%']], s.textSize) +
      '</div></fieldset>' +
      '<fieldset><legend>Spacing and layout</legend><div class="a11y-grid">' +
      selectField('a11y-line', 'Line spacing', [['normal', 'Default'], ['1.6', '1.6'], ['1.8', '1.8'], ['2', '2.0']], s.lineSpacing) +
      selectField('a11y-letter', 'Letter spacing', [['normal', 'Default'], ['wide', 'Wide'], ['wider', 'Wider']], s.letterSpacing) +
      '</div>' +
      '<label class="a11y-check"><input type="checkbox" id="a11y-simple"' + (s.simplified ? ' checked' : '') + '> Simplified page layout</label>' +
      '<label class="a11y-check"><input type="checkbox" id="a11y-cursor"' + (s.largeCursor ? ' checked' : '') + '> Large cursor</label>' +
      '<label class="a11y-check"><input type="checkbox" id="a11y-focus-strong"' + (s.strongFocus ? ' checked' : '') + '> Enhanced keyboard focus</label>' +
      '</fieldset>' +
      '<fieldset><legend>Motion and presentation</legend>' +
      selectField('a11y-motion', 'Motion', [['auto', 'Match device'], ['reduce', 'Reduce motion'], ['full', 'Full motion']], s.motion) +
      '<label class="a11y-check"><input type="checkbox" id="a11y-sr"' + (s.screenReaderMode ? ' checked' : '') + '> Screen-reader-friendly presentation</label>' +
      '</fieldset>' +
      '<fieldset><legend>Read aloud</legend>' +
      '<p class="a11y-help">DigiTransact AI uses your device\'s built-in voices (no paid service). Audio only starts when you press a play button. ' +
      'If you use a screen reader, you may prefer to pause it before listening.</p>' +
      '<div class="a11y-grid">' +
      selectField('a11y-rate', 'Reading speed', [['0.8', 'Slower'], ['1', 'Normal'], ['1.2', 'Faster'], ['1.5', 'Fast']], s.ttsRate) +
      '<label class="a11y-field" for="a11y-voice"><span>Voice</span><select id="a11y-voice"><option value="">Device default</option></select></label>' +
      '</div>' +
      '<p class="a11y-help">Per-page controls: use the <strong>Listen to this page</strong> bar near the page heading, or the buttons here.</p>' +
      '<div class="a11y-actions"><button type="button" class="a11y-btn primary" id="a11y-tts-play">Play page</button>' +
      '<button type="button" class="a11y-btn" id="a11y-tts-pause">Pause</button>' +
      '<button type="button" class="a11y-btn" id="a11y-tts-stop">Stop</button></div>' +
      '</fieldset>' +
      '<fieldset><legend>Voice Assist (optional)</legend>' +
      '<p class="a11y-help">Voice Assist is experimental and needs microphone permission. It only starts when you press <strong>Start voice assist</strong>. ' +
      'Every voice command has a keyboard equivalent. Commands: "open prompt library", "open learning centre", "open academy", "open agent studio", ' +
      '"search for …", "read this page", "stop reading", "go back", "help".</p>' +
      '<p class="a11y-help" id="a11y-voice-support">Checking microphone/browser support…</p>' +
      '<label class="a11y-check"><input type="checkbox" id="a11y-voice-confirm"' + (s.voiceConfirm ? ' checked' : '') + '> Speak a confirmation for each command</label>' +
      '<div class="a11y-actions"><button type="button" class="a11y-btn" id="a11y-voice-start">Start voice assist</button>' +
      '<button type="button" class="a11y-btn" id="a11y-voice-stop">Stop voice assist</button></div>' +
      '<p class="a11y-help" id="a11y-voice-status" role="status" aria-live="polite">Voice assist is off.</p>' +
      '</fieldset>' +
      '<fieldset><legend>Accessibility Assistant</legend>' +
      '<p class="a11y-help">A built-in, rule-based assistant. It explains the page you are on, checks basic accessibility, and suggests settings. It does not contact an external AI service and never changes settings without you.</p>' +
      '<div class="a11y-actions"><button type="button" class="a11y-btn" id="a11y-assistant-open">Open Accessibility Assistant</button></div>' +
      '</fieldset>' +
      '<fieldset><legend>Voice input (dictation)</legend>' +
      '<p class="a11y-help">Dictation adds text to the field you were last using. It never submits a form and it does not start until you press the button. Keyboard shortcut: <span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">D</span>.</p>' +
      '<p class="a11y-help" id="a11y-dictate-support">Checking microphone support…</p>' +
      '<div class="a11y-actions"><button type="button" class="a11y-btn" id="a11y-dictate">Dictate into the focused field</button></div>' +
      '<p class="a11y-help" id="a11y-dictate-status" role="status" aria-live="polite">Dictation is off.</p>' +
      '</fieldset>' +
      '<fieldset><legend>Keyboard shortcuts</legend>' +
      '<p class="a11y-help"><span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">A</span> accessibility settings; ' +
      '<span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">R</span> read the page; ' +
      '<span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">D</span> dictate into the focused field; ' +
      '<span class="a11y-kbd">Alt</span> + <span class="a11y-kbd">Shift</span> + <span class="a11y-kbd">R</span> stop reading. ' +
      'Tab and Shift + Tab move through controls; Escape closes dialogs and menus; arrow keys move through tabs and menu items. ' +
      'Browser and screen-reader shortcuts are not intercepted.</p>' +
      '</fieldset>' +
      '</div>' +
      '<div class="a11y-panel-foot"><button type="button" class="a11y-btn" id="a11y-reset">Reset accessibility preferences</button>' +
      '<span class="a11y-help">Saved locally on this device.</span></div>';
    document.body.appendChild(d);
    return d;
  }

  /* ---------- speech synthesis ---------- */
  var tts = { queue: [], index: 0, speaking: false, paused: false, chunkEls: [], voices: [], rate: parseFloat(s.ttsRate) || 1, voiceURI: s.voice || '' };
  function synth() { return window.speechSynthesis || null; }
  function refreshVoices() {
    var syn = synth();
    if (!syn) return;
    tts.voices = syn.getVoices ? syn.getVoices() : [];
    var sel = document.getElementById('a11y-voice');
    if (!sel) return;
    var current = sel.value || tts.voiceURI;
    sel.innerHTML = '<option value="">Device default</option>' +
      tts.voices.filter(function (v) { return /^en/i.test(v.lang || ''); }).map(function (v) {
        return '<option value="' + v.voiceURI.replace(/"/g, '&quot;') + '">' + v.name + ' (' + v.lang + ')</option>';
      }).join('');
    if (current) sel.value = current;
  }
  function speechAvailable() { return !!(window.speechSynthesis && window.SpeechSynthesisUtterance); }

  function collectSections(onlyPrompt) {
    var main = document.getElementById('main-content') || document.querySelector('main');
    if (!main) return [];
    var nodes = $$('h1, h2, h3, p, li, pre, blockquote, dd, figcaption', main).filter(function (el) {
      if (el.closest('.a11y-readbar') || el.closest('.a11y-panel') || el.closest('[aria-hidden="true"]')) return false;
      if (el.closest('.prompt-guide') && onlyPrompt) return false;
      var text = (el.innerText || el.textContent || '').trim();
      if (!text || text.length < 2) return false;
      var style = window.getComputedStyle(el);
      if (style.display === 'none' || style.visibility === 'hidden') return false;
      return true;
    });
    if (onlyPrompt) {
      var pre = document.getElementById('prompt-text');
      return pre ? [pre] : [];
    }
    return nodes;
  }

  function stopSpeech(announceStop) {
    var syn = synth();
    if (syn) syn.cancel();
    tts.speaking = false;
    tts.paused = false;
    setSpeechStatus('Stopped');
    if (announceStop) announce('Reading stopped.');
  }
  function setSpeechStatus(text) {
    $$('.a11y-speech-status').forEach(function (el) { el.textContent = text; });
  }
  function speakNext() {
    var syn = synth();
    if (!syn || !tts.speaking) return;
    if (tts.index >= tts.chunkEls.length) { stopSpeech(false); setSpeechStatus('Finished reading'); announce('Finished reading the page.'); return; }
    var el = tts.chunkEls[tts.index];
    var utter = new SpeechSynthesisUtterance((el.innerText || el.textContent || '').trim());
    utter.rate = tts.rate;
    var voices = tts.voices.length ? tts.voices: (syn.getVoices ? syn.getVoices() : []);
    var chosen = tts.voiceURI ? voices.filter(function (v) { return v.voiceURI === tts.voiceURI; })[0] : null;
    if (chosen) utter.voice = chosen;
    utter.onend = function () { tts.index += 1; speakNext(); };
    utter.onerror = function () { setSpeechStatus('Speech error'); announce('Speech could not continue.', true); stopSpeech(false); };
    setSpeechStatus('Reading section ' + (tts.index + 1) + ' of ' + tts.chunkEls.length);
    syn.speak(utter);
  }
  function startSpeech(onlyPrompt) {
    if (!speechAvailable()) { announce('Read aloud is not supported in this browser.', true); return; }
    var els = collectSections(onlyPrompt);
    if (!els.length) { announce('No readable content was found on this page.', true); return; }
    var syn = synth();
    syn.cancel();
    tts.chunkEls = els;
    tts.index = 0;
    tts.speaking = true;
    tts.paused = false;
    speakNext();
    announce(onlyPrompt ? 'Reading the prompt aloud.' : 'Reading the page aloud.');
  }
  function pauseSpeech() {
    var syn = synth();
    if (!syn || !tts.speaking) return;
    if (tts.paused) { syn.resume(); tts.paused = false; setSpeechStatus('Reading'); announce('Reading resumed.'); }
    else { syn.pause(); tts.paused = true; setSpeechStatus('Paused'); announce('Reading paused.'); }
  }
  function skipSection(delta) {
    if (!tts.speaking) return;
    tts.index = Math.max(0, Math.min(tts.chunkEls.length - 1, tts.index + delta));
    synth().cancel();
    speakNext();
  }

  function buildReadbar() {
    var main = document.getElementById('main-content') || document.querySelector('main');
    if (!main || $('#a11y-readbar')) return;
    var bar = document.createElement('div');
    bar.className = 'a11y-readbar';
    bar.id = 'a11y-readbar';
    bar.setAttribute('role', 'group');
    bar.setAttribute('aria-label', 'Read aloud controls');
    var promptBtn = document.getElementById('prompt-text') ? '<button type="button" id="a11y-read-prompt">Read prompt text</button>' : '';
    bar.innerHTML = '<button type="button" class="a11y-read-toggle" id="a11y-read-toggle" aria-expanded="false" aria-controls="a11y-readbar-controls">Listen</button>' +
      '<div class="a11y-readbar-controls" id="a11y-readbar-controls">' +
      '<span class="a11y-readbar-label">Listen</span>' +
      '<button type="button" id="a11y-read-play">Read page</button>' +
      promptBtn +
      '<button type="button" id="a11y-read-pause">Pause or resume</button>' +
      '<button type="button" id="a11y-read-stop">Stop</button>' +
      '<button type="button" id="a11y-read-prev">Previous section</button>' +
      '<button type="button" id="a11y-read-next">Next section</button>' +
      '<label class="a11y-help" for="a11y-read-rate" style="display: inline-flex;gap: 8px;align-items: center">Speed</label>' +
      '<select id="a11y-read-rate" aria-label="Reading speed">' +
      '<option value="0.8">Slower</option><option value="1" selected>Normal</option><option value="1.2">Faster</option><option value="1.5">Fast</option></select>' +
      '<span class="a11y-speech-status" role="status" aria-live="polite">Ready</span></div>';
    var toggle = bar.querySelector('#a11y-read-toggle');
    toggle.addEventListener('click', function () {
      var open = bar.getAttribute('data-open') === 'true';
      bar.setAttribute('data-open', open ? 'false' : 'true');
      toggle.setAttribute('aria-expanded', open ? 'false' : 'true');
      if (!open) {
        var first = bar.querySelector('#a11y-readbar-controls button');
        if (first) first.focus();
      }
    });
    // Keep the read-aloud tools at the bottom of the page, collapsed to one Listen control.
    main.appendChild(bar);
    bar.querySelector('#a11y-read-play').addEventListener('click', function () { startSpeech(false); });
    var rp = bar.querySelector('#a11y-read-prompt');
    if (rp) rp.addEventListener('click', function () { startSpeech(true); });
    bar.querySelector('#a11y-read-pause').addEventListener('click', pauseSpeech);
    bar.querySelector('#a11y-read-stop').addEventListener('click', function () { stopSpeech(true); });
    bar.querySelector('#a11y-read-prev').addEventListener('click', function () { skipSection(-1); });
    bar.querySelector('#a11y-read-next').addEventListener('click', function () { skipSection(1); });
    bar.querySelector('#a11y-read-rate').addEventListener('change', function (e) {
      tts.rate = parseFloat(e.target.value) || 1;
      s.ttsRate = e.target.value;
      save();
      announce('Reading speed set to ' + e.target.options[e.target.selectedIndex].text + '.');
      if (tts.speaking) { synth().cancel(); speakNext(); }
    });
  }

  /* ---------- voice assist ---------- */
  var recognition = null;
  var voiceActive = false;
  var voiceSupported = !!(window.SpeechRecognition || window.webkitSpeechRecognition);

  function voiceStatus(text) {
    var el = document.getElementById('a11y-voice-status');
    if (el) el.textContent = text;
  }
  function voiceSetSupport() {
    var el = document.getElementById('a11y-voice-support');
    if (!el) return;
    if (!voiceSupported) {
      el.textContent = 'Voice Assist is not available in this browser. Use the keyboard and screen-reader features instead.';
      var start = document.getElementById('a11y-voice-start');
      if (start) start.disabled = true;
    } else if (!window.isSecureContext) {
      el.textContent = 'Voice Assist needs a secure (HTTPS) page and microphone permission.';
    } else {
      el.textContent = 'Voice Assist is available in this browser. It will ask for microphone permission when you start it.';
    }
  }
  function speakConfirm(text) {
    if (!s.voiceConfirm || !speechAvailable()) return;
    var utter = new SpeechSynthesisUtterance(text);
    utter.rate = 1;
    synth().speak(utter);
  }
  function handleVoiceCommand(text) {
    var t = text.toLowerCase().trim();
    voiceStatus('Heard: ' + text);
    if (s.voiceConfirm) speakConfirm('Command: ' + text);
    if (/^(stop reading|stop|hush)$/.test(t)) { stopSpeech(true); return; }
    if (/help|what can i say/.test(t)) {
      announce('Voice commands: open prompt library, open learning centre, open academy, open agent studio, search for a topic, read this page, stop reading, go back, help.');
      speakConfirm('You can say open prompt library, open learning centre, open academy, open agent studio, search for a topic, read this page, stop reading, go back, or help.');
      return;
    }
    if (/go back|back/.test(t)) { history.back(); return; }
    if (/read (this )?page|read aloud|listen/.test(t)) { startSpeech(false); return; }
    if (/open (the )?prompt library|all prompts/.test(t)) { location.href = '/prompts-index'; return; }
    if (/open (the )?learning centre|ai learning/.test(t)) { location.href = '/ai-learning'; return; }
    if (/open (the )?academy|prompt engineering academy/.test(t)) { location.href = '/academy'; return; }
    if (/open (the )?agent studio/.test(t)) { location.href = '/agent-studio'; return; }
    if (/open (the )?agentic/.test(t)) { location.href = '/agentic-ai'; return; }
    if (/open (the )?home|home page/.test(t)) { location.href = '/'; return; }
    var search = t.match(/search (?:for )?(.+)/);
    if (search) { location.href = '/prompts-index?q=' + encodeURIComponent(search[1]); return; }
    if (/copy (this )?prompt/.test(t)) {
      var btn = document.getElementById('copy-btn');
      if (btn) { btn.click(); announce('Prompt copied.'); speakConfirm('Prompt copied.'); }
      else { announce('There is no copy button on this page.', true); }
      return;
    }
    announce('I did not recognise that command. Say help for the command list.', true);
  }
  function startVoice() {
    if (!voiceSupported) { voiceStatus('Voice Assist is not supported in this browser.'); return; }
    try {
      var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
      recognition = new Rec();
      recognition.lang = 'en-US';
      recognition.continuous = true;
      recognition.interimResults = false;
      recognition.onstart = function () { voiceActive = true; voiceStatus('Listening. Say help for commands, or stop voice assist.'); announce('Voice assist started. Listening.'); };
      recognition.onend = function () {
        if (voiceActive) { try { recognition.start(); } catch (e) {} }
        else { voiceStatus('Voice assist is off.'); }
      };
      recognition.onerror = function (e) {
        voiceActive = false;
        voiceStatus('Voice assist error: ' + (e.error || 'unknown') + '. You can still use the keyboard.');
        announce('Voice assist stopped because of a microphone error. Keyboard and screen-reader controls remain available.', true);
      };
      recognition.onresult = function (ev) {
        var last = ev.results[ev.results.length - 1];
        if (last && last.isFinal) handleVoiceCommand(last[0].transcript);
      };
      recognition.start();
    } catch (e) {
      voiceStatus('Voice assist could not start: ' + (e.message || 'unknown error'));
    }
  }
  function stopVoice() {
    voiceActive = false;
    if (recognition) { try { recognition.stop(); } catch (e) {} }
    voiceStatus('Voice assist is off.');
    announce('Voice assist stopped.');
  }

  /* ---------- controls wiring ---------- */
  function openPanel() {
    var d = $('#a11y-panel');
    if (!d) { d = buildDialog(); wireDialog(d); }
    if (d.showModal) { try { d.showModal(); } catch (e) { d.setAttribute('open', ''); } }
    else d.setAttribute('open', '');
    document.body.style.overflow = 'hidden';
    var first = d.querySelector('select, button');
    if (first) first.focus();
    announce('Accessibility settings opened.');
    refreshVoices();
  }
  function closePanel() {
    var d = $('#a11y-panel');
    if (!d) return;
    if (d.close) { try { d.close(); } catch (e) { d.removeAttribute('open'); } } else d.removeAttribute('open');
    document.body.style.overflow = '';
    var btn = $('.a11y-open-btn');
    if (btn) btn.focus();
    announce('Accessibility settings closed.');
  }

  /* ---------- accessibility assistant ---------- */
  var assistantDialog = null;
  function assistantAnswer(html) {
    var box = document.getElementById('a11y-assist-answer');
    if (!box) return;
    box.innerHTML = html;
    announce('Accessibility Assistant answered. Read the answer in the dialog.', false);
  }
  function describePage() {
    var main = document.getElementById('main-content') || document.querySelector('main');
    var headings = main ? main.querySelectorAll('h1, h2, h3') : [];
    var links = main ? main.querySelectorAll('a') : [];
    var buttons = main ? main.querySelectorAll('button') : [];
    var h1 = main && main.querySelector('h1');
    var prefs = [];
    prefs.push('theme ' + (s.theme === 'system' ? 'matches device' : s.theme));
    prefs.push('contrast ' + s.contrast);
    prefs.push('text ' + s.textSize + ' percent');
    prefs.push('motion ' + s.motion);
    var parts = [];
    parts.push('<strong>' + (document.title || 'Untitled page') + '</strong>');
    if (h1) parts.push('Main heading: ' + (h1.innerText || h1.textContent || '').trim() + '.');
    parts.push('This page has ' + headings.length + ' headings, ' + links.length + ' links and ' + buttons.length + ' buttons in the main area.');
    parts.push('Your current settings: ' + prefs.join(', ') + '.');
    if (document.querySelector('.a11y-readbar')) parts.push('A read-aloud bar is available at the bottom of the page.');
    if (location.pathname.indexOf('agent-studio') !== -1) parts.push('In Agent Studio, the Accessible builder tab is the keyboard-first equivalent of the visual canvas.');
    parts.push('Use tab to move forward, Shift plus Tab to move back, and Alt plus A to reopen these settings.');
    assistantAnswer('<p>' + parts.join(' ') + '</p>');
  }
  function whereAmI() {
    var el = document.activeElement;
    var label = '';
    if (el) label = el.getAttribute('aria-label') || (el.innerText || el.value || el.textContent || '').trim().slice(0, 80) || el.tagName;
    var h = el && el.closest && el.closest('h1, h2, h3, section, article');
    var heading = h ? ((h.querySelector('h1, h2, h3') || h).innerText || '').trim().split('\n')[0].slice(0, 80) : '';
    assistantAnswer('<p>You are on <strong>' + (document.title || 'this page') + '</strong> at <code>' + location.pathname + '</code>. ' +
      'Focused control: ' + (label || 'the page') + '.' + (heading ? ' Nearby heading: ' + heading + '.' : '') +
      ' Press Tab to continue, or Alt plus A for accessibility settings.</p>');
  }
  function checkThisPage() {
    var main = document.getElementById('main-content') || document.querySelector('main') || document.body;
    var issues = [];
    var imgs = main.querySelectorAll('img: not([alt])');
    if (imgs.length) issues.push(imgs.length + ' image(s) without alt text');
    var unnamed = [];
    Array.prototype.forEach.call(main.querySelectorAll('button, a'), function (el) {
      var name = (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.innerText || el.textContent || '').trim();
      if (!name && !el.querySelector('img[alt]')) unnamed.push(el.tagName.toLowerCase());
    });
    if (unnamed.length) issues.push(unnamed.length + ' link(s) or button(s) without an accessible name');
    var unlabelled = [];
    Array.prototype.forEach.call(main.querySelectorAll('input, select, textarea'), function (el) {
      if (el.type === 'hidden') return;
      if (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || (el.labels && el.labels.length)) return;
      unlabelled.push(el.tagName.toLowerCase());
    });
    if (unlabelled.length) issues.push(unlabelled.length + ' form control(s) without a label');
    var h1s = main.querySelectorAll('h1').length;
    if (h1s !== 1) issues.push(h1s + ' level-one headings (expected one)');
    if (!main.querySelector('main, [role="main"]') && main.tagName !== 'MAIN') issues.push('no main landmark');
    var skip = document.querySelector('.a11y-skip');
    if (!skip) issues.push('no skip link');
    if (!issues.length) {
      assistantAnswer('<p><strong>Basic checks passed.</strong> No obvious missing alt text, unnamed controls, unlabelled fields, heading or landmark problems were found. Automated checks are not a complete audit; the accessibility statement explains the testing status.</p>');
    } else {
      assistantAnswer('<p><strong>Basic checks found ' + issues.length + ' issue area(s):</strong></p><ul>' +
        issues.map(function (x) { return '<li>' + x + '</li>'; }).join('') +
        '</ul><p>Report a barrier from the accessibility statement if you need a human follow-up.</p>');
    }
  }
  function explainSettings() {
    assistantAnswer('<p><strong>Settings available: </strong> colour theme (dark, light, match device); contrast (default, high, enhanced); text size 100–200%; line and letter spacing; reduce motion; large cursor; enhanced focus; simplified layout; screen-reader-friendly presentation; read aloud with speed and voice; voice assist and dictation.</p>' +
      '<p>All preferences are saved on this device only. Reset is in the same panel. The site works without changing anything.</p>');
  }
  function assistantReply(q) {
    var s2 = q.toLowerCase();
    if (/contrast|colou?r|theme|dark|light/.test(s2)) return '<p>Open <strong>Accessibility settings</strong> and choose a colour theme and contrast. High contrast uses white text on black with yellow links; enhanced contrast strengthens secondary text. Changes save on this device.</p>';
    if (/text|font|zoom|size|readab/.test(s2)) return '<p>Use the <strong>Text size</strong> setting in Accessibility settings (100–200%), and line/letter spacing. Browser zoom (Ctrl or Command plus +) also works and is not overridden.</p>';
    if (/screen ?reader|nvda|jaws|voiceover|talkback|narrator|chrome ?vox/.test(s2)) return '<p>The site uses semantic headings, landmarks, labelled controls and live regions. A skip link and read-aloud bar are provided. Manual screen-reader testing is still in progress; the accessibility statement lists status and how to report a barrier.</p>';
    if (/keyboard|shortcut|tab|focus/.test(s2)) return '<p>Use Tab and Shift plus Tab; Enter or Space activates; Escape closes dialogs and menus; arrow keys move through tabs and menus. Shortcuts: Alt plus A settings, Alt plus R read the page, Alt plus Shift plus R stop reading, Alt plus D dictation into the focused field.</p>';
    if (/read|listen|speech|audio|tts/.test(s2)) return '<p>Use the <strong>Listen</strong> bar below the page heading: read page, pause or resume, stop, previous and next section, speed and voice. Prompt pages add Read prompt text and Download prompt. Audio uses device voices and never starts automatically.</p>';
    if (/voice|microphone|dictat|speak/.test(s2)) return '<p>Open Accessibility settings for <strong>Voice Assist</strong> (navigation commands) or <strong>Voice input</strong> (dictation into the field you were using). Both ask for microphone permission only when you press the start button, and dictation never submits a form. Or press Alt plus D while focused in a text field.</p>';
    if (/studio|agent|workflow|builder/.test(s2)) return '<p>In Agent Studio open the <strong>Accessible builder</strong> tab: fifteen structured sections plus voice guidance, accessible workflow steps, permission tables, security review and package review. It edits the same project as the visual tabs.</p>';
    if (/form|label|input|error/.test(s2)) return '<p>Form controls have persistent labels and errors are announced through live regions. If a field is unclear, report the page address and control name from the accessibility statement.</p>';
    if (/barrier|report|contact|issue/.test(s2)) return '<p>Use the report form on the accessibility statement at <code>/accessibility</code>, or email im@digitransact.net. Include the page address, browser and assistive technology.</p>';
    return '<p>I can describe this page, say where you are, run basic checks, or explain settings for contrast, text size, keyboard, screen readers, read aloud, voice, dictation and Agent Studio. Try one of the quick buttons, or ask about one of those topics.</p>';
  }
  function openAssistant() {
    if (!assistantDialog) {
      assistantDialog = document.createElement('dialog');
      assistantDialog.className = 'a11y-panel';
      assistantDialog.id = 'a11y-assistant';
      assistantDialog.setAttribute('aria-labelledby', 'a11y-assistant-title');
      assistantDialog.setAttribute('aria-modal', 'true');
      assistantDialog.innerHTML =
        '<div class="a11y-panel-head"><h2 id="a11y-assistant-title">Accessibility Assistant</h2>' +
        '<button type="button" class="a11y-btn" id="a11y-assistant-close">Close</button></div>' +
        '<div class="a11y-panel-body">' +
        '<p class="a11y-help">Built-in, rule-based help. No external AI service receives your text. The assistant does not change settings or submit anything without you.</p>' +
        '<div class="a11y-actions">' +
        '<button type="button" class="a11y-btn" data-assist="describe">Describe this page</button>' +
        '<button type="button" class="a11y-btn" data-assist="where">Where am I?</button>' +
        '<button type="button" class="a11y-btn" data-assist="check">Check this page</button>' +
        '<button type="button" class="a11y-btn" data-assist="settings">Explain settings</button></div>' +
        '<label class="a11y-field" for="a11y-assist-q"><span>Ask a question</span><input id="a11y-assist-q" type="text" placeholder="e.g. How do I make text larger?"></label>' +
        '<div class="a11y-actions"><button type="button" class="a11y-btn primary" id="a11y-assist-ask">Ask</button></div>' +
        '<div class="a11y-field"><span>Answer</span><div class="a11y-assistant-answer" id="a11y-assist-answer" role="status" aria-live="polite" tabindex="0">Choose a quick action or ask a question.</div></div>' +
        '<p class="a11y-help">More detail and reporting: <a href="/accessibility">accessibility statement</a>.</p>' +
        '</div>' +
        '<div class="a11y-panel-foot"><span class="a11y-help">Answers are guidance, not a conformance claim.</span></div>';
      document.body.appendChild(assistantDialog);
      assistantDialog.addEventListener('cancel', function (ev) { ev.preventDefault(); closeAssistant(); });
      assistantDialog.querySelector('#a11y-assistant-close').addEventListener('click', closeAssistant);
      assistantDialog.querySelectorAll('[data-assist]').forEach(function (b) {
        b.addEventListener('click', function () {
          var kind = b.getAttribute('data-assist');
          if (kind === 'describe') describePage();
          else if (kind === 'where') whereAmI();
          else if (kind === 'check') checkThisPage();
          else if (kind === 'settings') explainSettings();
        });
      });
      assistantDialog.querySelector('#a11y-assist-ask').addEventListener('click', function () {
        var q = assistantDialog.querySelector('#a11y-assist-q').value.trim();
        if (!q) { assistantAnswer('<p>Type a question first, or choose a quick action.</p>'); return; }
        assistantAnswer(assistantReply(q));
      });
      assistantDialog.querySelector('#a11y-assist-q').addEventListener('keydown', function (ev) {
        if (ev.key === 'Enter') { ev.preventDefault(); assistantDialog.querySelector('#a11y-assist-ask').click(); }
      });
    }
    if (assistantDialog.showModal) { try { assistantDialog.showModal(); } catch (e) { assistantDialog.setAttribute('open', ''); } }
    else assistantDialog.setAttribute('open', '');
    setTimeout(function () { var f = assistantDialog.querySelector('[data-assist]'); if (f) f.focus(); }, 40);
    announce('Accessibility Assistant opened.');
  }
  function closeAssistant() {
    if (assistantDialog && assistantDialog.close) { try { assistantDialog.close(); } catch (e) {} }
    else if (assistantDialog) assistantDialog.removeAttribute('open');
    openPanel();
  }

  /* ---------- generic voice dictation ---------- */
  var lastEditable = null;
  var dictationRec = null;
  function dictationSupport() {
    var el = document.getElementById('a11y-dictate-support');
    if (!el) return;
    var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!Rec) el.textContent = 'Dictation is not supported in this browser. You can type into the field instead.';
    else if (!window.isSecureContext) el.textContent = 'Dictation needs an HTTPS page and microphone permission.';
    else el.textContent = 'Dictation is available. It asks for microphone permission when you press the button.';
  }
  function setDictateStatus(text) {
    var el = document.getElementById('a11y-dictate-status');
    if (el) el.textContent = text;
    announce(text);
  }
  function startDictation(target) {
    if (!target || !target.matches || !target.matches('input, textarea')) { setDictateStatus('Focus a text field first, then start dictation. You can use Alt plus D.'); return; }
    if (target.closest('.a11y-panel') || target.closest('#a11y-assistant')) { setDictateStatus('Close the dialog first, focus a page text field, then start dictation.'); return; }
    var Rec = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!Rec) { setDictateStatus('Dictation is not supported in this browser.'); return; }
    if (dictationRec) { try { dictationRec.stop(); } catch (e) {} }
    try {
      dictationRec = new Rec();
      dictationRec.lang = 'en-US';
      dictationRec.interimResults = false;
      dictationRec.continuous = false;
      dictationRec.onstart = function () { setDictateStatus('Listening. Speak, then review the text before saving.'); };
      dictationRec.onresult = function (ev) {
        var text = ev.results[0][0].transcript;
        var start = target.selectionStart == null ? target.value.length: target.selectionStart;
        var end = target.selectionEnd == null ? target.value.length: target.selectionEnd;
        var prefix = target.value.slice(0, start);
        var suffix = target.value.slice(end);
        var glue = prefix && !/\s$/.test(prefix) ? ' ' : '';
        target.value = prefix + glue + text + suffix;
        try { target.dispatchEvent(new Event('input', { bubbles: true })); target.dispatchEvent(new Event('change', { bubbles: true })); } catch (e) {}
        target.focus();
        setDictateStatus('Transcription added to the field. Review it before submitting.');
      };
      dictationRec.onerror = function (e) { setDictateStatus('Dictation error: ' + (e.error || 'unknown') + '. You can type instead.'); };
      dictationRec.onend = function () { dictationRec = null; };
      dictationRec.start();
    } catch (e) { setDictateStatus('Dictation could not start: ' + (e.message || 'unknown error')); }
  }

  function wireDialog(d) {
    $('#a11y-close', d).addEventListener('click', closePanel);
    d.addEventListener('cancel', function (ev) { ev.preventDefault(); closePanel(); });
    $('#a11y-theme', d).addEventListener('change', function (e) { s.theme = e.target.value; save(); apply(); announce('Colour theme: ' + e.target.options[e.target.selectedIndex].text); });
    $('#a11y-contrast', d).addEventListener('change', function (e) { s.contrast = e.target.value; save(); apply(); announce('Contrast: ' + e.target.options[e.target.selectedIndex].text); });
    $('#a11y-text', d).addEventListener('change', function (e) { s.textSize = e.target.value; save(); apply(); announce('Text size ' + e.target.value + ' percent'); });
    $('#a11y-line', d).addEventListener('change', function (e) { s.lineSpacing = e.target.value; save(); apply(); announce('Line spacing updated.'); });
    $('#a11y-letter', d).addEventListener('change', function (e) { s.letterSpacing = e.target.value; save(); apply(); announce('Letter spacing updated.'); });
    $('#a11y-motion', d).addEventListener('change', function (e) { s.motion = e.target.value; save(); apply(); announce('Motion preference updated.'); });
    $('#a11y-simple', d).addEventListener('change', function (e) { s.simplified = e.target.checked; save(); apply(); announce(e.target.checked ? 'Simplified layout on.' : 'Simplified layout off.'); });
    $('#a11y-cursor', d).addEventListener('change', function (e) { s.largeCursor = e.target.checked; save(); apply(); announce(e.target.checked ? 'Large cursor on.' : 'Large cursor off.'); });
    $('#a11y-focus-strong', d).addEventListener('change', function (e) { s.strongFocus = e.target.checked; save(); apply(); announce(e.target.checked ? 'Enhanced focus on.' : 'Enhanced focus off.'); });
    $('#a11y-sr', d).addEventListener('change', function (e) { s.screenReaderMode = e.target.checked; save(); apply(); announce(e.target.checked ? 'Screen-reader-friendly presentation on.' : 'Screen-reader-friendly presentation off.'); });
    $('#a11y-rate', d).addEventListener('change', function (e) { s.ttsRate = e.target.value; tts.rate = parseFloat(e.target.value) || 1; save(); announce('Reading speed updated.'); });
    var voiceSel = $('#a11y-voice', d);
    voiceSel.addEventListener('change', function (e) { s.voice = e.target.value; tts.voiceURI = e.target.value; save(); announce('Reading voice updated.'); });
    $('#a11y-tts-play', d).addEventListener('click', function () { startSpeech(false); });
    $('#a11y-tts-pause', d).addEventListener('click', pauseSpeech);
    $('#a11y-tts-stop', d).addEventListener('click', function () { stopSpeech(true); });
    $('#a11y-reset', d).addEventListener('click', function () {
      s = Object.assign({}, defaults);
      save();
      apply();
      closePanel();
      location.reload();
    });
    $('#a11y-voice-confirm', d).addEventListener('change', function (e) { s.voiceConfirm = e.target.checked; save(); });
    $('#a11y-voice-start', d).addEventListener('click', startVoice);
    $('#a11y-voice-stop', d).addEventListener('click', stopVoice);
    $('#a11y-voice-stop', d).addEventListener('click', stopVoice);
    var assistantBtn = document.getElementById('a11y-assistant-open');
    if (assistantBtn) assistantBtn.addEventListener('click', function () { closePanel(); setTimeout(openAssistant, 120); });
    var dictateBtn = document.getElementById('a11y-dictate');
    if (dictateBtn) dictateBtn.addEventListener('click', function () {
      var target = lastEditable;
      closePanel();
      setTimeout(function () {
        if (target && target.isConnected) { target.focus(); startDictation(target); }
        else setDictateStatus('Focus a page text field first, then press Alt plus D to dictate.');
      }, 150);
    });
  }

  /* ---------- header control ---------- */
  function addHeaderButton() {
    if ($('.a11y-open-btn')) return;
    var header = document.querySelector('.hv-header-in');
    if (!header) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'a11y-open-btn';
    btn.setAttribute('aria-haspopup', 'dialog');
    btn.setAttribute('aria-controls', 'a11y-panel');
    var isFr = /^fr\b/i.test(document.documentElement.lang || '');
    btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="8" r="3.2" fill="none" stroke="currentColor" stroke-width="1.9"/><path d="M4.5 20c1.4-4 4.1-6 7.5-6s6.1 2 7.5 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"/></svg>' +
      '<span class="a11y-open-text">' + (isFr ? 'Accessibilit\u00e9' : 'Accessibility') + '</span><span class="a11y-visually-hidden">' + (isFr ? ' param\u00e8tres' : ' settings') + '</span>';
    btn.setAttribute('aria-label', isFr ? "Param\u00e8tres d'accessibilit\u00e9" : 'Accessibility settings');
    btn.title = isFr ? "Param\u00e8tres d'accessibilit\u00e9" : 'Accessibility settings';
    btn.addEventListener('click', openPanel);
    header.classList.add('has-a11y-btn');
    var cta = header.querySelector('.hv-cta');
    if (cta) header.insertBefore(btn, cta); else header.appendChild(btn);
  }

  /* ---------- visible member entry points ---------- */
  function addAccountStrip() {
    if (document.querySelector('.account-strip')) return;
    var header = document.querySelector('.hv-header');
    if (!header) return;
    var isFr = /^fr\b/i.test(document.documentElement.lang || '');
    var strip = document.createElement('div');
    strip.className = 'account-strip';
    strip.innerHTML = '<div class="wrap account-strip-in"><span class="account-strip-label">' +
      (isFr ? 'Apprendre avec un compte membre ?' : 'Learning with a member record?') + '</span>' +
      '<a href="' + (isFr ? '/fr/rejoindre/' : '/join/') + '">' + (isFr ? 'Créer un compte' : 'Sign up') + '</a>' +
      '<a href="' + (isFr ? '/fr/connexion/' : '/signin/') + '">' + (isFr ? 'Se connecter' : 'Sign in') + '</a></div>';
    header.insertAdjacentElement('afterend', strip);
  }

  /* ---------- keyboard support ---------- */
  function tablistKeys() {
    $$('[role="tablist"]').forEach(function (list) {
      list.addEventListener('keydown', function (ev) {
        var tabs = $$('[role="tab"]', list);
        var idx = tabs.indexOf(document.activeElement);
        if (idx === -1) return;
        var next = null;
        if (ev.key === 'ArrowRight' || ev.key === 'ArrowDown') next = tabs[(idx + 1) % tabs.length];
        else if (ev.key === 'ArrowLeft' || ev.key === 'ArrowUp') next = tabs[(idx - 1 + tabs.length) % tabs.length];
        else if (ev.key === 'Home') next = tabs[0];
        else if (ev.key === 'End') next = tabs[tabs.length - 1];
        if (next) {
          ev.preventDefault();
          next.focus();
          next.click();
          setTimeout(function () { next.focus(); }, 30);
        }
      });
    });
  }

  function labelForms() {
    $$('input, select, textarea').forEach(function (el) {
      if (el.type === 'hidden') return;
      var knownIds = { hvCat: 'Category', hvUseCase: 'Use case', hvDiff: 'Difficulty', 'cat-q': 'Filter these prompts', 'cat-diff': 'Difficulty filter', 'cat-sub': 'Subcategory filter', 'a11y-voice': 'Reading voice', 'a11y-read-rate': 'Reading speed' };
      if (knownIds[el.id] && !el.getAttribute('aria-label')) {
        el.setAttribute('aria-label', knownIds[el.id]);
        return;
      }
      var hasLabel = el.getAttribute('aria-label') || el.getAttribute('aria-labelledby') || el.getAttribute('title');
      if (!hasLabel) {
        var id = el.id;
        if (id) { var lab = document.querySelector('label[for="' + id + '"]'); if (lab && lab.textContent.trim()) hasLabel = true; }
        if (!hasLabel) {
          var closest = el.closest('label');
          if (closest && closest.textContent.trim()) hasLabel = true;
        }
        if (!hasLabel) {
          var known = { hvCat: 'Category', hvUseCase: 'Use case', hvDiff: 'Difficulty', 'ail-theme': 'Colour theme', 'a11y-voice': 'Reading voice', 'a11y-read-rate': 'Reading speed' };
          var name = known[el.id] || el.getAttribute('placeholder') || el.getAttribute('name') || el.id || 'field';
          el.setAttribute('aria-label', name.replace(/[-_]+/g, ' ').replace(/\b\w/g, function (m) { return m.toUpperCase(); }));
        }
      }
    });
  }

  function promptActions() {
    var pre = document.getElementById('prompt-text');
    if (!pre || document.getElementById('a11y-download-prompt')) return;
    var actions = document.querySelector('.prompt-actions') || document.querySelector('.a11y-readbar');
    if (!actions) return;
    var h1 = document.querySelector('h1');
    var name = h1 ? (h1.innerText || h1.textContent || '').trim() : 'prompt';
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'a11y-download-prompt';
    btn.className = 'ghost';
    btn.textContent = 'Download prompt (.txt)';
    btn.setAttribute('aria-label', 'Download prompt text as a text file: ' + name);
    btn.addEventListener('click', function () {
      var text = (pre.innerText || pre.textContent || '').trim();
      var blob = new Blob([text + '\n'], { type: 'text/plain;charset=utf-8' });
      var url = URL.createObjectURL(blob);
      var a = document.createElement('a');
      a.href = url;
      a.download = name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) + '-digiprompt.txt';
      document.body.appendChild(a);
      a.click();
      setTimeout(function () { URL.revokeObjectURL(url); a.remove(); }, 400);
      announce('Prompt download started.');
    });
    actions.appendChild(btn);
  }

  function uniqueControlNames() {
    var generic = { copy: 1, 'copy prompt': 1, details: 1, open: 1, 'open prompt': 1, 'start learning': 1, 'course outline': 1, 'read more': 1, 'start course': 1 };
    $$('button, a').forEach(function (el) {
      if (el.getAttribute('aria-label') || el.getAttribute('aria-labelledby')) return;
      var name = (el.innerText || el.textContent || '').trim().toLowerCase();
      if (!generic[name]) return;
      var context = el.closest('article, li, .ail-course, .ail-card, .cat-item, .prompt-detail, .ail-mod');
      var heading = context ? context.querySelector('h1, h2, h3, h4, strong, .hv-card-title, .ail-mod-t strong') : null;
      var label = heading ? (heading.innerText || heading.textContent || '').trim() : '';
      if (!label && context) label = (context.innerText || '').split('\n')[0].slice(0, 70);
      if (label) el.setAttribute('aria-label', el.innerText.trim() + ': ' + label);
      if (el.id === 'copy-btn') el.setAttribute('aria-label', 'Copy prompt text');
    });
  }

  function toastObserver() {
    if (!window.MutationObserver) return;
    var obs = new MutationObserver(function (muts) {
      muts.forEach(function (m) {
        Array.prototype.forEach.call(m.addedNodes, function (node) {
          if (node.nodeType !== 1) return;
          if (node.matches && node.matches('.ail-toast, .agt-toast, .st-toast, .toast')) {
            if (!node.getAttribute('role')) node.setAttribute('role', 'status');
            if (!node.getAttribute('aria-live')) node.setAttribute('aria-live', 'polite');
          }
        });
      });
    });
    obs.observe(document.body, { childList: true, subtree: true });
  }

  function shortcuts() {
    document.addEventListener('keydown', function (ev) {
      if (!ev.altKey || ev.ctrlKey || ev.metaKey) return;
      var key = (ev.key || '').toLowerCase();
      if (key === 'a') { ev.preventDefault(); openPanel(); }
      else if (key === 'r') { ev.preventDefault(); if (ev.shiftKey) stopSpeech(true); else startSpeech(false); }
      else if (key === 'd') { ev.preventDefault(); startDictation(document.activeElement); }
    });
  }

  /* ---------- OS preference awareness ---------- */
  function watchSystem() {
    var mQs = ['(prefers-color-scheme: light)', '(prefers-contrast: more)', '(prefers-reduced-motion: reduce)'];
    mQs.forEach(function (q) {
      try {
        var mq = window.matchMedia(q);
        var handler = function () {
          if (q.indexOf('color-scheme') !== -1 && s.theme === 'system') apply();
          if (q.indexOf('reduced-motion') !== -1 && s.motion === 'auto') apply();
          if (q.indexOf('prefers-contrast') !== -1 && s.contrast === 'default') apply();
        };
        if (mq.addEventListener) mq.addEventListener('change', handler); else if (mq.addListener) mq.addListener(handler);
      } catch (e) {}
    });
  }

  function init() {
    liveRegions();
    document.addEventListener('focusin', function (ev) {
      var el = ev.target;
      if (el && el.matches && el.matches('input, textarea') && !el.closest('.a11y-panel') && !el.closest('#a11y-assistant')) lastEditable = el;
    });
    apply();
    addHeaderButton();
    addAccountStrip();
    buildReadbar();
    promptActions();
    labelForms();
    uniqueControlNames();
    toastObserver();
    tablistKeys();
    shortcuts();
    watchSystem();
    if (window.speechSynthesis) {
      refreshVoices();
      if (speechSynthesis.addEventListener) speechSynthesis.addEventListener('voiceschanged', refreshVoices);
      else speechSynthesis.onvoiceschanged = refreshVoices;
    }
    var d = buildDialog();
    wireDialog(d);
    voiceSetSupport();
    dictationSupport();
    var support = document.getElementById('a11y-voice-support');
    if (support) voiceSetSupport();
    announce('Accessibility features ready. Press Alt plus A for accessibility settings.', false);
    window.DigiA11y = {
      announce: announce,
      open: openPanel,
      close: closePanel,
      readPage: function () { startSpeech(false); },
      readPrompt: function () { startSpeech(true); },
      readText: function (value, language) {
        if (!speechAvailable()) { announce('Read aloud is not supported in this browser.', true); return false; }
        var both = String(value || '').trim();
        if (!both) return false;
        var syn = synth(); if (syn) syn.cancel();
        var utter = new SpeechSynthesisUtterance(both);
        utter.rate = tts.rate;
        var voices = tts.voices.length ? tts.voices : (syn && syn.getVoices ? syn.getVoices() : []);
        var want = String(language || 'en').toLowerCase();
        var chosen = tts.voiceURI ? voices.filter(function (v) { return v.voiceURI === tts.voiceURI; })[0] : null;
        if (!chosen && want) chosen = voices.filter(function (v) { return String(v.lang || '').toLowerCase().indexOf(want.split('-')[0]) === 0; })[0];
        if (!chosen && want) { announce('Read aloud is not available in this language on this device.', true); return false; }
        if (chosen) utter.voice = chosen;
        if (syn) syn.speak(utter);
        return true;
      },
      hasVoice: function (language) {
        if (!speechAvailable()) return false;
        var want = String(language || 'en').toLowerCase().split('-')[0];
        var voices = (window.speechSynthesis && speechSynthesis.getVoices) ? speechSynthesis.getVoices() : [];
        return voices.some(function (v) { return String(v.lang || '').toLowerCase().split('-')[0] === want; });
      },
      stopReading: function () { stopSpeech(true); },
      get settings() { return Object.assign({}, s); }
    };
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();

/* Load the grounded lesson tutor only on pages that support it. */
(function () {
  try {
    var path = location.pathname.replace(/\/+$/, '');
    var supported = /^\/ai-foundations\/lesson\//.test(path) || /^\/p\//.test(path) || path === '/ai-learning' || path === '/ai-learning.html';
    if (!supported || document.querySelector('script[src*="tutor.js"]')) return;
    var script = document.createElement('script');
    script.src = '/assets/js/tutor.js';
    script.defer = true;
    document.head.appendChild(script);
  } catch (e) {}
})();

/* Load the shared progress engine on every page. */
(function () {
  try {
    if (window.DigiTransact && window.DigiTransact.progress) return;
    if (document.querySelector('script[src*="progress-engine.js"]')) return;
    var script = document.createElement('script');
    script.src = '/assets/js/progress-engine.js';
    script.defer = true;
    document.head.appendChild(script);
  } catch (e) {}
})();

/* Every learning feature reports to the shared progress engine through this helper. */
try {
  window.DigiProgressRecord = function (event, details) {
    try {
      if (window.DigiTransact && window.DigiTransact.progress && window.DigiTransact.progress.record) {
        return window.DigiTransact.progress.record(event, details || {});
      }
    } catch (e) {}
    return null;
  };
} catch (e) {}

/* Prompt copy events from any page. */
try {
  document.addEventListener('click', function (event) {
    var trigger = event.target.closest('#copy-btn, [data-copy-prompt], [data-pt="copy"]');
    if (!trigger || !window.DigiProgressRecord) return;
    var day = new Date();
    var key = day.getFullYear() + '-' + String(day.getMonth() + 1).padStart(2, '0') + '-' + String(day.getDate()).padStart(2, '0');
    setTimeout(function () { window.DigiProgressRecord('promptCopied', { id: 'prompt-copy:' + location.pathname + ':' + key, source: 'prompt' }); }, 0);
  });
} catch (e) {}

/* Load the daily review queue on pages that can use it. */
(function () {
  try {
    if (document.querySelector('script[src*="review.js"]')) return;
    var path = location.pathname.replace(/\/+$/, '');
    if (!(path === '' || path === '/index.html' || /^\/ai-foundations\/lesson\//.test(path) || path === '/ai-foundations/glossary' || path === '/ai-foundations/assessment' || path === '/ai-learning' || path === '/academy' || path === '/placement' || path === '/my-prompts' || path === '/review')) return;
    var script = document.createElement('script'); script.src = '/assets/js/review.js'; script.defer = true; document.head.appendChild(script);
  } catch (e) {}
})();

/* Add a missed quiz or placement question to the daily review queue. */
try {
  window.DigiReviewAddQuestion = function (q, source) {
    try {
      if (q && window.DigiTransact && window.DigiTransact.review) return window.DigiTransact.review.addQuestion(q, source || 'quiz');
    } catch (e) {}
    return null;
  };
} catch (e) {}

/* Interface language switcher and English fallback. */
(function () {
  try {
    if (document.querySelector('script[src*="i18n.js"]')) return;
    var script = document.createElement('script'); script.src = '/assets/js/i18n.js'; script.defer = true; document.head.appendChild(script);
  } catch (e) {}
})();

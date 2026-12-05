/* AI & ML Foundations Level 1: progress, labs, glossary, assessment. */
(function () {
  'use strict';
  var KEY = 'digiprompt.aiFoundations.v1';
  function load() { try { return JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) { return {}; } }
  function save(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); window.dispatchEvent(new CustomEvent('digiprompt:progress-changed')); } catch (e) {} }
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function announce(text) { if (window.DigiA11y && window.DigiA11y.announce) window.DigiA11y.announce(text); }
  function readAloud(text) {
    if (!('speechSynthesis' in window)) { announce('Read aloud is not supported by this browser.'); return; }
    speechSynthesis.cancel();
    var u = new SpeechSynthesisUtterance(text);
    u.lang = 'en';
    speechSynthesis.speak(u);
  }

  // Hub progress
  var lessonLinks = document.querySelectorAll('[data-af-lesson]');
  if (lessonLinks.length) {
    var state = load();
    var done = state.lessons || {};
    lessonLinks.forEach(function (a) {
      var id = a.getAttribute('data-af-lesson');
      if (done[id]) { a.classList.add('done'); var mark = a.querySelector('.af-mark'); if (mark) mark.textContent = '✓ done'; }
    });
    var status = document.getElementById('af-progress-text');
    if (status) {
      var total = lessonLinks.length;
      var count = Object.keys(done).length;
      var bar = document.getElementById('af-progress');
      if (bar) { bar.max = total; bar.value = count; }
      status.textContent = count + ' of ' + total + ' lessons complete.';
    }
  }

  // Lesson complete + checks
  var lessonDone = document.getElementById('af-lesson-done');
  if (lessonDone) {
    var slug = lessonDone.getAttribute('data-slug');
    var s = load(); s.lessons = s.lessons || {};
    if (s.lessons[slug]) lessonDone.textContent = 'Completed ✓';
    lessonDone.addEventListener('click', function () {
      s.lessons[slug] = true; save(s); lessonDone.textContent = 'Completed ✓'; announce('Lesson marked complete.'); if (window.DigiProgressRecord) window.DigiProgressRecord('lessonCompleted', { id: 'af:' + slug, source: 'ai-foundations' });
    });
  }
  document.querySelectorAll('[data-af-check]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var box = btn.closest('.af-check');
      var picked = box.querySelector('input: checked');
      var out = box.querySelector('.af-feedback');
      if (!picked) { out.textContent = 'Choose an answer first.'; return; }
      var correct = picked.value === btn.getAttribute('data-answer');
      out.textContent = (correct ? 'Correct. ' : 'Not quite. ') + btn.getAttribute('data-explain');
      out.className = 'af-feedback ' + (correct ? 'af-ok' : 'af-warn');
    });
  });

  function setStatus(id, text) { var el = document.getElementById(id); if (el) el.textContent = text; }

  // Is this AI?
  var aiExamples = [
    { name: 'A calculator', answer: 'not', why: 'It follows fixed arithmetic rules. It does not learn from examples.' },
    { name: 'A traffic light with fixed timing', answer: 'not', why: 'Its schedule is programmed. Some adaptive traffic systems do use learning, but this example does not.' },
    { name: 'A spam email filter', answer: 'ai', why: 'Many spam filters learn patterns from labelled email examples, although some also use hand-written rules.' },
    { name: 'A chatbot that answers questions', answer: 'ai', why: 'Modern chatbots usually use a language model. A menu bot with fixed replies is traditional software, so ask how it works.' },
    { name: 'A fingerprint recognition system', answer: 'ai', why: 'It compares patterns from images using learned models. The matching threshold and human fallback still matter.' },
    { name: 'A recommendation engine', answer: 'ai', why: 'It ranks items using patterns learned from behaviour and item data.' },
    { name: 'A self-driving vehicle', answer: 'mixed', why: 'It combines learned perception and prediction with many conventional rules and safety systems. It is not one single model.' }
  ];
  var aiLab = document.getElementById('af-is-ai');
  if (aiLab) {
    var select = document.getElementById('af-ai-select');
    var explain = document.getElementById('af-ai-explain');
    select.innerHTML = aiExamples.map(function (x) { return '<option>' + esc(x.name) + '</option>'; }).join('');
    function showAI() {
      var item = aiExamples[select.selectedIndex];
      explain.innerHTML = '<strong>' + esc(item.name) + '</strong> — <span class="af-warn">' + (item.answer === 'ai' ? 'usually AI' : item.answer === 'not' ? 'not necessarily AI' : 'mixed / ask how it works') + '</span>. ' + esc(item.why) + ' AI is a property of how a system works, not a label you can always judge from the outside.';
    }
    select.addEventListener('change', showAI); showAI();
  }

  // Industry explorer
  var industries = {
    'Smartphones': 'Face unlock, photo enhancement, keyboard prediction and voice assistants use learned models. Some features are simple rules, so do not label every feature AI.',
    'Banking': 'Fraud scoring, credit risk and customer-support routing can use machine learning. A rule that blocks a card after three wrong PINs is not learning.',
    'Agriculture': 'Crop disease identification from images, yield forecasting and rainfall-aware advice can use ML. Field data quality and local validation matter.',
    'Healthcare': 'Medical imaging support, appointment scheduling and record summarisation are examples. Clinical decisions require professional review and validated systems.',
    'Education': 'Practice-question recommendation and feedback can use ML. Grading and high-stakes decisions need human oversight and clear appeal routes.',
    'Transportation': 'Traffic prediction, route planning and driver-assistance perception can use ML. Safety systems combine models with conventional engineering.',
    'Retail': 'Demand forecasting, product recommendations and stock alerts are common. A fixed reorder level is a rule, not necessarily machine learning.',
    'Telecommunications': 'Network anomaly detection, churn prediction and customer support can use ML.',
    'Manufacturing': 'Defect detection from images and predictive maintenance are examples. Sensors and labelled examples are usually needed.',
    'Social media': 'Ranking, recommendations and content classification use learned models. Ranking is not the same as truth.',
    'Cybersecurity': 'Anomaly detection and phishing classification can use ML, but attackers adapt; rules and human investigation remain necessary.',
    'Public services': 'Document routing, translation and anomaly review can assist staff. Rights-affecting decisions need human review and accountability.'
  };
  var industryLab = document.getElementById('af-industry');
  if (industryLab) {
    var indSelect = document.getElementById('af-industry-select');
    var indOut = document.getElementById('af-industry-out');
    indSelect.innerHTML = Object.keys(industries).map(function (k) { return '<option>' + esc(k) + '</option>'; }).join('');
    function showIndustry() { indOut.textContent = industries[indSelect.value]; }
    indSelect.addEventListener('change', showIndustry); showIndustry();
  }

  // Concept explorer
  var concepts = {
    'Artificial intelligence': 'The broad field of building systems that perform tasks associated with human intelligence. It includes rules, search, planning and learning.',
    'Machine learning': 'A family of methods where a system learns patterns from data rather than following only hand-written rules.',
    'Deep learning': 'Machine learning with neural networks that have many layers. It is a subset of ML, not a synonym for all AI.',
    'Neural network': 'A mathematical system of connected units with adjustable weights. Real networks are simplified computations, not copies of a brain.',
    'Generative AI': 'Models that produce new text, images, audio or other content by learning patterns from examples. Output can be plausible and wrong.',
    'Large language model': 'A generative model trained on large amounts of text to predict and generate language. It does not automatically know what is true.',
    'Agentic AI': 'A system that pursues a goal across multiple steps using tools, memory and approvals. It is not simply a chatbot with a longer reply.',
    'Data science': 'An overlapping field focused on extracting insight from data using statistics, computing and domain knowledge. It may or may not use ML.'
  };
  var conceptLab = document.getElementById('af-concepts-lab');
  if (conceptLab) {
    var cSelect = document.getElementById('af-concept-select');
    var cOut = document.getElementById('af-concept-out');
    cSelect.innerHTML = Object.keys(concepts).map(function (k) { return '<option>' + esc(k) + '</option>'; }).join('');
    function showConcept() { cOut.textContent = concepts[cSelect.value]; }
    cSelect.addEventListener('change', showConcept); showConcept();
  }

  // Glossary search and Read Aloud
  var glossarySearch = document.getElementById('af-glossary-search');
  if (glossarySearch) {
    var cards = Array.prototype.slice.call(document.querySelectorAll('[data-glossary-term]'));
    var count = document.getElementById('af-glossary-count');
    function filter() {
      var q = glossarySearch.value.toLowerCase().trim();
      var shown = 0;
      cards.forEach(function (c) {
        var hit = !q || c.getAttribute('data-glossary-term').toLowerCase().indexOf(q) !== -1 || c.textContent.toLowerCase().indexOf(q) !== -1;
        c.hidden = !hit; if (hit) shown++;
      });
      if (count) count.textContent = shown + ' terms shown.';
    }
    glossarySearch.addEventListener('input', filter);
    document.querySelectorAll('[data-read]').forEach(function (b) {
      b.addEventListener('click', function () { readAloud(b.getAttribute('data-read')); });
    });
  }

  // Assessment
  var assessment = document.getElementById('af-assessment');
  if (assessment) {
    var questions = window.AF_ASSESSMENT || [];
    var answers = {};
    var qHost = document.getElementById('af-questions');
    function paintQuestions() {
      qHost.innerHTML = questions.map(function (q, i) {
        return '<fieldset class="af-check"><legend>' + (i + 1) + '. ' + esc(q.question) + '</legend>' +
          q.options.map(function (o, oi) { return '<label><input type="radio" name="q' + i + '" value="' + oi + '"> ' + esc(o) + '</label>'; }).join('') +
          '<p class="af-feedback" data-feedback="' + i + '"></p></fieldset>';
      }).join('');
    }
    paintQuestions();
    document.getElementById('af-submit').onclick = function () {
      var correct = 0;
      questions.forEach(function (q, i) {
        var picked = document.querySelector('input[name="q' + i + '"]:checked');
        var fb = document.querySelector('[data-feedback="' + i + '"]');
        var ok = picked && +picked.value === q.answer;
        if (ok) correct++;
        if (!ok && window.DigiReviewAddQuestion) window.DigiReviewAddQuestion({ id: 'af-assessment:' + q.id, question: q.question, options: q.options, answer: q.answer, explanation: q.explanation }, 'ai-foundations-assessment');
        fb.textContent = ok ? 'Correct. ' + q.explanation: 'Not quite. The correct answer is “' + q.options[q.answer] + '”. ' + q.explanation;
        fb.className = 'af-feedback ' + (ok ? 'af-ok' : 'af-warn');
      });
      var pct = Math.round((correct / questions.length) * 100);
      var s = load(); s.assessment = { score: pct, date: new Date().toISOString().slice(0, 10) }; save(s); if (pct >= 80 && window.DigiProgressRecord) window.DigiProgressRecord('quizPassed', { id: 'af-assessment', source: 'ai-foundations', pass: true });
      document.getElementById('af-score').textContent = 'Score: ' + pct + '% (' + correct + ' of ' + questions.length + '). Pass mark: 80%.';
      announce('Assessment score ' + pct + ' percent.');
      var cert = document.getElementById('af-certificate');
      if (cert) {
        var required = parseInt(cert.getAttribute('data-required') || '12', 10);
        var phase = cert.getAttribute('data-phase') || '1';
        var doneCount = Object.keys(s.lessons || {}).filter(function (id) {
          return phase === 'all' ? true: (phase === '3' ? /^m1[3-9]-/.test(id) : (phase === '2' ? /^m[4-8]-/.test(id) : !/^m[4-9]-/.test(id)));
        }).length;
        if (pct >= 80 && doneCount >= required) { cert.hidden = false; }
        else { cert.hidden = true; }
      }
    };
    var certBtn = document.getElementById('af-cert-download');
    if (certBtn) certBtn.addEventListener('click', function () {
      var s = load();
      var name = (document.getElementById('af-name').value || 'DigiTransact AI learner').trim();
      var certEl = document.getElementById('af-certificate');
      if (window.ResponsibleAI && !window.ResponsibleAI.hasPass()) {
        var st = document.getElementById('af-certificate-status'); if (st) st.textContent = 'Responsible AI Use must be passed before this certificate can be issued. Start at /responsible-ai/use/.';
        return;
      }
      var certTitle = certEl ? (certEl.getAttribute('data-title') || 'AI Literacy') : 'AI Literacy';
      var html = '<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>' + esc(certTitle) + ' certificate</title><style>body{font-family: Manrope,sans-serif;max-width: 820px;margin: 40px auto;padding: 24px;color: #3b82f6;line-height: 1.7}h1{font-size: 24px}small{color: #a8b3c7}</style></head><body><h1>DigiTransact AI ' + esc(certTitle) + ' Certificate</h1><p>This certifies that</p><p style="font-size: 24px"><strong>' + esc(name) + '</strong></p><p>completed the ' + (certEl && certEl.getAttribute('data-phase') === 'all' ? 'AI Foundations course lessons' : (certEl && certEl.getAttribute('data-phase') === '3' ? 'Level 3 modern AI lessons' : (certEl && certEl.getAttribute('data-phase') === '2' ? 'Level 2 machine learning fundamentals lessons' : 'Level 1 AI literacy lessons'))) + ' and passed the assessment with ' + (s.assessment ? s.assessment.score : 0) + '%.</p><p><small>Self-service course completion certificate. It is not an accredited qualification, and verification does not establish identity or competence.</small></p></body></html>';
      var a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([html], { type: 'text/html' })); a.download = 'digiprompt-ai-literacy-certificate.html'; a.click();
    });
  }
})();

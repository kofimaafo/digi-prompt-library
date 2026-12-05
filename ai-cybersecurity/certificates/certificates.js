/* Certificates: eligibility from local lesson progress and assessment scores. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const PROGRESS = 'dt-cyber-progress-v1', ASSESS = 'dt-cyber-assess-v1';
  const read = (k) => { try { return JSON.parse(localStorage.getItem(k)) || {}; } catch { return {}; } };
  const progress = read(PROGRESS), assess = read(ASSESS);
  let current = null;

  const cards = [...document.querySelectorAll('.cert-card')];
  function paint() {
    for (const card of cards) {
      const level = card.dataset.level;
      const need = Number(card.dataset.lessons);
      const done = Object.keys(progress).filter(k => k.startsWith(level + '-') && progress[k]).length;
      const rec = assess[card.dataset.assessment];
      const score = rec && typeof rec.score === 'number' ? rec.score : null;
      card.querySelector('[data-lessons-count]').textContent = `${Math.min(done, need)} / ${need}`;
      card.querySelector('[data-score]').textContent = score === null ? 'not taken' : `${score} of 100`;
      const eligible = done >= need && score !== null && score >= 70;
      const status = card.querySelector('[data-status]');
      status.dataset.ok = String(eligible);
      status.textContent = eligible
        ? 'All requirements met in this browser. You can generate the certificate.'
        : done < need
          ? `Mark ${need - done} more lesson${need - done === 1 ? '' : 's'} done in this level.`
          : score === null
            ? 'Take the assessment to unlock this track.'
            : 'Assessment score below 70. Review the weak areas and try again.';
      card.querySelector('[data-cert-start]').disabled = !eligible;
    }
  }

  document.addEventListener('click', e => {
    const start = e.target.closest('[data-cert-start]');
    if (start) {
      const card = start.closest('.cert-card');
      current = card;
      $('cert-issue').hidden = false;
      $('cert-choice').textContent = card.querySelector('h2').textContent;
      $('cert-sheet').hidden = true;
      $('cert-print').hidden = true;
      $('cert-note').textContent = '';
      $('cert-issue').scrollIntoView({ behavior: 'smooth', block: 'start' });
      $('cert-name').focus();
      return;
    }
    if (e.target.id === 'cert-create') {
      const name = $('cert-name').value.trim();
      if (name.length < 2) {
        $('cert-note').dataset.ok = 'false';
        $('cert-note').textContent = 'Enter the name you want printed.';
        return;
      }
      if (!current) return;
      const title = current.querySelector('h2').textContent;
      const statement = current.querySelector('p').textContent;
      const date = new Date().toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric' });
      $('cert-name-out').textContent = name;
      $('cert-track-out').textContent = title;
      $('cert-statement-out').textContent = `This certifies that ${name} ${statement}`;
      $('cert-meta-out').textContent = `Issued ${date} · Reference LOCAL-${current.dataset.track.toUpperCase()}-${new Date().toISOString().slice(0, 10)}`;
      $('cert-sheet').hidden = false;
      $('cert-print').hidden = false;
      $('cert-note').dataset.ok = 'true';
      $('cert-note').textContent = 'Generated locally. Print or save as PDF, then keep your own copy.';
      $('cert-sheet').scrollIntoView({ behavior: 'smooth', block: 'center' });
      return;
    }
    if (e.target.id === 'cert-print') {
      document.body.classList.add('printing-certificate');
      try { window.print(); } finally { document.body.classList.remove('printing-certificate'); }
    }
  });

  window.addEventListener('storage', paint);
  paint();
})();

/* Four short exercises: phishing, password strength, deepfake checks, data classification. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };

  // 1. Phishing
  const PHISH = [
    {
      from: 'IT Service Desk <it-support@clinic-mail-verify.example>',
      subject: 'Action required: mailbox storage full',
      body: 'Your mailbox has exceeded its limit. Confirm your password within 24 hours or your account will be closed. Verify now at the link below.',
      phish: true,
      why: 'Three signals: a lookalike domain, a password request and a deadline. An IT desk never asks for your password.'
    },
    {
      from: 'Accounts <accounts@medsupply-gh.example>',
      subject: 'Updated bank details for invoice 5512',
      body: 'Please note our bank details have changed. Kindly pay invoice 5512 to the new account in the attached PDF today.',
      phish: true,
      why: 'A change of bank details plus urgency is the classic payment fraud pattern. Call the supplier on a number you already hold.'
    },
    {
      from: 'Facilities <facilities@adinkra-health.example>',
      subject: 'Water maintenance on Saturday',
      body: 'The mains water will be off on Saturday from 08:00 to 12:00 for scheduled work. No action needed.',
      phish: false,
      why: 'No link, no credential request, no payment and no urgency. It comes from an internal address and asks for nothing.'
    },
    {
      from: 'Gateway Bank <notifications@gatewaybank-gh.example>',
      subject: 'Your monthly statement is ready',
      body: 'Your statement is available in online banking. Sign in through the app or the address you normally use. We never ask for your PIN by email.',
      phish: false,
      why: 'It asks for no action in the message and points you to a channel you already use. Verify the domain if unsure, but the pattern is normal.'
    }
  ];

  function phishLab() {
    const root = $('phish');
    root.replaceChildren();
    PHISH.forEach((item, i) => {
      const card = el('div', 'card-check');
      const head = el('p', 'cy-tag', `Message ${i + 1}`);
      const from = el('p', 'card-from', item.from);
      const subj = el('strong', '', item.subject);
      const body = el('p', '', item.body);
      const btns = el('div', 'cy-chips');
      const fb = el('p', 'cy-feedback');
      fb.setAttribute('role', 'status');
      const make = (label, value) => {
        const b = el('button', 'cy-chip', label);
        b.type = 'button';
        b.addEventListener('click', () => {
          const correct = value === item.phish;
          fb.dataset.ok = String(correct);
          fb.textContent = `${correct ? 'Correct.' : 'Not this one.'} ${item.why}`;
          for (const other of btns.children) other.setAttribute('aria-pressed', String(other === b));
        });
        return b;
      };
      btns.append(make('Phishing', true), make('Legitimate', false));
      card.append(head, from, subj, body, btns, fb);
      root.append(card);
    });
  }

  // 2. Password strength, computed locally.
  const COMMON = ['password', 'welcome', 'admin', 'qwerty', 'letmein', 'ghana', 'accra', '1234', 'clinic', 'love'];
  const WORDS = ['harbour', 'cassava', 'lantern', 'pepper', 'kente', 'harmattan', 'drum', 'baobab', 'cocoa', 'market', 'sunbird', 'lagoon', 'mango', 'cattle', 'sunrise', 'kola'];
  function strength(pw) {
    let score = 0;
    const tips = [];
    if (!pw) return { score: 0, tips: ['Type something to see how it is judged.'] };
    if (pw.length >= 12) score += 35; else if (pw.length >= 8) score += 20; else tips.push('Length matters most. Aim for at least 12 characters.');
    if (pw.length >= 20) score += 15;
    if (/[a-z]/.test(pw) && /[A-Z]/.test(pw)) score += 10;
    if (/\d/.test(pw)) score += 10;
    if (/[^\w\s]/.test(pw)) score += 10;
    if (/\s/.test(pw)) score += 10;
    if (COMMON.some(w => pw.toLowerCase().includes(w))) { score = Math.min(score, 25); tips.push('It contains a common word or season that guessing tools try first.'); }
    if (/^(.)\1+$/.test(pw)) { score = Math.min(score, 15); tips.push('Repeating one character is trivially guessed.'); }
    if (/(.)\1{2,}/.test(pw)) score -= 5;
    if (score >= 80) tips.unshift('Strong. Keep it unique to this account and store it in a password manager.');
    else if (score >= 55) tips.unshift('Reasonable. Add length or a word you do not use elsewhere.');
    else tips.unshift('Weak. Prefer four unrelated words, or a generated password of 16 characters.');
    return { score: Math.max(0, Math.min(100, score)), tips };
  }
  function paintPassword() {
    const pw = $('pw').value;
    const { score, tips } = strength(pw);
    const bar = $('pw-bar');
    bar.style.width = score + '%';
    bar.dataset.band = score >= 80 ? 'good' : score >= 55 ? 'warn' : 'bad';
    const out = $('pw-out');
    out.dataset.ok = String(score >= 80);
    out.textContent = pw ? `Estimated strength ${score} of 100.` : '';
    const list = $('pw-tips');
    list.replaceChildren();
    for (const t of tips) list.append(el('li', '', t));
  }
  $('pw').addEventListener('input', paintPassword);
  $('pw-gen').addEventListener('click', () => {
    const pick = n => Array.from({ length: n }, () => WORDS[Math.floor(Math.random() * WORDS.length)]);
    const phrase = pick(4).join('-') + '-' + Math.floor(10 + Math.random() * 90);
    const box = $('pw-suggest');
    box.hidden = false;
    box.textContent = phrase;
    $('pw').value = phrase;
    paintPassword();
  });

  // 3. Deepfake checks
  const DEEP = [
    {
      scene: 'A video call shows your finance director asking you to pay a new supplier today. The audio drifts out of sync and the mouth movement is slightly off.',
      options: ['Ask them to blink, then proceed', 'Say their name and proceed', 'Hang up and call them on a number you already hold'],
      correct: 2,
      why: 'Appearance checks are unreliable. A callback on a stored number reaches the real person, or proves a shared secret.'
    },
    {
      scene: 'A voicemail in your daughter’s voice says she is in trouble and needs money sent to a friend’s account immediately.',
      options: ['Send the money, the voice is clear', 'Use the family safe word and call her back on her usual number', 'Reply by SMS asking for the account number'],
      correct: 1,
      why: 'Emotion plus urgency plus a payment request is the pattern. A pre-agreed phrase and an independent callback are the controls.'
    },
    {
      scene: 'An online interview candidate looks convincing, but the audio lags, the lighting is flat and they cannot answer a live follow-up about their own project.',
      options: ['Accept, the interview went well', 'End the interview and verify documents with the issuing body, then re-interview on your platform', 'Ask them to send a photo of their ID'],
      correct: 1,
      why: 'Synthetic identity fraud passes appearance checks. Verify documents independently and test live knowledge on your own platform.'
    }
  ];
  function deepLab() {
    const root = $('deep');
    root.replaceChildren();
    DEEP.forEach((item, i) => {
      const card = el('div', 'card-check');
      card.append(el('p', 'cy-tag', `Scenario ${i + 1}`), el('p', '', item.scene));
      const btns = el('div', 'cy-chips');
      const fb = el('p', 'cy-feedback');
      fb.setAttribute('role', 'status');
      item.options.forEach((opt, idx) => {
        const b = el('button', 'cy-chip', opt);
        b.type = 'button';
        b.addEventListener('click', () => {
          const ok = idx === item.correct;
          fb.dataset.ok = String(ok);
          fb.textContent = `${ok ? 'Correct.' : 'Not this one.'} ${item.why}`;
          for (const other of btns.children) other.setAttribute('aria-pressed', String(other === b));
        });
        btns.append(b);
      });
      card.append(btns, fb);
      root.append(card);
    });
  }

  // 4. Data classification
  const LABELS = ['Public', 'Internal', 'Confidential', 'Restricted'];
  const ITEMS = [
    { text: 'Clinic opening hours for the website', correct: 0, why: 'It is meant for the public and carries no personal data.' },
    { text: 'Staff shift roster for next week', correct: 1, why: 'Internal operations. Keep it inside the organisation and out of consumer AI tools.' },
    { text: 'List of patients with appointment times', correct: 2, why: 'Personal health data. Restrict to clinical staff and never paste it into an unapproved tool.' },
    { text: 'Payroll bank account numbers', correct: 3, why: 'Financial identifiers. Restricted access, encrypted at rest, never in email.' },
    { text: 'Notes from a management planning meeting', correct: 1, why: 'Internal. Not secret, but not for publication either.' },
    { text: 'Admin password for the patient portal', correct: 3, why: 'Secrets belong in a vault. A classification label alone is not enough.' }
  ];
  function classLab() {
    const root = $('classify');
    root.replaceChildren();
    ITEMS.forEach((item, i) => {
      const card = el('div', 'card-check');
      card.append(el('p', 'cy-tag', `Item ${i + 1}`), el('p', '', item.text));
      const btns = el('div', 'cy-chips');
      const fb = el('p', 'cy-feedback');
      fb.setAttribute('role', 'status');
      LABELS.forEach((label, idx) => {
        const b = el('button', 'cy-chip', label);
        b.type = 'button';
        b.addEventListener('click', () => {
          const ok = idx === item.correct;
          fb.dataset.ok = String(ok);
          fb.textContent = `${ok ? 'Correct.' : `Not this one, it is ${LABELS[item.correct]}.`} ${item.why}`;
          for (const other of btns.children) other.setAttribute('aria-pressed', String(other === b));
        });
        btns.append(b);
      });
      card.append(btns, fb);
      root.append(card);
    });
  }

  phishLab(); deepLab(); classLab(); paintPassword();
})();

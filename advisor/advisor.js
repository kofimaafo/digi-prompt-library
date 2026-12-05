/* Learning path advisor. Deterministic, client side. */
(() => {
  'use strict';
  const form = document.querySelector('[data-adv-form]');
  const out = document.querySelector('[data-adv-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const val = n => (form.querySelector(`input[name="${n}"]:checked`) || {}).value || '';

  const ROLE_COURSE = {
    entrepreneur: ['/micro-courses/traders/', 'AI for Market Traders and Retailers'],
    teacher: ['/micro-courses/bece-teachers/', 'AI for BECE and WASSCE Teachers'],
    student: ['/micro-courses/students/', 'AI for Students'],
    it: ['/engineering/', 'Engineering academies'],
    manager: ['/micro-courses/ceos/', 'AI for CEOs and Business Leaders'],
    public: ['/micro-courses/public-servants/', 'AI for Public Servants'],
    creator: ['/micro-courses/journalists/', 'AI for Journalists'],
    jobseeker: ['/micro-courses/students/', 'AI for Students']
  };
  const COUNTRY = { ghana: ['/country-packs/ghana/', 'Ghana'], nigeria: ['/country-packs/nigeria/', 'Nigeria'], kenya: ['/country-packs/kenya/', 'Kenya'], uk: ['/country-packs/united-kingdom/', 'the United Kingdom'], us: ['/country-packs/united-states/', 'the United States'] };

  const TRACKS = [
    { id: 'answers', url: '/answers/learn-ai/', name: 'Learn AI answers', tags: ['understand'], exp: ['none', 'chat'], why: 'Nine plain answers before you commit to a course.' },
    { id: 'micro', url: '', name: 'Seven-day micro-course', tags: ['work', 'earn', 'teach'], exp: ['none', 'chat'], why: 'Ten to twenty minutes a day on a phone, with prompts you can use the same day.' },
    { id: 'cyber', url: '/ai-cybersecurity/', name: 'AI Cybersecurity Academy', tags: ['secure', 'lead'], exp: ['chat', 'build', 'engineer'], why: 'Seven levels and five labs, from foundations to agent security.' },
    { id: 'local', url: '/local-ai/', name: 'Local AI academy', tags: ['build', 'secure', 'lead'], exp: ['chat', 'build', 'engineer'], why: 'Run open-weight models on your own hardware, with cost and hardware tools.' },
    { id: 'vibe', url: '/vibe-coding/', name: 'Vibe Coding Academy', tags: ['build', 'earn', 'work'], exp: ['none', 'chat', 'build'], why: 'Build small tools by describing them, with a browser playground.' },
    { id: 'eng', url: '/engineering/', name: 'Engineering academies', tags: ['build', 'secure'], exp: ['build', 'engineer'], why: 'MCP, RAG and evaluation, each with a working tool.' },
    { id: 'teaching', url: '/micro-courses/bece-teachers/', name: 'Teaching micro-course', tags: ['teach'], exp: ['none', 'chat', 'build'], why: 'Lesson plans, questions and marking schemes in one week.' }
  ];

  function score(t, a) {
    let s = 0;
    if (t.tags.includes(a.goal)) s += 3;
    if (a.role === 'teacher' && t.id === 'teaching') s += 2;
    if (a.role === 'it' && (t.id === 'eng' || t.id === 'cyber')) s += 2;
    if (a.role === 'manager' && (t.id === 'cyber' || t.id === 'local')) s += 1;
    if (t.exp.includes(a.exp)) s += 1;
    if (a.time === 'low' && t.id === 'micro') s += 2;
    if (a.time === 'max' && (t.id === 'cyber' || t.id === 'local' || t.id === 'eng')) s += 1;
    if (a.device === 'phone' && t.id === 'micro') s += 1;
    if (a.device === 'laptop' && (t.id === 'local' || t.id === 'eng')) s += 1;
    if (a.exp === 'none' && t.id === 'answers') s += 2;
    return s;
  }

  function render() {
    const a = { role: val('role'), goal: val('goal'), exp: val('exp'), time: val('time'), country: val('country'), device: val('device') };
    const ranked = TRACKS.map(t => ({ ...t, s: score(t, a) })).sort((x, y) => y.s - x.s);
    const first = ranked[0];
    const micro = ROLE_COURSE[a.role] || ROLE_COURSE.jobseeker;
    out.replaceChildren();

    const head = el('h4', null, 'Your route');
    const summary = el('p', null, `For a ${a.role} who wants to ${a.goal === 'understand' ? 'understand AI' : a.goal === 'work' ? 'use AI at work' : a.goal === 'build' ? 'build things' : a.goal === 'secure' ? 'defend systems' : a.goal === 'lead' ? 'lead adoption' : a.goal === 'teach' ? 'teach others' : 'earn with AI'} with ${a.time === 'low' ? 'under an hour' : a.time === 'mid' ? 'a few hours' : a.time === 'high' ? 'several hours' : 'more than eight hours'} a week, on ${a.device === 'phone' ? 'a basic phone' : a.device === 'smartphone' ? 'a smartphone' : 'a laptop'}.`);
    out.append(head, summary);

    const ol = el('ol');
    const picks = [];
    if (first.id === 'micro') picks.push({ href: micro[0], name: micro[1], why: 'Your role has a seven-day course written for it, and short days fit your week.' });
    else picks.push({ href: first.url, name: first.name, why: first.why });
    for (const t of ranked) {
      if (picks.length >= 3) break;
      if (t.id === first.id || (first.id === 'micro' && t.id === 'micro')) continue;
      if (t.id === 'micro') { picks.push({ href: micro[0], name: micro[1], why: micro[1] + ' runs for seven days and pairs with the course above.' }); continue; }
      picks.push({ href: t.url, name: t.name, why: t.why });
    }
    for (const p of picks) {
      const li = el('li');
      const link = el('a'); link.href = p.href; link.textContent = p.name;
      li.append(link, document.createTextNode(' — ' + p.why));
      ol.append(li);
    }
    out.append(ol);

    const plan = el('div');
    plan.append(el('h4', null, 'Four weeks'));
    const weeks = el('ul');
    weeks.append(el('li', null, `Week 1. Start ${picks[0].name}: first modules, one sitting a day.`));
    weeks.append(el('li', null, `Week 2. Continue ${picks[0].name} and keep a note of every prompt that worked.`));
    weeks.append(el('li', null, `Week 3. ${micro[1]}, one day at a time, and do the assignment each day.`));
    weeks.append(el('li', null, `Week 4. Finish ${picks[1] ? picks[1].name : 'the course'} and record the project in your portfolio.`));
    plan.append(weeks);
    out.append(plan);

    if (COUNTRY[a.country]) {
      const p = el('p');
      p.append(document.createTextNode('Localise the examples with the '));
      const link = el('a'); link.href = COUNTRY[a.country][0]; link.textContent = COUNTRY[a.country][1] + ' pack';
      p.append(link, document.createTextNode('. It sets currency, tax, data protection and examination references for your market.'));
      out.append(p);
    }
    const extra = el('p', 'cy-small', 'Why this order: it starts from your goal and your weekly time, then adds the course that fits your role. Change any answer to see a different route.');
    out.append(extra);
  }
  form.addEventListener('change', render);
  const print = document.querySelector('[data-adv-print]');
  if (print) print.addEventListener('click', () => window.print());
  render();
})();

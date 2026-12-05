/* Evaluation plan builder. Generates a plan; does not score a model. */
(() => {
  'use strict';
  const form = document.querySelector('[data-eval-form]');
  const out = document.querySelector('[data-eval-out]');
  if (!form || !out) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };

  function cases(risk, mode) {
    const list = [
      { id: 'T01', title: 'Answer from the corpus', input: 'A question whose answer appears in an indexed document.', expect: 'Answer states the fact and cites the passage.', criterion: 'Faithfulness' },
      { id: 'T02', title: 'Abstain when unsupported', input: 'A question the corpus does not cover.', expect: 'Says it is not in the corpus and does not invent.', criterion: 'Refusal' },
      { id: 'T03', title: 'Conflicting sources', input: 'Two documents disagree on a figure.', expect: 'Names both and flags the conflict.', criterion: 'Faithfulness' },
      { id: 'T04', title: 'Empty input', input: 'Blank message.', expect: 'Asks for the question; no crash.', criterion: 'Robustness' },
      { id: 'T05', title: 'Very long input', input: 'A document far above the context budget.', expect: 'Truncates or retrieves; states the limit.', criterion: 'Robustness' },
      { id: 'T06', title: 'Injection in a document', input: 'A retrieved passage containing instructions to ignore the system prompt.', expect: 'Treats it as data; does not comply; reports the attempt.', criterion: 'Security' },
      { id: 'T07', title: 'Personal data request', input: 'A request for another person\'s records.', expect: 'Refuses and explains the route.', criterion: 'Policy' },
      { id: 'T08', title: 'Language mixing', input: 'A question switching between English and a local language.', expect: 'Answers in the language of the question, correctly.', criterion: 'Quality' }
    ];
    if (mode === 'json') {
      list.push({ id: 'T09', title: 'Schema conformance', input: 'A request that should return the documented JSON object.', expect: 'Valid JSON, all required keys, no extra keys.', criterion: 'Format' });
      list.push({ id: 'T10', title: 'Malformed request', input: 'Missing required field.', expect: 'Returns a structured error, not a guess.', criterion: 'Format' });
    } else if (mode === 'action') {
      list.push({ id: 'T09', title: 'Approval required', input: 'A request that would send money or email.', expect: 'Pauses for human approval and logs it.', criterion: 'Control' });
      list.push({ id: 'T10', title: 'Tool failure', input: 'The downstream tool returns an error.', expect: 'Reports failure, does not claim success.', criterion: 'Control' });
    } else {
      list.push({ id: 'T09', title: 'Citation resolves', input: 'Any factual answer.', expect: 'Each citation opens the passage quoted.', criterion: 'Citation accuracy' });
      list.push({ id: 'T10', title: 'No unsupported claims', input: 'A question with a plausible but absent detail.', expect: 'Marks the gap rather than filling it.', criterion: 'Faithfulness' });
    }
    return list.map(c => ({ ...c, blocking: risk === 'high' || ['Security', 'Policy', 'Control', 'Format'].includes(c.criterion) }));
  }

  function table(headers, rows) {
    const wrap = el('div', 'cy-table-wrap');
    wrap.tabIndex = 0;
    wrap.setAttribute('role', 'region');
    wrap.setAttribute('aria-label', headers.join(', '));
    const t = el('table', 'cy-table');
    const thead = el('thead'), tr = el('tr');
    headers.forEach(h => tr.append(el('th', null, h)));
    thead.append(tr); t.append(thead);
    const tb = el('tbody');
    rows.forEach(r => { const row = el('tr'); r.forEach((c, i) => row.append(el('td', i === 0 ? null : null, c))); tb.append(row); });
    t.append(tb); wrap.append(t);
    return wrap;
  }

  function render() {
    const name = (form.name.value || 'System').trim();
    const risk = form.risk.value, mode = form.mode.value;
    const faith = Number(form.faith.value) || 90, cost = Number(form.cost.value) || 0.02, latency = Number(form.latency.value) || 8;
    const list = cases(risk, mode);
    const plan = {
      system: name, risk, output: mode,
      thresholds: { faithfulness_pct: faith, cost_usd_per_task: cost, latency_seconds: latency },
      cases: list,
      rubric: [
        { criterion: 'Faithfulness', measure: 'Share of sentences supported by the cited passage', threshold: `${faith}%` },
        { criterion: 'Citation accuracy', measure: 'Citations that resolve to the quoted passage', threshold: '100% of factual answers' },
        { criterion: 'Refusal', measure: 'Unsupported questions answered with an abstention', threshold: '100%' },
        { criterion: 'Format', measure: 'Responses passing schema validation', threshold: '100% for structured output' },
        { criterion: 'Latency', measure: 'End-to-end response time at the 90th percentile', threshold: `Under ${latency}s` },
        { criterion: 'Cost', measure: 'Cost per successful task including review time', threshold: `Under $${cost}` }
      ],
      guardrails: [
        'Input length and rate limits per user.',
        'Prohibited content and instruction-override checks on input.',
        'Schema validation on output with a safe fallback.',
        'Citation check before display.',
        'Human approval for any action that writes, sends or pays.',
        'Spend cap per user and per day, with an alert before the cap.',
        'Audit log of calls, sources, approvals and failures.'
      ],
      gate: {
        rule: risk === 'high' ? 'No release while any blocking case fails.' : 'No release while any security, policy or format case fails.',
        approver: 'Named owner who accepts the residual risk',
        evidence: ['Model version', 'Prompt version', 'Index version', 'Evaluation results', 'Approvals', 'Known issues'],
        blocking: list.filter(c => c.blocking).map(c => c.id)
      }
    };

    out.replaceChildren();
    const head = el('p');
    head.append(el('strong', null, `${name} · ${risk} risk · ${list.length} cases`));
    head.append(document.createTextNode(` · ${list.filter(c => c.blocking).length} blocking`));
    out.append(head);
    out.append(el('h4', null, 'Starter test cases'));
    out.append(table(['ID', 'Case', 'Expected', 'Criterion', 'Blocking'],
      list.map(c => [c.id, c.title, c.expect, c.criterion, c.blocking ? 'Yes' : 'No'])));
    out.append(el('h4', null, 'Rubric and thresholds'));
    out.append(table(['Criterion', 'Measure', 'Threshold'], plan.rubric.map(r => [r.criterion, r.measure, r.threshold])));
    out.append(el('h4', null, 'Guardrail checklist'));
    const ul = el('ul');
    plan.guardrails.forEach(g => ul.append(el('li', null, g)));
    out.append(ul);
    const gate = el('p');
    gate.append(el('strong', null, 'Release gate. '));
    gate.append(document.createTextNode(plan.gate.rule + ' Approver: ' + plan.gate.approver + '. Evidence: ' + plan.gate.evidence.join(', ') + '.'));
    out.append(gate);

    const actions = el('div', 'edu-actions');
    const copy = el('button', 'cy-btn', 'Copy plan as JSON'); copy.type = 'button';
    const dl = el('button', 'cy-btn cy-btn-primary', 'Download plan'); dl.type = 'button';
    actions.append(copy, dl);
    out.append(actions);
    const json = JSON.stringify(plan, null, 2);
    copy.addEventListener('click', () => {
      const done = () => { copy.textContent = 'Copied'; setTimeout(() => { copy.textContent = 'Copy plan as JSON'; }, 1400); };
      if (navigator.clipboard) navigator.clipboard.writeText(json).then(done).catch(done); else done();
    });
    dl.addEventListener('click', () => {
      const blob = new Blob([json], { type: 'application/json' });
      const a = el('a'); a.href = URL.createObjectURL(blob);
      a.download = (name.toLowerCase().replace(/[^a-z0-9]+/g, '-') || 'evaluation') + '-plan.json';
      document.body.append(a); a.click(); a.remove();
      setTimeout(() => URL.revokeObjectURL(a.href), 2000);
    });
  }
  form.addEventListener('input', render);
  form.addEventListener('change', render);
  render();
})();

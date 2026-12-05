/* Loan affordability and risk triage. Arithmetic and prompts, not a decision. */
(() => {
  'use strict';
  const f = document.querySelector('[data-bk-form]');
  const o = document.querySelector('[data-bk-out]');
  if (!f || !o) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const n = v => { const x = Number(v); return Number.isFinite(x) && x >= 0 ? x : 0; };
  const ghs = v => 'GHS ' + new Intl.NumberFormat('en-GB', { maximumFractionDigits: 2 }).format(v);

  function payment(principal, months, annualPct) {
    const r = annualPct / 100 / 12;
    if (principal <= 0 || months <= 0) return 0;
    if (r === 0) return principal / months;
    return principal * r / (1 - Math.pow(1 + r, -months));
  }

  function band(dti, residual) {
    if (residual <= 0) return ['Decline on affordability', 'bad', 'The payment leaves nothing for living costs.'];
    if (dti <= 0.4) return ['Proceed to full assessment', 'ok', 'The ratio sits within a common affordability range.'];
    if (dti <= 0.5) return ['Refer for manual review', 'warn', 'The ratio is high and needs a named reviewer.'];
    return ['High ratio, likely decline', 'bad', 'Only strong mitigants would justify this.'];
  }

  function render() {
    const income = n(f.income.value), oblig = n(f.oblig.value);
    const amount = n(f.amount.value), term = Math.max(1, Math.round(n(f.term.value) || 1));
    const rate = n(f.rate.value), coll = f.coll.value;
    const pay = payment(amount, term, rate);
    const total = oblig + pay;
    const dti = income > 0 ? total / income : 1;
    const residual = income - total;
    const stressPay = payment(amount, term, rate + 2);
    const stressDti = income > 0 ? (oblig + stressPay) / income : 1;
    const [label, tone, why] = band(dti, residual);

    o.replaceChildren();
    const h = el('h4', null, label);
    h.dataset.tone = tone;
    o.append(h, el('p', null, why));
    const ul = el('ul');
    const rows = [
      ['Monthly payment', ghs(pay)],
      ['Total monthly obligations', ghs(total)],
      ['Debt-to-income ratio', `${(dti * 100).toFixed(1)} per cent`],
      ['Monthly residual', ghs(residual)],
      ['Stress test at ' + (rate + 2).toFixed(1) + ' per cent', `${ghs(stressPay)} payment, ratio ${(stressDti * 100).toFixed(1)} per cent`],
      ['Collateral or guarantor', coll === 'none' ? 'None recorded' : coll === 'partial' ? 'Partial' : 'Full cover']
    ];
    rows.forEach(([k, v]) => { const li = el('li'); li.append(el('strong', null, k + ': '), document.createTextNode(v)); ul.append(li); });
    o.append(ul);
    o.append(el('h4', null, 'What the file needs'));
    const need = el('ul');
    ['Evidence of income for at least three months.',
     'Statement of existing obligations, including informal ones.',
     'Repayment source and date, not just an intention.',
     'Collateral or guarantor documents if claimed.',
     'A recorded decision with the reason and the approver.'].forEach(t => need.append(el('li', null, t)));
    o.append(need);
    o.append(el('p', 'cy-small', 'This page does not know the customer, the policy or the law. It shows arithmetic and prompts a review.'));
  }
  f.addEventListener('input', render);
  f.addEventListener('change', render);
  render();
})();

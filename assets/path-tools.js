/* Industry path tools: landed cost, verification checklist, ROI. */
(() => {
  'use strict';
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const num = v => { const n = Number(v); return Number.isFinite(n) && n >= 0 ? n : 0; };
  const SYM = { GHS: '₵', NGN: '₦', KES: 'KSh ', GBP: '£', USD: '$' };
  const money = (v, s) => s + new Intl.NumberFormat('en-GB', { maximumFractionDigits: 2 }).format(v);

  const supply = document.querySelector('[data-supply-form]');
  if (supply) {
    const out = document.querySelector('[data-supply-out]');
    const render = () => {
      const sym = SYM[supply.currency.value] || '';
      const goods = num(supply.goods.value), freight = num(supply.freight.value);
      const ins = goods * num(supply.ins.value) / 100;
      const duty = (goods + freight) * num(supply.duty.value) / 100;
      const clear = num(supply.clear.value), inland = num(supply.inland.value);
      const units = Math.max(1, num(supply.units.value));
      const margin = num(supply.margin.value);
      const total = goods + freight + ins + duty + clear + inland;
      const perUnit = total / units;
      const price = perUnit * (1 + margin / 100);
      out.replaceChildren();
      out.append(el('h4', null, `${money(total, sym)} landed cost`));
      const big = el('p', 'edu-big', money(perUnit, sym));
      big.append(el('span', 'cy-small', ' per unit'));
      out.append(big);
      const ul = el('ul');
      [['Goods', money(goods, sym)], ['Freight', money(freight, sym)], ['Insurance', money(ins, sym)],
       ['Duty and VAT', money(duty, sym)], ['Clearance', money(clear, sym)], ['Inland', money(inland, sym)],
       [`Suggested price at ${margin}% margin`, money(price, sym)]].forEach(([k, v]) => {
        const li = el('li'); li.append(el('strong', null, k + ': '), document.createTextNode(v)); ul.append(li);
      });
      out.append(ul, el('p', 'cy-small', 'Rates are yours. Confirm the tariff, the exchange rate and the charges before quoting.'));
    };
    supply.addEventListener('input', render); render();
  }

  const journ = document.querySelector('[data-journalism-form]');
  if (journ) {
    const out = document.querySelector('[data-journalism-out]');
    const render = () => {
      const claim = journ.claim.value.trim() || 'the claim';
      const type = journ.type.value, src = journ.src.value;
      const base = [
        'Locate the primary document and read it in full, not the summary.',
        'Name at least two independent sources for the central fact.',
        'Record what each source knows first hand and what they were told.',
        'Check dates, names and figures against the documents.',
        'Write the sentence you can defend, and label anything unconfirmed as an allegation.'
      ];
      const extra = {
        number: ['Recompute the figure from the source table, not the press release.', 'Check the unit and the time period.'],
        quote: ['Compare the quote with the recording, word for word.', 'Confirm the date and the audience.'],
        image: ['Find the first appearance of the file and any higher-quality original.', 'Ask the subject whether it is authentic.', 'Do not present a detection score as proof.'],
        fact: ['Ask the institution for its record of the decision.']
      }[type] || [];
      const srcSteps = {
        doc: ['Check the document is complete, signed and dated.'],
        person: ['Confirm the person is who they say and has direct knowledge.'],
        anon: ['Explain to the audience why anonymity was granted.', 'Corroborate the account independently.'],
        social: ['Archive the post and verify the account.'],
        none: ['Find the primary source before writing a single line.']
      }[src] || [];
      out.replaceChildren();
      out.append(el('h4', null, 'Checks for this claim'));
      const ol = el('ol');
      [...base, ...extra, ...srcSteps].forEach(t => ol.append(el('li', null, t)));
      out.append(ol);
      out.append(el('p', 'cy-small', `Claim under test: ${claim}`));
      const btn = el('button', 'cy-btn', 'Download source log'); btn.type = 'button';
      btn.addEventListener('click', () => {
        const md = ['# Source log', '', `**Claim.** ${claim}`, '', '## Checks', ...([...base, ...extra, ...srcSteps].map((t, i) => `${i + 1}. ${t}`)),
          '', '## Sources', '', '| Source | Type | First-hand? | Document | Date checked |', '| --- | --- | --- | --- | --- |', '| | | | | |', '',
          'A claim without a primary document or two independent sources is an allegation.'].join('\n');
        const a = el('a'); a.href = URL.createObjectURL(new Blob([md], { type: 'text/markdown' }));
        a.download = 'source-log.md'; document.body.append(a); a.click(); a.remove();
      });
      out.append(btn);
    };
    journ.addEventListener('input', render); render();
  }

  const exec = document.querySelector('[data-executive-form]');
  if (exec) {
    const out = document.querySelector('[data-executive-out]');
    const render = () => {
      const people = Math.max(1, num(exec.people.value));
      const hours = num(exec.hours.value), cost = num(exec.cost.value);
      const license = num(exec.license.value), capex = num(exec.integrate.value) + num(exec.training.value);
      const review = num(exec.review.value), outputs = num(exec.outputs.value);
      const errors = num(exec.errors.value), years = Math.max(1, Math.round(num(exec.years.value)));
      const labour = people * hours * 52 * cost;
      const reviewCost = people * outputs * 52 * (review / 60) * cost;
      const net = labour + errors - license - reviewCost;
      const payback = net > 0 ? capex / net * 12 : null;
      const roi = capex > 0 ? ((net * years - capex) / capex) * 100 : 0;
      out.replaceChildren();
      out.append(el('h4', null, net > 0 ? 'Positive case on these inputs' : 'Negative case on these inputs'));
      const big = el('p', 'edu-big', payback ? `${Math.ceil(payback)} months to payback` : 'No payback at these inputs');
      out.append(big);
      const ul = el('ul');
      [['Time saved per year', money(labour, '$')], ['Error cost avoided', money(errors, '$')],
       ['Licences', money(license, '$')], ['Review time', money(reviewCost, '$')],
       ['One-off cost', money(capex, '$')], [`Net annual benefit`, money(net, '$')],
       [`Return over ${years} years`, `${roi.toFixed(0)} per cent`]].forEach(([k, v]) => {
        const li = el('li'); li.append(el('strong', null, k + ': '), document.createTextNode(v)); ul.append(li);
      });
      out.append(ul);
      out.append(el('p', 'cy-small', `The answer is most sensitive to hours saved (${hours} per person per week) and the loaded cost ($${cost} per hour). Challenge both before deciding.`));
    };
    exec.addEventListener('input', render); render();
  }
})();

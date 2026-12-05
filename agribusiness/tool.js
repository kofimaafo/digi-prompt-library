/* Farm profitability calculator. Illustrative figures only. */
(() => {
  'use strict';
  const f = document.querySelector('[data-ag-form]');
  const o = document.querySelector('[data-ag-out]');
  if (!f || !o) return;
  const el = (t, c, x) => { const n = document.createElement(t); if (c) n.className = c; if (x != null) n.textContent = x; return n; };
  const n = v => { const x = Number(v); return Number.isFinite(x) && x > 0 ? x : 0; };
  const ghs = v => 'GHS ' + new Intl.NumberFormat('en-GB', { maximumFractionDigits: 2 }).format(v);

  function render() {
    const crop = f.crop.value;
    const area = n(f.area.value) || 1;
    const y = n(f['yield'].value);
    const price = n(f.price.value);
    const costs = n(f.seed.value) + n(f.fert.value) + n(f.labour.value) + n(f.transport.value);
    const revenue = y * price;
    const profit = revenue - costs;
    const perKg = costs / y;
    const margin = revenue > 0 ? (profit / revenue) * 100 : 0;

    o.replaceChildren();
    o.append(el('h4', null, profit >= 0 ? `${crop}: covers its costs` : `${crop}: below break-even`));
    const big = el('p', 'edu-big', ghs(profit));
    big.append(el('span', 'cy-small', ' profit for the plot'));
    o.append(big);
    const rows = [
      ['Revenue', `${ghs(revenue)} (${y} kg at ${ghs(price)}/kg)`],
      ['Total cost', ghs(costs)],
      ['Cost per kg', y > 0 ? ghs(perKg) : 'enter a yield'],
      ['Break-even price', y > 0 ? ghs(perKg) + ' per kg' : 'enter a yield'],
      ['Margin', `${margin.toFixed(1)} per cent`],
      ['Profit per acre', ghs(profit / area)]
    ];
    const ul = el('ul');
    rows.forEach(([k, v]) => { const li = el('li'); li.append(el('strong', null, k + ': '), document.createTextNode(v)); ul.append(li); });
    o.append(ul);
    const notes = el('ul', 'cy-small');
    ['Costs exclude land rent, family labour and the cost of capital unless you entered them.',
     'Saleable yield should be what you can sell, not what you harvested.',
     'Prices move. Recalculate when input or market prices change.'].forEach(t => notes.append(el('li', null, t)));
    o.append(notes);
  }
  f.addEventListener('input', render);
  f.addEventListener('change', render);
  render();
})();

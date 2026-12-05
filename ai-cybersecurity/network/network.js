/* Network security simulator: synthetic flows against switchable controls. */
(() => {
  'use strict';
  const $ = id => document.getElementById(id);
  const POLICIES = {
    segmentation: 'Network segmentation',
    ips: 'Intrusion prevention',
    dns: 'DNS filtering',
    waf: 'Web application firewall',
    dlp: 'Data loss prevention',
    edr: 'Endpoint protection',
    apigateway: 'API gateway',
    aigateway: 'AI security gateway'
  };
  const FLOWS = [
    { from: 'WS-014 reception', to: 'SRV-DB-01 patients', what: 'Direct database connection on 1433', policy: 'segmentation', bad: true },
    { from: 'Guest Wi-Fi', to: 'SRV-WEB-02 internal port', what: 'Guest device reaching an internal admin port', policy: 'segmentation', bad: true },
    { from: 'LT-207 finance', to: 'cdn-sync-update.example', what: 'DNS lookup for a domain registered four days ago', policy: 'dns', bad: true },
    { from: 'WS-014 reception', to: '185.220.101.4:443', what: 'Beacon every 60 seconds, 4 KB out', policy: 'ips', bad: true },
    { from: 'Internet client', to: 'SRV-WEB-02 /search', what: 'Request with a union select payload', policy: 'waf', bad: true },
    { from: 'SRV-DB-01', to: '203.0.113.88:8443', what: '1.8 GB outbound in twelve minutes', policy: 'dlp', bad: true },
    { from: 'WS-014 reception', to: 'Local process', what: 'WINWORD.EXE spawns encoded PowerShell', policy: 'edr', bad: true },
    { from: 'Partner API', to: '/patients', what: '5,000 requests a minute from one key', policy: 'apigateway', bad: true },
    { from: 'AI assistant', to: 'External model', what: 'Prompt containing a patient record', policy: 'aigateway', bad: true },
    { from: 'Reception', to: 'Intranet print queue', what: 'Print a clinic schedule', policy: null, bad: false },
    { from: 'Monitoring', to: 'SRV-DB-01 metrics', what: 'Read CPU and disk counters', policy: null, bad: false },
    { from: 'LT-207 finance', to: 'update service', what: 'Signed operating system update', policy: null, bad: false }
  ];

  const on = () => new Set([...document.querySelectorAll('[data-policy]')].filter(b => b.getAttribute('aria-pressed') === 'true').map(b => b.dataset.policy));

  function run() {
    const enabled = on();
    const body = $('flow-table').querySelector('tbody');
    body.replaceChildren();
    let allowed = 0, blocked = 0, exposed = 0;
    for (const f of FLOWS) {
      const controlled = Boolean(f.policy);
      const isBlocked = controlled && enabled.has(f.policy);
      if (isBlocked) blocked += 1; else allowed += 1;
      if (!isBlocked && f.bad) exposed += 1;
      const tr = body.insertRow();
      tr.insertCell().textContent = `${f.from} → ${f.to}: ${f.what}`;
      const verdict = document.createElement('span');
      verdict.className = isBlocked ? 'cy-ok' : f.bad ? 'cy-bad' : 'cy-ok';
      verdict.textContent = isBlocked ? 'Blocked' : f.bad ? 'Passed' : 'Allowed';
      tr.insertCell().append(verdict);
      tr.insertCell().textContent = controlled ? (isBlocked ? POLICIES[f.policy] : `${POLICIES[f.policy]} is off`) : 'No control needed';
    }
    $('net-allowed').textContent = String(allowed);
    $('net-blocked').textContent = String(blocked);
    $('net-total').textContent = String(FLOWS.length);
    const note = $('net-note');
    note.dataset.ok = exposed === 0 ? 'true' : 'false';
    note.textContent = exposed === 0
      ? 'All harmful flows were stopped. The three ordinary flows still passed, which is what a working control set looks like.'
      : `${exposed} harmful flow${exposed > 1 ? 's' : ''} passed because a control was switched off. Re-enable it and run again.`;
  }

  for (const b of document.querySelectorAll('[data-policy]')) {
    b.addEventListener('click', () => {
      b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') === 'true' ? 'false' : 'true');
    });
  }
  $('send').addEventListener('click', run);
  $('reset-net').addEventListener('click', () => {
    for (const b of document.querySelectorAll('[data-policy]')) b.setAttribute('aria-pressed', 'true');
    $('flow-table').querySelector('tbody').replaceChildren();
    $('net-note').textContent = '';
    for (const id of ['net-allowed', 'net-blocked', 'net-total']) $(id).textContent = '0';
  });
})();

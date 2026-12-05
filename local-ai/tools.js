/* Local AI academy tools. Deterministic, client side, no network calls. */
(() => {
  'use strict';
  const $ = (s, r = document) => r.querySelector(s);
  const num = (v) => { const n = Number(v); return Number.isFinite(n) ? n : 0; };
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };
  const fmt = (v) => new Intl.NumberFormat('en-GB', { maximumFractionDigits: v < 100 ? 2 : 0 }).format(v);
  const SYM = { GHS: '₵', NGN: '₦', KES: 'KSh ', GBP: '£', USD: '$' };

  /* ---------- Hardware checker ---------- */
  const hw = $('[data-hw-form]'), hwOut = $('[data-hw-out]');
  function hardware() {
    if (!hw) return;
    const ram = num(hw.ram.value), vram = num(hw.vram.value), size = num(hw.size.value);
    const bytes = num(hw.quant.value), work = hw.work.value;
    const need = size * bytes * 1.25 + 1.0;
    const disk = size * bytes * 1.1 + 2;
    const usable = Math.max(0, vram - 1.5);
    const total = vram + ram * 0.55;
    let verdict, tone, advice;
    if (vram > 0 && need <= usable) {
      verdict = 'Fits in GPU memory'; tone = 'ok';
      advice = 'This is the fast path. Expect the shortest response times and full context.';
    } else if (need <= total && vram > 0) {
      verdict = 'Runs with partial offload'; tone = 'warn';
      advice = 'Part of the model sits in system memory. Usable for drafting and batch work, slower for live chat.';
    } else if (need <= ram) {
      verdict = 'CPU only'; tone = 'warn';
      advice = 'It will run, but expect seconds per sentence. Suits overnight jobs, not conversation.';
    } else {
      verdict = 'Does not fit'; tone = 'bad';
      advice = 'Reduce the parameter count or use 4-bit. Close other applications and leave memory for the operating system.';
    }
    const maxFit = usable > 0 ? Math.floor((usable - 1.0) / (bytes * 1.25)) : 0;
    hwOut.replaceChildren();
    const head = el('h4', null, verdict);
    const chip = el('span', 'edu-chip', `${fmt(need)} GB needed`);
    chip.dataset.state = tone === 'bad' ? 'warn' : tone;
    const row = el('div', 'edu-chiprow'); row.append(chip);
    const diskChip = el('span', 'edu-chip', `${fmt(disk)} GB on disk`);
    diskChip.dataset.state = 'ok';
    row.append(diskChip);
    if (vram > 0 && maxFit > 0) row.append(el('span', 'edu-chip', `Up to ${maxFit}B in ${vram} GB at this precision`));
    const p = el('p', null, advice);
    const ul = el('ul');
    const notes = {
      chat: 'Live chat needs the model warm and in memory. Measure with your own questions.',
      docs: 'Long documents consume context. Retrieval sends passages rather than whole files.',
      code: 'Coding assistants benefit from larger context and a mid-size model.',
      batch: 'Batch work tolerates CPU-only inference if the queue can wait.'
    };
    [notes[work], 'Allow 25 per cent extra memory for context and runtime overhead.',
     'Figures are estimates. Test before buying hardware.'].forEach(t => ul.append(el('li', null, t)));
    hwOut.append(head, row, p, ul);
  }
  if (hw) { hw.addEventListener('input', hardware); hardware(); }

  /* ---------- Cost calculator ---------- */
  const cost = $('[data-cost-form]'), costOut = $('[data-cost-out]');
  function costs() {
    if (!cost) return;
    const tokens = num(cost.tokens.value), price = num(cost.price.value), hwCost = num(cost.hw.value);
    const watts = num(cost.watts.value), hours = num(cost.hours.value), days = num(cost.days.value);
    const tariff = num(cost.tariff.value), fx = Math.max(0.0001, num(cost.fx.value));
    const years = Math.max(1, num(cost.years.value)), maint = num(cost.maint.value);
    const cur = cost.currency.value, sym = SYM[cur] || '';
    const hosted = tokens * price;
    const elecLocal = watts * hours * days / 1000 * tariff;
    const elecUSD = elecLocal / fx;
    const maintUSD = hwCost * maint / 100 / 12;
    const localUSD = elecUSD + maintUSD;
    const saving = hosted - localUSD;
    const breakEven = saving > 0.5 ? hwCost / saving : null;
    const hostedThree = hosted * 12 * years;
    const localThree = hwCost + localUSD * 12 * years;
    costOut.replaceChildren();
    costOut.append(el('h4', null, 'Monthly comparison'));
    const dl = el('div');
    const line = (label, local, usd) => {
      const p = el('p');
      p.append(el('strong', null, label + ': '));
      p.append(document.createTextNode(`${sym}${fmt(local)}` + (cur === 'USD' ? '' : ` (about $${fmt(usd)})`)));
      return p;
    };
    dl.append(line('Hosted API', hosted * fx, hosted));
    dl.append(line('Electricity', elecLocal, elecUSD));
    dl.append(line('Maintenance reserve', maintUSD * fx, maintUSD));
    const totalP = el('p');
    totalP.append(el('strong', null, 'Self-hosted running cost: '));
    totalP.append(document.createTextNode(`${sym}${fmt(elecLocal + maintUSD * fx)}`));
    dl.append(totalP);
    const big = el('p', 'edu-big');
    big.textContent = breakEven ? `${fmt(Math.ceil(breakEven))} months to break even` : 'No break-even at this volume';
    const note = el('p', 'cy-small');
    note.textContent = breakEven
      ? `Hardware pays for itself after about ${Math.ceil(breakEven)} months if usage stays at ${fmt(tokens)} million tokens a month.`
      : 'At this volume the hosted price is below the running cost of your own server. Increase usage, or reduce hardware and power costs.';
    const tco = el('p');
    tco.append(el('strong', null, `Over ${years} years: `));
    tco.append(document.createTextNode(`hosted $${fmt(hostedThree)} against self-hosted $${fmt(localThree)}.`));
    const assumptions = el('ul');
    ['Hosted price is a blended rate you supply, not a live quote.',
     'Hardware is treated as paid once, with a maintenance reserve each month.',
     'Electricity uses your tariff and the server draw you entered.',
     'Power for cooling, networking and staff time is not included.'].forEach(t => assumptions.append(el('li', null, t)));
    costOut.append(dl, big, note, tco, assumptions);
  }
  if (cost) { cost.addEventListener('input', costs); costs(); }

  /* ---------- Deployment generator ---------- */
  const cfg = $('[data-cfg-form]'), cfgOut = $('[data-cfg-out]');
  function block(title, lines) {
    const wrap = el('div');
    wrap.append(el('h4', null, title));
    const pre = el('pre'); pre.textContent = lines.filter(Boolean).join('\n');
    pre.tabIndex = 0;
    wrap.append(pre);
    return wrap;
  }
  function config() {
    if (!cfg) return;
    const os = cfg.os.value, rt = cfg.runtime.value;
    const model = (cfg.model.value || 'llama3.2').trim().replace(/[^\w.:\/-]/g, '');
    const port = num(cfg.port.value) || 11434;
    const out = [];
    let verify = '';
    if (rt === 'ollama') {
      out.push(block('Install', [
        os === 'linux' ? 'curl -fsSL https://ollama.com/install.sh | sh' :
        os === 'macos' ? 'brew install ollama   # or download the app from ollama.com/download' :
        'winget install Ollama.Ollama   # or download the installer from ollama.com/download'
      ]));
      out.push(block('Pull and run', [`ollama pull ${model}`, `ollama run ${model}`]));
      if (port !== 11434) out.push(block('Use a different port', [`OLLAMA_HOST=127.0.0.1:${port} ollama serve`]));
      verify = `curl http://localhost:${port}/api/generate -d '{"model":"${model}","prompt":"Hello","stream":false}'`;
    } else if (rt === 'docker-ollama') {
      out.push(block('Run the container', [
        'docker run -d --gpus all -v ollama:/root/.ollama \\',
        `  -p 127.0.0.1:${port}:11434 --name ollama ollama/ollama`,
        '',
        '# No NVIDIA GPU: omit --gpus all'
      ]));
      out.push(block('Pull a model', [`docker exec -it ollama ollama pull ${model}`]));
      verify = `curl http://localhost:${port}/api/tags`;
    } else if (rt === 'openwebui') {
      out.push(block('Run Open WebUI against your Ollama host', [
        'docker run -d -p 3000:8080 --add-host=host.docker.internal:host-gateway \\',
        '  -e OLLAMA_BASE_URL=http://host.docker.internal:11434 \\',
        '  -v open-webui:/app/backend/data --name open-webui --restart always \\',
        '  ghcr.io/open-webui/open-webui:main'
      ]));
      out.push(block('Then', ['Open http://localhost:3000 and create the first account.',
        'Create further accounts and assign roles before sharing the address.']));
      verify = 'curl http://localhost:3000/health';
    } else if (rt === 'llamacpp') {
      out.push(block('Build from source', [
        'git clone https://github.com/ggml-org/llama.cpp', 'cd llama.cpp',
        'cmake -B build', 'cmake --build build --config Release'
      ]));
      out.push(block('Download a quantised model, then run', [
        '# place the .gguf file in ./models',
        './build/bin/llama-cli -m ./models/model.gguf -p "Hello" -n 128'
      ]));
      out.push(block('Serve an HTTP endpoint', [
        './build/bin/llama-server -m ./models/model.gguf --host 127.0.0.1 --port 8080'
      ]));
      verify = 'curl http://localhost:8080/v1/models';
    } else if (rt === 'vllm') {
      out.push(block('Install and serve', [
        'python -m venv .venv && source .venv/bin/activate',
        'pip install vllm',
        `vllm serve ${model} --host 127.0.0.1 --port 8000`
      ]));
      out.push(block('Call the OpenAI-compatible endpoint', [
        'curl http://localhost:8000/v1/chat/completions \\',
        '  -H "Content-Type: application/json" \\',
        `  -d '{"model":"${model}","messages":[{"role":"user","content":"Hello"}]}'`
      ]));
      verify = 'curl http://localhost:8000/v1/models';
    } else {
      out.push(block('LM Studio', [
        '1. Install LM Studio and download a model from the search tab.',
        '2. Open the Developer tab and start the local server.',
        '3. Note the port it reports, usually 1234.',
        '4. Point your client at http://localhost:1234/v1.'
      ]));
      verify = 'curl http://localhost:1234/v1/models';
    }
    const sec = el('ul');
    ['Bind to 127.0.0.1 until authentication is in place.',
     'Put TLS and authentication in front of anything staff can reach.',
     'Disable telemetry and update checks you do not need.',
     'Record the model tag and digest you deployed.',
     'Back up configuration and indexes, not only the model files.'].forEach(t => sec.append(el('li', null, t)));
    cfgOut.replaceChildren(el('h4', null, `Configuration for ${rt} on ${os}`), ...out,
      block('Verify', [verify]), el('h4', null, 'Security checklist'), sec);
  }
  if (cfg) { cfg.addEventListener('input', config); cfg.addEventListener('change', config); config(); }
})();

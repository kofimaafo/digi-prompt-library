from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "local-ai"
OUT.mkdir(exist_ok=True)
MODS = __import__("data_local").MODULES
SIZES = __import__("data_local").MODEL_SIZES
TOOLS_URL = "/local-ai/tools/"


def hub():
    strip_items = [
        ("book", "Six modules, 26 lessons", "Short reads with a check after each one"),
        ("cpu", "Three working tools", "Hardware, cost and deployment, all client side"),
        ("lock", "Nothing leaves the browser", "No accounts, no uploads, local progress"),
        ("globe", "Sovereignty by design", "Decide where the machine and the data sit"),
    ]
    route = [(f"/local-ai/{m['slug']}/", m["title"], m["summary"], f"{len(m['lessons'])} lessons") for m in MODS]
    tool_cards = [
        (TOOLS_URL + "#hardware", "cpu", "Tool", "Hardware compatibility checker",
         "Enter memory and a model size to see what fits, what offloads and what will not run."),
        (TOOLS_URL + "#cost", "wallet", "Tool", "Local AI cost calculator",
         "Compare an API bill with hardware, power and maintenance in five currencies."),
        (TOOLS_URL + "#config", "wrench", "Tool", "Deployment configuration generator",
         "Step-by-step commands for Ollama, Docker, Open WebUI, llama.cpp and vLLM."),
    ]
    body = f"""
<section class="cy-section">
{strip(strip_items)}
</section>
<section class="cy-section" id="route">
<p class="cy-kicker">The route</p><h2>Six modules, then a working server</h2>
<p class="cy-lede">Each module stands alone. Read them in order if you are new to self-hosting.</p>
{steps(route)}
</section>
<section class="cy-section" id="tools">
<p class="cy-kicker">Practice</p><h2>Three tools you can use now</h2>
{cards(tool_cards)}
</section>
<section class="cy-section" id="sizes">
<p class="cy-kicker">Reference</p><h2>Model sizes in plain terms</h2>
{table("Model size classes and typical hardware", ["Class", "Parameters", "Typical home"],
      [(f"<b>{a}</b>", b, c) for a, b, c in SIZES],
      "Parameter counts are approximate. Memory depends on quantisation, context length and runtime overhead.")}
{callout("Local is not automatically private",
         "A local model cannot call a vendor, but the application around it can. Telemetry, update checks, crash reports and analytics all leave the machine. Isolation and configuration are the controls; the word local is not.", "warn")}
</section>
<section class="cy-section">
<h2>Where this connects</h2>
<p>Security module 6 links to <a href="/ai-cybersecurity/level-5/">agent and MCP security</a>. If you have not set up a model server before, read <a href="/ai-cybersecurity/level-1/">cybersecurity foundations</a> first.</p>
</section>"""
    return page(
        "Local AI and Open-Weight Models Academy | DigiTransact AI",
        "A free six-module course on running open-weight AI models on your own hardware, with a compatibility checker, cost calculator and deployment generator.",
        "/local-ai/",
        body,
        kicker="Local AI academy",
        h1="Your hardware. Your data. <em>Your model.</em>",
        lede="A practical course on running open-weight models on a laptop, a private server or institutional infrastructure, with three tools that answer the first three questions people actually ask.",
        ld='{"@context":"https://schema.org","@type":"Course","name":"Local AI and Open-Weight Models Academy","description":"Six-module course on deploying open-weight AI models locally, with hardware, cost and deployment tools.","url":"https://digitransact.net/local-ai/","inLanguage":"en-GB","isAccessibleForFree":true,"provider":{"@type":"Organization","name":"DigiTransact AI"}}',
        current="/local-ai/")


def module_page(i, m):
    lessons = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(m["lessons"], 1))
    nav = []
    if i > 0:
        pm = MODS[i - 1]
        nav.append(f'<a class="cy-btn" href="/local-ai/{pm["slug"]}/">← {esc(pm["title"])}</a>')
    if i + 1 < len(MODS):
        nm = MODS[i + 1]
        nav.append(f'<a class="cy-btn cy-btn-primary" href="/local-ai/{nm["slug"]}/">{esc(nm["title"])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", f"{len(m['lessons'])} lessons", "Read in order or jump to one"),
        ("clock", "About 20 minutes", "Short reads, one check each"),
        ("check-circle", "Self-checked", "Answers are in the text")])}
{lessons}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="/local-ai/">All modules</a></div>
</section>"""
    return page(
        f"{m['title']} | Local AI Academy | DigiTransact AI",
        m["summary"],
        f"/local-ai/{m['slug']}/",
        body,
        kicker=f"Module {i + 1} of {len(MODS)}",
        h1=m["title"],
        lede=m["summary"],
        current="/local-ai/")


def tools_page():
    sizes = "".join(f'<option value="{v}">{v}B</option>' for v in (3, 7, 8, 14, 32, 70, 120))
    body = f"""
<section class="cy-section">
<p class="cy-lede">Three tools, all running in this page. Nothing is uploaded and no key is needed. Every estimate is clearly labelled and every assumption can be edited.</p>

<div class="tool" id="hardware">
<p class="cy-kicker">Tool one</p><h3>Hardware compatibility checker</h3>
<p>Choose a model size and quantisation, then enter the memory you have. The estimate uses the standard rule of thumb: bytes per parameter for the quantisation, plus 25 per cent for context and runtime overhead.</p>
<form class="tool-form" data-hw-form>
  <div class="tool-field"><label for="hw-ram">System RAM (GB)</label>
    <select id="hw-ram" name="ram">{''.join(f'<option value="{v}"{" selected" if v == 16 else ""}>{v}</option>' for v in (4, 8, 16, 32, 64, 128))}</select></div>
  <div class="tool-field"><label for="hw-vram">GPU memory (GB, 0 for integrated)</label>
    <select id="hw-vram" name="vram">{''.join(f'<option value="{v}"{" selected" if v == 8 else ""}>{v}</option>' for v in (0, 4, 6, 8, 12, 16, 24, 48, 80))}</select></div>
  <div class="tool-field"><label for="hw-size">Model size</label>
    <select id="hw-size" name="size">{sizes}</select></div>
  <div class="tool-field"><label for="hw-quant">Quantisation</label>
    <select id="hw-quant" name="quant"><option value="0.55">4-bit (Q4)</option><option value="0.7" selected>5-bit (Q5)</option><option value="1.1">8-bit (Q8)</option></select></div>
  <div class="tool-field"><label for="hw-work">Workload</label>
    <select id="hw-work" name="work"><option value="chat">Live chat</option><option value="docs">Long documents</option><option value="code">Coding assistant</option><option value="batch">Batch overnight</option></select></div>
</form>
<div class="tool-out" data-hw-out aria-live="polite"><p class="cy-small">Change a value to see the estimate.</p></div>
</div>

<div class="tool" id="cost">
<p class="cy-kicker">Tool two</p><h3>Local AI cost calculator</h3>
<p>Compare a hosted API bill with the running cost of your own server. Defaults are example values, not live prices. Edit the exchange rate and tariff to match your own bill.</p>
<form class="tool-form" data-cost-form>
  <div class="tool-field"><label for="c-tokens">Tokens per month (millions)</label><input id="c-tokens" name="tokens" type="number" min="0.1" step="0.1" value="20"></div>
  <div class="tool-field"><label for="c-price">Hosted price per million tokens (USD)</label><input id="c-price" name="price" type="number" min="0" step="0.05" value="0.60"></div>
  <div class="tool-field"><label for="c-hw">Hardware cost (USD)</label><input id="c-hw" name="hw" type="number" min="0" step="100" value="2500"></div>
  <div class="tool-field"><label for="c-watts">Server draw (watts)</label><input id="c-watts" name="watts" type="number" min="10" step="10" value="250"></div>
  <div class="tool-field"><label for="c-hours">Hours per day</label><input id="c-hours" name="hours" type="number" min="0" max="24" step="1" value="8"></div>
  <div class="tool-field"><label for="c-days">Days per month</label><input id="c-days" name="days" type="number" min="1" max="31" step="1" value="26"></div>
  <div class="tool-field"><label for="c-tariff">Electricity tariff per kWh (local currency)</label><input id="c-tariff" name="tariff" type="number" min="0" step="0.1" value="1.60"></div>
  <div class="tool-field"><label for="c-currency">Currency</label>
    <select id="c-currency" name="currency"><option value="GHS" selected>Ghana cedi</option><option value="NGN">Nigerian naira</option><option value="KES">Kenyan shilling</option><option value="GBP">Pound sterling</option><option value="USD">US dollar</option></select></div>
  <div class="tool-field"><label for="c-fx">Local units per US dollar</label><input id="c-fx" name="fx" type="number" min="0.1" step="0.01" value="12.5"></div>
  <div class="tool-field"><label for="c-years">Years before replacement</label><input id="c-years" name="years" type="number" min="1" max="10" step="1" value="3"></div>
  <div class="tool-field"><label for="c-maint">Annual maintenance (per cent of hardware)</label><input id="c-maint" name="maint" type="number" min="0" max="50" step="1" value="5"></div>
</form>
<div class="tool-out" data-cost-out aria-live="polite"><p class="cy-small">Change a value to see the comparison.</p></div>
</div>

<div class="tool" id="config">
<p class="cy-kicker">Tool three</p><h3>Deployment configuration generator</h3>
<p>Produces a starting configuration. Commands follow the official documentation for Ollama, Open WebUI, llama.cpp and vLLM. Check the version you install before copying.</p>
<form class="tool-form" data-cfg-form>
  <div class="tool-field"><label for="k-os">Operating system</label>
    <select id="k-os" name="os"><option value="windows">Windows</option><option value="macos">macOS</option><option value="linux" selected>Linux</option></select></div>
  <div class="tool-field"><label for="k-runtime">Runtime</label>
    <select id="k-runtime" name="runtime"><option value="ollama" selected>Ollama</option><option value="docker-ollama">Ollama in Docker</option><option value="openwebui">Open WebUI</option><option value="llamacpp">llama.cpp</option><option value="vllm">vLLM</option><option value="lmstudio">LM Studio (desktop)</option></select></div>
  <div class="tool-field"><label for="k-model">Model tag</label><input id="k-model" name="model" value="llama3.2" spellcheck="false"></div>
  <div class="tool-field"><label for="k-port">Port</label><input id="k-port" name="port" type="number" min="1024" max="65535" value="11434"></div>
</form>
<div class="tool-out" data-cfg-out aria-live="polite"><p class="cy-small">Choose a runtime to see instructions.</p></div>
</div>
{callout("Before you open a port",
         "Bind services to 127.0.0.1 while testing. Put authentication and TLS in front of anything staff can reach. Disable telemetry you do not need, and keep model files on a backed-up volume.")}
</section>"""
    return page(
        "Local AI tools: hardware, cost and deployment | DigiTransact AI",
        "Check whether a model fits your hardware, compare local and hosted costs in five currencies, and generate deployment commands for Ollama, Docker, Open WebUI, llama.cpp and vLLM.",
        TOOLS_URL,
        body,
        kicker="Local AI academy",
        h1="Three tools before you buy a GPU",
        lede="Hardware fit, total cost of ownership and a working configuration, calculated in the page.",
        scripts=["/local-ai/tools.js"],
        current="/local-ai/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for i, m in enumerate(MODS):
        d = OUT / m["slug"]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(module_page(i, m), encoding="utf8")
    (OUT / "tools").mkdir(exist_ok=True)
    (OUT / "tools" / "index.html").write_text(tools_page(), encoding="utf8")
    print("local-ai", 1 + len(MODS) + 1, "pages")


if __name__ == "__main__":
    build()

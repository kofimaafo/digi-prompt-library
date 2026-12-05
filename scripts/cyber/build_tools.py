"""Build the tools academy page from tools.py."""
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
from tools import TOOLS, VERIFIED  # noqa: E402

OUT = ROOT / "ai-cybersecurity" / "tools" / "index.html"
CATS = []
for t in TOOLS:
    if t["cat"] not in CATS:
        CATS.append(t["cat"])


def card(i, t):
    pid = f"tp-{i}"
    caps = "".join(f"<li>{escape(c)}</li>" for c in t["caps"])
    defends = "".join(f"<li>{escape(d)}</li>" for d in t["defensive"])
    return f"""<details class="pr-card" data-cat="{escape(t['cat'])}">
<summary><span class="pr-cat">{escape(t['cat'])}</span><strong>{escape(t['name'])}</strong><span class="pr-level">{escape(t['licence'])}</span></summary>
<div class="pr-body">
<p class="pr-purpose">{escape(t['overview'])}</p>
<h3>Main capabilities</h3>
<ul class="cy-shelf">{caps}</ul>
<h3>Defensive use cases</h3>
<ul class="cy-shelf">{defends}</ul>
<h3>Setup</h3>
<p>{escape(t['setup'])}</p>
<h3>Practical exercise</h3>
<p>{escape(t['exercise'])}</p>
<h3>Sample prompt</h3>
<pre class="pr-prompt"><code id="{pid}">{escape(t['prompt'])}</code></pre>
<div class="pr-actions"><button type="button" data-copy="{pid}">Copy prompt</button></div>
<h3>Known limitations</h3>
<p>{escape(t['limit'])}</p>
<p class="pr-tools"><a href="{escape(t['product'])}" rel="noopener">Product page</a> · <a href="{escape(t['docs'])}" rel="noopener">Official documentation</a> · <a href="{escape(t['video'])}" rel="noopener">Video search</a></p>
<p class="cy-note">Description and links checked {VERIFIED}. Features and pricing change, so confirm on the official page before you commit.</p>
</div>
</details>"""


def main():
    cards = "\n".join(card(i, t) for i, t in enumerate(TOOLS, 1))
    chips = "".join(f'<button type="button" class="cy-chip" data-cat-filter="{escape(c)}" aria-pressed="false">{escape(c)}</button>' for c in CATS)
    total = len(TOOLS)
    strip = f"""<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m12 2 9 5-9 5-9-5 9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/></svg><div><b>{total} tools</b><span>Across {len(CATS)} categories.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg><div><b>Defensive only</b><span>No attack tooling or exploits.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Official sources</b><span>Every link points to the vendor or project.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg><div><b>Dated</b><span>Checked {VERIFIED}.</span></div></li>
</ul>"""
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Tools</span></nav>
<p class="vc-kicker">Tools academy</p>
<h1>Cybersecurity tools, in plain English</h1>
<p class="cy-deck">What each tool is for, how it is set up, what to try first and where it stops helping. Written for defenders, with links to the official documentation rather than copies of it.</p>
{strip}
<div class="cy-sim" role="note"><p><strong>Before you install anything.</strong> Test in an isolated lab. Only scan or test systems you own or have written permission to test. Free tiers, licences and product names change, so check the vendor page on the day you decide.</p></div>
<section class="cy-lab" aria-labelledby="filter-heading">
  <h2 id="filter-heading">Find a tool</h2>
  <label for="tl-search">Search by name or purpose</label>
  <input type="search" id="tl-search" placeholder="SIEM, logs, prompt injection, network" autocomplete="off">
  <p class="cy-note">Category</p>
  <div class="cy-chips" id="cat-chips"><button type="button" class="cy-chip" data-cat-filter="all" aria-pressed="true">All</button>{chips}</div>
  <p class="cy-note"><strong id="tl-count">{total}</strong> tools shown. <button type="button" id="tl-clear" class="cy-chip">Clear filters</button></p>
</section>
<section class="pr-list" id="tl-list" aria-label="Tools">
{cards}
</section>
<p class="cy-note" id="tl-empty" hidden>No tool matches those filters.</p>
<section class="cy-section">
  <h2>How to choose</h2>
  <ol class="cy-shelf">
    <li>Start from the question you need answered, not from the tool. Detection, evidence and response need different things.</li>
    <li>Prefer the tool your team can operate on a quiet Friday. An unread console is worse than no console.</li>
    <li>Run a two-week trial with a success measure agreed in advance, then decide.</li>
    <li>Check data handling before sending logs, samples or prompts to any hosted service.</li>
  </ol>
  <p class="cy-note">Related lessons: <a href="/ai-cybersecurity/level-6/#siem">SIEM</a>, <a href="/ai-cybersecurity/level-4/#ai-application-security-testing">testing AI applications</a> and <a href="/ai-cybersecurity/level-2/#ai-limitations-false-positives">false positives</a>.</p>
</section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Cybersecurity tools academy",'
              f'"description":"{total} defensive security tools with setup, exercises, limitations and official links.",'
              f'"url":"{BASE}/ai-cybersecurity/tools/","inLanguage":"en-GB","isAccessibleForFree":true}}')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = page("/ai-cybersecurity/tools/", "Cybersecurity tools academy | Cybersecurity Academy",
                f"{total} defensive security and AI security tools explained: purpose, setup, exercise, limitations, official documentation and a checked date.",
                main, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/tools/tools.js"])
    OUT.write_text(html, encoding="utf8", newline="\n")
    print(f"{OUT.relative_to(ROOT)} {len(html):,} bytes, {total} tools, {len(CATS)} categories")


if __name__ == "__main__":
    main()

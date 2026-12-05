"""Build the cybersecurity prompt library page from prompts_a.py and prompts_b.py.

Run from the repository root: python scripts/cyber/build_prompts.py
"""
import re
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
import prompts_a, prompts_b, prompts_c, prompts_d  # noqa: E402

PROMPTS = prompts_a.PROMPTS + prompts_b.PROMPTS + prompts_c.PROMPTS + prompts_d.PROMPTS
CATEGORIES = prompts_a.CATEGORIES + prompts_b.CATEGORIES + prompts_c.CATEGORIES + prompts_d.CATEGORIES
PROMPTS.sort(key=lambda p: CATEGORIES.index(p["cat"]))
OUT = ROOT / "ai-cybersecurity" / "prompts" / "index.html"
VAR = re.compile(r"\{\{([a-z_]+)\}\}")


def highlight(text):
    """Escape text and mark template variables, keeping the braces in the text."""
    parts, last = [], 0
    for m in VAR.finditer(text):
        parts.append(escape(text[last:m.start()]))
        parts.append(f'<mark class="pr-var">{escape(m.group(0))}</mark>')
        last = m.end()
    parts.append(escape(text[last:]))
    return "".join(parts)


def card(i, p):
    pid = f"pr-{i}"
    vars_attr = "|".join(p["vars"])
    follow = " · ".join(p["follow"])
    return f"""<details class="pr-card" data-cat="{escape(p['cat'])}" data-level="{p['level']}">
<summary><span class="pr-cat">{escape(p['cat'])}</span><strong>{escape(p['t'])}</strong><span class="pr-level">{p['level']}</span></summary>
<div class="pr-body">
<p class="pr-purpose">{escape(p['purpose'])}</p>
<p class="pr-tools"><b>Tools</b> {escape(', '.join(p['tools']))} · <b>Variables</b> {escape(', '.join(p['vars']))}</p>
<h3>Prompt</h3>
<pre class="pr-prompt"><code id="{pid}">{highlight(p['prompt'])}</code></pre>
<div class="pr-actions">
<button type="button" data-copy="{pid}">Copy prompt</button>
<button type="button" data-customise="{pid}" data-vars="{vars_attr}">Customise</button>
</div>
<div class="pr-custom" hidden></div>
<dl class="pr-fields">
<dt>Sample input</dt><dd>{escape(p['sample'])}</dd>
<dt>Expected output</dt><dd>{escape(p['output'])}</dd>
<dt>Worked example</dt><dd>{escape(p['example'])}</dd>
<dt>Follow-up prompts</dt><dd>{escape(follow)}</dd>
<dt>Limitations</dt><dd>{escape(p['limit'])}</dd>
</dl>
</div>
</details>"""


def main():
    cards = "\n".join(card(i, p) for i, p in enumerate(PROMPTS, 1))
    chips = "".join(f'<button type="button" class="cy-chip" data-cat-filter="{escape(c)}" aria-pressed="false">{escape(c)}</button>' for c in CATEGORIES)
    total = len(PROMPTS)
    strip = f"""<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>{total} prompts</b><span>Across {len(CATEGORIES)} categories.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m12 2 9 5-9 5-9-5 9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/></svg><div><b>Copy ready</b><span>Every prompt works as written.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg><div><b>Edit variables</b><span>Fill the blanks, then copy.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg><div><b>Defensive use</b><span>Written for authorised work only.</span></div></li>
</ul>"""
    main_html = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Prompt library</span></nav>
<p class="vc-kicker">Prompt library</p>
<h1>Cybersecurity prompt library</h1>
<p class="cy-deck">Reusable prompts for defensive security work. Each one states its purpose, the variables to fill, a sample input, the expected output, a worked example and the limits of asking a model at all.</p>
{strip}
<div class="cy-sim" role="note"><p><strong>Authorised use only.</strong> These prompts support defensive work, risk assessment and documentation. They do not contain attack code. Check facts, law and vendor details before acting on any output.</p></div>
<section class="cy-lab" aria-labelledby="filter-heading">
  <h2 id="filter-heading">Find a prompt</h2>
  <label for="pr-search">Search titles and text</label>
  <input type="search" id="pr-search" placeholder="phishing, incident, injection, vendor" autocomplete="off">
  <div class="pr-filters">
    <div>
      <p class="cy-note">Category</p>
      <div class="cy-chips" id="cat-chips"><button type="button" class="cy-chip" data-cat-filter="all" aria-pressed="true">All</button>{chips}</div>
    </div>
    <div>
      <label for="level-filter">Difficulty</label>
      <select id="level-filter"><option value="all">All levels</option><option>Beginner</option><option>Intermediate</option><option>Advanced</option></select>
    </div>
  </div>
  <p class="cy-note"><strong id="pr-count">{total}</strong> prompts shown. <button type="button" id="pr-clear" class="cy-chip">Clear filters</button></p>
</section>
<section class="pr-list" id="pr-list" aria-label="Prompts">
{cards}
</section>
<p class="cy-note" id="pr-empty" hidden>No prompt matches those filters. Clear them and try again.</p>
<section class="cy-section">
  <h2>How to use a prompt</h2>
  <ol class="cy-shelf">
    <li>Choose a prompt and read the limitations first. They tell you what the model cannot know.</li>
    <li>Press Customise, fill the variables with your own facts, and read the preview.</li>
    <li>Copy the filled prompt into your assistant. Keep the output as a draft, never as a finding.</li>
    <li>Check names, numbers and law against primary sources before you send anything onward.</li>
  </ol>
  <p class="cy-note">Prefer shortcut style? See the <a href="/ai-cybersecurity/commands/">command templates</a>.</p>
  <p class="cy-note">Related lessons: <a href="/ai-cybersecurity/level-4/#direct-prompt-injection">prompt injection</a>, <a href="/ai-cybersecurity/level-7/#ai-security-policies">AI security policy</a> and <a href="/ai-cybersecurity/level-6/#incident-detection-triage">triage</a>.</p>
</section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Cybersecurity prompt library",'
              f'"description":"{total} reusable defensive security prompts with variables, examples and limitations.",'
              f'"url":"{BASE}/ai-cybersecurity/prompts/","inLanguage":"en-GB","isAccessibleForFree":true}}')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = page("/ai-cybersecurity/prompts/", "Cybersecurity prompt library | Cybersecurity Academy",
                f"{total} reusable cybersecurity prompts with purpose, variables, sample input, expected output, worked example and limitations. Copy or customise each one.",
                main_html, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/prompts/prompts.js"])
    OUT.write_text(html, encoding="utf8", newline="\n")
    print(f"{OUT.relative_to(ROOT)} {len(html):,} bytes, {total} prompts, {len(CATEGORIES)} categories")


if __name__ == "__main__":
    main()

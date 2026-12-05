"""Build the command shortcuts page from commands.py."""
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
from commands import COMMANDS  # noqa: E402

OUT = ROOT / "ai-cybersecurity" / "commands" / "index.html"


def card(c):
    return f"""<article class="pol-card cmd-card">
<h3><code>{escape(c['cmd'])}</code> {escape(c['title'])}</h3>
<p class="cy-note">{escape(c['use'])}</p>
<p class="pr-tools"><b>Variables</b> {escape(c['vars'])}</p>
<textarea rows="7" aria-label="{escape(c['cmd'])} template">{escape(c['text'])}</textarea>
<div class="cy-actions"><button type="button" class="cy-btn" data-copy-command>Copy template</button></div>
</article>"""


def main():
    cards = "\n".join(card(c) for c in COMMANDS)
    main_html = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Commands</span></nav>
<p class="vc-kicker">Command shortcuts</p>
<h1>Reusable command templates</h1>
<p class="cy-deck">Fifteen shortcuts that turn a short instruction into a structured prompt. They are editable templates you paste into an assistant, not built-in commands in any product.</p>
<div class="cy-sim" role="note"><p><strong>These are not native commands.</strong> No product will recognise <code>/CYBER-AUDIT</code> on its own. Copy the template, fill the variables, and send it as a normal message.</p></div>
<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m4 17 6-6-6-6"/><path d="M12 19h8"/></svg><div><b>{len(COMMANDS)} shortcuts</b><span>Each with variables and a clear output.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg><div><b>Edit before use</b><span>Change the template in the box.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Defensive focus</b><span>Assessment and documentation tasks.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg><div><b>Check the output</b><span>Drafts, not decisions.</span></div></li>
</ul>
<section class="cmd-grid" aria-label="Command templates">
{cards}
</section>
<section class="cy-section">
  <h2>Using a shortcut well</h2>
  <ol class="cy-shelf">
    <li>Replace every variable. A template with placeholders still in it produces generic advice.</li>
    <li>Add your constraints, such as sector, regulator or size, because the same control differs by context.</li>
    <li>Ask for a table when you need to compare, and for prose when you need to persuade.</li>
    <li>Check facts, law and figures before the output leaves your desk.</li>
  </ol>
  <p class="cy-note">More prompts by category: <a href="/ai-cybersecurity/prompts/">the prompt library</a>.</p>
</section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Cybersecurity command shortcuts",'
              f'"url":"{BASE}/ai-cybersecurity/commands/","inLanguage":"en-GB",'
              f'"description":"{len(COMMANDS)} editable command templates for defensive security work."}}')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = page("/ai-cybersecurity/commands/", "Cybersecurity command shortcuts | Cybersecurity Academy",
                "Fifteen editable command templates for audits, threat checks, injection reviews, incident response, compliance and recovery.",
                main_html, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/commands/commands.js"])
    OUT.write_text(html, encoding="utf8", newline="\n")
    print(f"{OUT.relative_to(ROOT)} {len(html):,} bytes, {len(COMMANDS)} commands")


if __name__ == "__main__":
    main()

"""Build the searchable glossary from glossary_a..e.py."""
import re
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
import glossary_a, glossary_b, glossary_c, glossary_d, glossary_e  # noqa: E402

OUT = ROOT / "ai-cybersecurity" / "glossary" / "index.html"
LEVEL_NAMES = {
    "level-1": "Level 1, Foundations", "level-2": "Level 2, AI in defence",
    "level-3": "Level 3, AI-enabled threats", "level-4": "Level 4, LLM security",
    "level-5": "Level 5, Agent and MCP security", "level-6": "Level 6, Security operations",
    "level-7": "Level 7, Governance",
}


def all_terms():
    seen, out = set(), []
    for mod in (glossary_a, glossary_b, glossary_c, glossary_d, glossary_e):
        for t in mod.TERMS:
            if t[0].lower() in seen:
                continue
            seen.add(t[0].lower())
            out.append(t)
    return sorted(out, key=lambda t: t[0].lower())


def valid_link(path):
    """Return the path if the level page and anchor exist, otherwise the level page."""
    m = re.match(r"^(/ai-cybersecurity/(level-\d)/)(?:#(.+))?$", path)
    if not m:
        return "/ai-cybersecurity/", ""
    base, level, anchor = m.group(1), m.group(2), m.group(3)
    file = ROOT / base.strip("/") / "index.html"
    if not file.exists():
        return "/ai-cybersecurity/", ""
    if anchor and f'id="{anchor}"' not in file.read_text(encoding="utf8"):
        print(f"WARN missing anchor {anchor} in {base}")
        return base, ""
    return base, LEVEL_NAMES.get(level, "Lesson")


def card(t):
    term, simple, tech, example, related, lesson, prompt = t
    href, label = valid_link(lesson)
    letter = term[0].upper()
    rel = " · ".join(escape(r) for r in related.split(";"))
    return f"""<article class="gl-card" data-letter="{letter}">
<h3 id="{escape(term.lower().replace(' ', '-'))}">{escape(term)}</h3>
<p class="gl-simple">{escape(simple)}</p>
<p class="gl-tech">{escape(tech)}</p>
<p class="gl-example"><b>Example</b> {escape(example)}</p>
<p class="gl-links"><span class="cy-note">Related: {rel}</span><br>
<a href="{href}">{escape(label)}</a> · <a href="/ai-cybersecurity/prompts/?q={escape(prompt, quote=True)}">Prompts: {escape(prompt)}</a></p>
</article>"""


def main():
    terms = all_terms()
    letters = sorted({t[0][0].upper() for t in terms})
    nav = "".join(f'<button type="button" class="gl-letter" data-letter="{l}" aria-pressed="false">{l}</button>' for l in letters)
    cards = "\n".join(card(t) for t in terms)
    strip = f"""<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg><div><b>{len(terms)} terms</b><span>Each with a plain and a technical definition.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m21 21-4.3-4.3"/><circle cx="11" cy="11" r="8"/></svg><div><b>Search as you type</b><span>Definitions, not just titles.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg><div><b>Linked to lessons</b><span>Every term points to teaching.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Linked to prompts</b><span>Apply the term at work.</span></div></li>
</ul>"""
    main_html = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Glossary</span></nav>
<p class="vc-kicker">Glossary</p>
<h1>Cybersecurity words, explained twice</h1>
<p class="cy-deck">A plain definition for the meeting, a technical definition for the work, and an example for both. Every term links to the lesson that teaches it and the prompts that use it.</p>
{strip}
<section class="cy-lab" aria-labelledby="find-heading">
  <h2 id="find-heading">Find a term</h2>
  <label for="gl-search">Search</label>
  <input type="search" id="gl-search" placeholder="ransomware, injection, retention" autocomplete="off">
  <p class="cy-note">Jump to a letter</p>
  <div class="gl-alphabet" role="group" aria-label="Filter by first letter">
    <button type="button" class="gl-letter" data-letter="all" aria-pressed="true">All</button>{nav}
  </div>
  <p class="cy-note"><strong id="gl-count">{len(terms)}</strong> terms shown.</p>
</section>
<section class="gl-grid" id="gl-list" aria-label="Definitions">
{cards}
</section>
<p class="cy-note" id="gl-empty" hidden>No term matches. Try a shorter word.</p>
<section class="cy-section">
  <h2>How to use it</h2>
  <p class="cy-lede">Use the plain definition when explaining a risk to colleagues, and the technical definition when writing a control or a test. The example shows what it looks like in a small organisation. If a term you need is missing, the lessons in the relevant level go deeper.</p>
</section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"DefinedTermSet","name":"Cybersecurity glossary",'
              f'"url":"{BASE}/ai-cybersecurity/glossary/","inLanguage":"en-GB",'
              f'"hasDefinedTerm":[' + ",".join(
                  '{"@type":"DefinedTerm","name":"' + escape(t[0]) + '","description":"' + escape(t[1], quote=True) + '"}'
                  for t in terms[:40]) + "]}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = page("/ai-cybersecurity/glossary/", "Cybersecurity glossary | Cybersecurity Academy",
                f"{len(terms)} cybersecurity and AI security terms, each with a plain definition, a technical definition, an example, related concepts, a lesson and prompts.",
                main_html, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/glossary/glossary.js"])
    OUT.write_text(html, encoding="utf8", newline="\n")
    print(f"{OUT.relative_to(ROOT)} {len(html):,} bytes, {len(terms)} terms")


if __name__ == "__main__":
    main()

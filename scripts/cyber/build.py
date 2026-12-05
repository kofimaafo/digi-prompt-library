"""Generate the DigiTransact AI Cybersecurity Academy pages.

Run from the repository root: python scripts/cyber/build.py
Writes ai-cybersecurity/index.html and ai-cybersecurity/level-1..7/index.html.
Content lives in content_l1..l7.py so lessons can be edited without touching layout.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))

from shell import BASE, icon, page  # noqa: E402
import content_l1, content_l2, content_l3, content_l4, content_l5, content_l6, content_l7  # noqa: E402

LEVELS = [m.LEVEL for m in (content_l1, content_l2, content_l3, content_l4, content_l5, content_l6, content_l7)]
OUT = ROOT / "ai-cybersecurity"


def wire_neighbours():
    for i, level in enumerate(LEVELS):
        level["prev"] = (LEVELS[i - 1]["short"], LEVELS[i - 1]["path"]) if i else None
        level["next"] = (LEVELS[i + 1]["short"], LEVELS[i + 1]["path"]) if i + 1 < len(LEVELS) else None


def hub():
    total = sum(len(l["lessons"]) for l in LEVELS)
    steps = "".join(
        f'<li><a class="cy-step" href="{l["path"]}"><span class="cy-num" aria-hidden="true">{i + 1}</span>'
        f'<span><strong>{l["title"]}</strong><small>{len(l["lessons"])} lessons · {l["hours"]} suggested hours</small></span>'
        f'<span class="cy-arrow" aria-hidden="true">→</span></a></li>'
        for i, l in enumerate(LEVELS)
    )
    strip = "".join(
        f'<li>{icon(s["icon"])}<div><b>{s["title"]}</b><span>{s["text"]}</span></div></li>'
        for s in [
            {"icon": "shield-check", "title": "Seven levels", "text": f"{total} short lessons, from foundations to governance."},
            {"icon": "terminal", "title": "Hands-on labs", "text": "Synthetic data, safe to explore."},
            {"icon": "layers", "title": "Plain English", "text": "Written for beginners first."},
            {"icon": "file", "title": "Free to use", "text": "No registration. Progress stays in your browser."},
        ]
    )
    jsonld = (
        '{"@context":"https://schema.org","@type":"Course",'
        '"name":"DigiTransact AI Cybersecurity Academy",'
        '"description":"Seven-level cybersecurity and AI security course with practical labs, synthetic data and local progress tracking.",'
        f'"url":"{BASE}/ai-cybersecurity/","inLanguage":"en-GB","isAccessibleForFree":true,'
        '"provider":{"@type":"Organization","name":"DigiTransact AI"},'
        '"hasPart":[' + ",".join(
            f'{{"@type":"CourseInstance","name":"{l["short"]}","url":"{BASE}{l["path"]}"}}' for l in LEVELS
        ) + "]}" 
    )
    main = f"""<section class="cy-hero">
<p class="vc-kicker">DigiTransact AI Cybersecurity Academy</p>
<h1>Learn AI. Secure AI. Defend your organisation.</h1>
<p class="cy-deck">A free, seven-level course in cybersecurity and AI security. Short lessons, plain English, and practical labs built on synthetic data. Nothing here targets a real system.</p>
<div class="cy-actions">
  <a class="cy-btn cy-btn-primary" href="/ai-cybersecurity/level-1/">Start with Level 1 {icon('arrow')}</a>
  <a class="cy-btn" href="/ai-cybersecurity/lab/prompt-injection/">Try the injection lab</a>
</div>
</section>
<ul class="cy-strip" data-reveal>{strip}</ul>
<section class="cy-section" id="levels" data-reveal>
<h2>The route</h2>
<p class="cy-lede">Work in order, or jump to the level you need. Each level opens with its own summary strip, and every lesson has a short check you can answer in a minute. Suggested study time is 85 hours across the seven levels, including the practical exercises.</p>
<ul class="cy-flow" aria-label="How the academy works"><li>Learn</li><li>Practise</li><li>Check yourself</li><li>Apply at work</li></ul>
<div class="cy-progress">
  <div class="cy-bar-outer"><div class="cy-bar-in" data-progress-bar="{total}"></div></div>
  <p><span data-progress-count>0</span> of {total} lessons marked done. Progress stays in this browser.</p>
</div>
<ol class="cy-map">{steps}</ol>
</section>
<section class="cy-section" id="practice" data-reveal>
<h2>Practise</h2>
<p class="cy-lede">Labs use fictional organisations and synthetic events. You cannot point them at a real system, and they send nothing to a third party.</p>
<ul class="cy-grid">
  <li><a class="cy-card" href="/ai-cybersecurity/soc/">{icon("radar")}<span class="cy-tag">Lab</span><strong>Virtual Security Operations Centre</strong><span>Investigate simulated threats, monitor devices and respond to security incidents.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/lab/prompt-injection/">{icon("terminal")}<span class="cy-tag">Lab</span><strong>Prompt Injection Defence Lab</strong><span>Test AI security controls and learn how to protect applications from malicious instructions.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/network/">{icon("network")}<span class="cy-tag">Lab</span><strong>Network Security Simulator</strong><span>Configure firewalls, observe synthetic traffic and apply defensive policies.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/agent-security/">{icon("key")}<span class="cy-tag">Lab</span><strong>AI Agent Security Playground</strong><span>Configure agent permissions, restrict tool access and understand the risks of autonomous agents.</span></a></li>
  <li class="cy-card-wide"><a class="cy-card" href="/ai-cybersecurity/practice/">{icon("users")}<span class="cy-tag">Practice</span><strong>Four short exercises</strong><span>Spot phishing, test a passphrase, verify against a deepfake and classify data.</span></a></li>
</ul>
</section>
<section class="cy-section" id="library" data-reveal>
<h2>Use it at work</h2>
<p class="cy-lede">Take the material into a real task: draft a policy, assess a vendor, prepare a board paper or run a triage.</p>
<ul class="cy-grid">
  <li><a class="cy-card" href="/ai-cybersecurity/prompts/">{icon("file")}<span class="cy-tag">Library</span><strong>Cybersecurity prompt library</strong><span>200 defensive prompts with variables, worked examples and limitations. Copy or customise each one.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/tools/">{icon("terminal")}<span class="cy-tag">Reference</span><strong>Tools academy</strong><span>23 security and AI security tools with setup, exercises and limitations.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/assessment/">{icon("check")}<span class="cy-tag">Assessment</span><strong>Assessment centre</strong><span>Nine self-assessments with a score, priority actions and a printable 30-day plan.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/glossary/">{icon("file")}<span class="cy-tag">Reference</span><strong>Glossary</strong><span>250 terms, each with a plain and a technical definition.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/policy/">{icon("lock")}<span class="cy-tag">Tool</span><strong>Policy generator</strong><span>Twelve editable draft policies, labelled for review.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/projects/">{icon("layers")}<span class="cy-tag">Practice</span><strong>Guided projects</strong><span>Eighteen builds across three tiers, with data, tests and criteria.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/videos/">{icon("radar")}<span class="cy-tag">Watch</span><strong>Video hub</strong><span>Twenty-one topics matched to the levels.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/certificates/">{icon("check")}<span class="cy-tag">Progress</span><strong>Certificates</strong><span>Five local tracks unlocked by lessons and scores.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/level-7/#frameworks">{icon("layers")}<span class="cy-tag">Reference</span><strong>Frameworks in plain English</strong><span>NIST, OWASP, MITRE, ISO and Ghanaian law, each linked to its primary source.</span></a></li>
</ul>
</section>
<section class="cy-section" id="standards" data-reveal>
<h2>Standards behind the material</h2>
<p class="cy-lede">The course follows widely used public guidance. Level 7 summarises each framework and links to the primary source.</p>
<ul class="cy-grid">
  <li><a class="cy-card" href="https://genai.owasp.org/llm-top-10/" rel="noopener">{icon("shield")}<strong>OWASP Top 10 for LLM applications</strong><span>Used for Level 4.</span></a></li>
  <li><a class="cy-card" href="https://www.nist.gov/cyberframework" rel="noopener">{icon("network")}<strong>NIST Cybersecurity Framework</strong><span>Used for Level 6.</span></a></li>
  <li><a class="cy-card" href="https://atlas.mitre.org/" rel="noopener">{icon("radar")}<strong>MITRE ATLAS</strong><span>Used for AI threat behaviour.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/assessment/">{icon("check")}<span class="cy-tag">Assessment</span><strong>Assessment centre</strong><span>Nine self-assessments with a score, priority actions and a printable 30-day plan.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/glossary/">{icon("file")}<span class="cy-tag">Reference</span><strong>Glossary</strong><span>250 terms, each with a plain and a technical definition.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/policy/">{icon("lock")}<span class="cy-tag">Tool</span><strong>Policy generator</strong><span>Twelve editable draft policies, labelled for review.</span></a></li>
  <li><a class="cy-card" href="/ai-cybersecurity/level-7/#frameworks">{icon("file")}<strong>All nine frameworks</strong><span>Plain-English summaries in Level 7.</span></a></li>
</ul>
</section>
<section class="cy-section" data-reveal>
<h2>Who this is for</h2>
<p class="cy-lede">Beginners, IT staff, developers, business owners, students and security practitioners. Start at Level 1 if the vocabulary is new. If you already work in IT, take the Level 1 checks first, then move to Level 4.</p>
</section>"""
    return page("/ai-cybersecurity/", "AI Cybersecurity Academy | DigiTransact AI", "A free seven-level cybersecurity and AI security course with short lessons, practical labs, synthetic data and local progress. Learn AI. Secure AI.", main, active="/ai-cybersecurity/", jsonld=jsonld)


def write(rel, text):
    target = OUT / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf8", newline="\n")
    return target


def main():
    from shell import level_page
    wire_neighbours()
    written = [write("index.html", hub())]
    for level in LEVELS:
        written.append(write(f'{level["id"]}/index.html', level_page(level)))
    total = sum(len(l["lessons"]) for l in LEVELS)
    for path in written:
        print(f"{path.relative_to(ROOT)} {path.stat().st_size:,} bytes")
    print(f"{len(LEVELS)} levels, {total} lessons")


if __name__ == "__main__":
    main()

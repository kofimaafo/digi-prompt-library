from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "education"
OUT.mkdir(exist_ok=True)

AREAS = [
    ("/local-ai/", "cpu", "Course and tools", "Local AI and open-weight models",
     "Six modules on running models on your own hardware, plus a compatibility checker, cost calculator and deployment generator."),
    ("/country-packs/", "globe", "Localisation", "Country learning packs",
     "Ghana, Nigeria, Kenya, the United Kingdom and the United States, with currency, tax, data, education and payment facts."),
    ("/micro-courses/", "phone", "Seven days each", "Micro-courses",
     "Twenty-five short professional courses built for a phone, each with seven days of lessons, prompts, assignments and checks."),
    ("/ai-cybersecurity/", "shield", "Existing", "AI Cybersecurity Academy",
     "Seven levels, 98 lessons and five labs. Unchanged by this release."),
    ("/vibe-coding/", "bot", "Existing", "Vibe Coding Academy",
     "The build-it track with the browser playground. Unchanged by this release."),
    ("/answers/learn-ai/", "compass", "Existing", "Learn AI answers",
     "Nine plain answers to the questions people ask before they start."),
]

STATUS = [
    ("Local AI and open-weight models academy", "Built", "6 modules, 26 lessons, 3 tools"),
    ("Country learning packs", "Built", "5 packs with official sources"),
    ("Seven-day micro-courses", "Built", "25 courses, seven days each, written in full"),
    ("Visual and video production academy", "Not started", "Next phase"),
    ("Voice, music and audio localisation academy", "Not started", "Next phase"),
    ("Industry paths: agribusiness, banking, supply chain, media, executive", "Not started", "Next phase"),
    ("MCP, RAG and AI evaluation academies", "Built", "3 academies, 12 modules, 3 tools"),
    ("Prompt library expansion (600 prompts)", "Not started", "Existing library remains at 200"),
    ("Visual and audio studios, portfolio, advisor", "Not started", "MCP, RAG and evaluation tools are built"),
    ("Learning path advisor, portfolio builder, certificate verification", "Not started", "Next phase"),
    ("Course administration and freshness engine", "Not started", "Needs a backend decision"),
    ("WhatsApp delivery", "Not started", "Needs approved templates and consent"),
]

body = f"""
<section class="cy-section">
{strip([("layers", "Three new areas", "Local AI, country packs and micro-courses"),
        ("check-circle", "40 new pages", "Every one generated from a data file"),
        ("lock", "No new backend", "Static pages and browser storage"),
        ("refresh", "Existing content intact", "Nothing was replaced or removed")])}
<p class="cy-lede">This is the first stage of the Education Centre expansion. It adds the areas that can be built well with static pages and client-side tools, and it says plainly what is not built yet.</p>
{cards(AREAS)}
</section>
<section class="cy-section" id="status">
<p class="cy-kicker">Status</p><h2>What is ready, and what is not</h2>
{table("Expansion status at " + REVIEWED_TEXT, ["Area", "Status", "Note"],
      [(esc(a), f'<b>{esc(b)}</b>', esc(c)) for a, b, c in STATUS],
      "The brief lists 28 sections. This release covers the three that stand alone as static education. The rest need backend work, media production or licensing decisions and are not pretending to be finished.")}
</section>
<section class="cy-section" id="next">
<p class="cy-kicker">Next</p><h2>What a second stage needs</h2>
<ul class="edu-points">
<li><b>Media academies.</b> Visual and audio courses need verified platform facts and example outputs, not screenshots of tools that change monthly.</li>
<li><b>Industry paths.</b> Each needs a subject specialist to review the sector content before it carries a professional label.</li>
<li><b>Visual and audio production.</b> These need verified platform facts and example outputs before they can be labelled as courses.</li>
<li><b>Administration.</b> Course states and a freshness register need a database and authentication. That is a platform decision, not a page.</li>
<li><b>WhatsApp delivery.</b> Needs an approved Business account, templates and a consent record before a single message is sent.</li>
</ul>
{callout("Nothing new is deployed without approval",
         "These pages are built and tested locally. Publishing is a separate decision, and the previous release stays live until you approve.")}
</section>"""

(OUT / "index.html").write_text(page(
    "Education Centre expansion | DigiTransact AI",
    "Local AI academy, five country learning packs and twenty-five seven-day micro-courses, with an honest status of what is built and what comes next.",
    "/education/", body, kicker="Education Centre",
    h1="A wider curriculum, <em>built in stages</em>",
    lede="Three new areas are ready to review: local AI deployment, country localisation and phone-first micro-courses. The rest of the brief is planned, not pretended.",
    current="/education/"), encoding="utf8")
print("education hub 1 page")

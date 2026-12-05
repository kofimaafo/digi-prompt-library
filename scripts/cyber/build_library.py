"""Build the projects, video hub and certificates pages."""
import sys
from html import escape
from pathlib import Path
from urllib.parse import quote_plus

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
from projects import PROJECTS  # noqa: E402
from videos import VIDEOS  # noqa: E402
from certificates import TRACKS  # noqa: E402

OUT = ROOT / "ai-cybersecurity"
LEVEL_PATH = {f"Level {i}": f"/ai-cybersecurity/level-{i}/" for i in range(1, 8)}


def write(path, text):
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf8", newline="\n")
    print(f"{target.relative_to(ROOT)} {len(text):,} bytes")
    return target


def projects_page():
    groups = []
    for tier in ("Beginner", "Intermediate", "Advanced"):
        items = [p for p in PROJECTS if p["level"] == tier]
        cards = []
        for p in items:
            steps = "".join(f"<li>{escape(s)}</li>" for s in p["steps"])
            prompts = "".join(f"<li>{escape(s)}</li>" for s in p["prompts"])
            tests = "".join(f"<li>{escape(s)}</li>" for s in p["tests"])
            crit = "".join(f"<li>{escape(s)}</li>" for s in p["criteria"])
            cards.append(f"""<details class="pr-card">
<summary><span class="pr-cat">{tier} · {escape(p['time'])}</span><strong>{escape(p['title'])}</strong></summary>
<div class="pr-body">
<p class="pr-purpose">{escape(p['goal'])}</p>
<h3>What you build</h3><p>{escape(p['build'])}</p>
<h3>Synthetic data</h3><p>{escape(p['data'])}</p>
<h3>Implementation steps</h3><ol class="cy-shelf">{steps}</ol>
<h3>Development prompts</h3><ul class="cy-shelf">{prompts}</ul>
<h3>Testing</h3><ul class="cy-shelf">{tests}</ul>
<h3>Assessment criteria</h3><ul class="cy-shelf">{crit}</ul>
</div></details>""")
        groups.append(f'<section class="cy-section"><h2>{tier}</h2><p class="cy-lede">{len(items)} projects.</p>{"".join(cards)}</section>')
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Projects</span></nav>
<p class="vc-kicker">Guided projects</p>
<h1>Build something you can defend</h1>
<p class="cy-deck">Eighteen projects across three tiers. Each one states what to build, the synthetic data to use, the steps, the prompts that help, how to test it and what good looks like.</p>
<div class="cy-sim" role="note"><p><strong>Use synthetic data and isolated environments.</strong> Do not point any project at a real system, real customer data or a network you do not own. Nothing here requires offensive tooling.</p></div>
<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m12 2 9 5-9 5-9-5 9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/></svg><div><b>{len(PROJECTS)} projects</b><span>Five beginner, six intermediate, seven advanced.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg><div><b>Synthetic only</b><span>Invented organisations and data.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Testable</b><span>Every project has pass criteria.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m4 17 6-6-6-6"/><path d="M12 19h8"/></svg><div><b>Prompt supported</b><span>Two development prompts each.</span></div></li>
</ul>
{''.join(groups)}"""
    jsonld = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Cybersecurity projects",'
              f'"url":"{BASE}/ai-cybersecurity/projects/","inLanguage":"en-GB","description":"{len(PROJECTS)} guided defensive security projects."}}')
    write("projects/index.html", page("/ai-cybersecurity/projects/", "Guided cybersecurity projects | Cybersecurity Academy",
                                      f"{len(PROJECTS)} guided projects across three tiers with objectives, synthetic datasets, steps, prompts, tests and criteria.",
                                      main, active="/ai-cybersecurity/", jsonld=jsonld))


def videos_page():
    sections = []
    for level in [f"Level {i}" for i in range(1, 8)]:
        items = [v for v in VIDEOS if v[0] == level]
        rows = "".join(
            f'<li><strong>{escape(topic)}</strong><p>{escape(why)}</p>'
            f'<a href="https://www.youtube.com/results?search_query={quote_plus(query)}" rel="noopener">Search: {escape(query)}</a></li>'
            for _, topic, why, query in items
        )
        sections.append(f'<section class="cy-section"><h2>{level}</h2><ul class="vid-list">{rows}</ul></section>')
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Video hub</span></nav>
<p class="vc-kicker">Video hub</p>
<h1>Video, chosen by question, not by title</h1>
<p class="cy-deck">Twenty-one topics matched to the seven levels. Each opens a YouTube search rather than claiming a specific video, so nothing here can go stale or be invented.</p>
<div class="cy-sim" role="note"><p><strong>Why searches, not links to single videos.</strong> Titles, durations and availability change, and channels move. A search shows you current results from real creators. Check who made the video and when before you rely on it, and prefer official project channels.</p></div>
<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="m22 8-6 4 6 4V8z"/><rect width="14" height="12" x="2" y="6" rx="2"/></svg><div><b>{len(VIDEOS)} topics</b><span>Three per level.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg><div><b>Search links</b><span>No fabricated titles.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/></svg><div><b>Checkable</b><span>Verify the channel and date.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Text alternative</b><span>Every topic links to a lesson.</span></div></li>
</ul>
{''.join(sections)}
<section class="cy-section"><h2>Use video well</h2>
<ol class="cy-shelf">
<li>Watch with the lesson open, so you can check claims against written material.</li>
<li>Prefer official project or vendor channels for installation steps.</li>
<li>Check the upload date. Tool interfaces change quickly.</li>
<li>Never copy commands from a video into production without reading them first.</li>
</ol>
<p class="cy-note">Prefer reading? Start with <a href="/ai-cybersecurity/level-1/">Level 1</a> or the <a href="/ai-cybersecurity/glossary/">glossary</a>.</p></section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"CollectionPage","name":"Cybersecurity video topics",'
              f'"url":"{BASE}/ai-cybersecurity/videos/","inLanguage":"en-GB"}}')
    write("videos/index.html", page("/ai-cybersecurity/videos/", "Video hub | Cybersecurity Academy",
                                    "Twenty-one cybersecurity video topics matched to the seven levels, linked as searches so no title or date is fabricated.",
                                    main, active="/ai-cybersecurity/", jsonld=jsonld))


def certificates_page():
    cards = []
    for t in TRACKS:
        cards.append(f"""<article class="cert-card" data-track="{t['id']}" data-level="{t['level']}" data-lessons="{t['lessons']}" data-assessment="{t['assessment']}">
<h2>{escape(t['title'])}</h2>
<p>{escape(t['statement'])}</p>
<ul class="cert-req">
<li>Lessons marked done: <b data-lessons-count>0 / {t['lessons']}</b></li>
<li>Assessment score: <b data-score>not taken</b> (needs 70 or more)</li>
</ul>
<p class="cert-status" data-status>Check your progress</p>
<div class="cy-actions">
<button type="button" class="cy-btn" data-cert-start disabled>Create certificate</button>
<a class="cy-btn" href="/ai-cybersecurity/{t['level']}/">Study</a>
<a class="cy-btn" href="/ai-cybersecurity/assessment/">Assess</a>
</div>
</article>""")
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Certificates</span></nav>
<p class="vc-kicker">Certificates</p>
<h1>Certificates of local completion</h1>
<p class="cy-deck">Five tracks, each unlocked by real progress in this browser: the lessons marked done and a passing assessment score. No account, no upload, no registry.</p>
<div class="cy-sim" role="note"><p><strong>What this is and is not.</strong> This is a self-paced record generated from your own progress. It is not accredited, not identity verified, not a professional certification and not registered anywhere. Clearing browser data removes the progress that unlocks it.</p></div>
<section class="cert-grid">{''.join(cards)}</section>
<section class="cy-lab" id="cert-issue" hidden aria-labelledby="issue-heading">
  <h2 id="issue-heading">Create your certificate</h2>
  <p class="cy-note" id="cert-choice"></p>
  <label for="cert-name">Name to print</label>
  <input type="text" id="cert-name" maxlength="80" autocomplete="name" placeholder="Your name">
  <div class="cy-actions">
    <button type="button" class="cy-btn cy-btn-primary" id="cert-create">Generate</button>
    <button type="button" class="cy-btn" id="cert-print" hidden>Print</button>
  </div>
  <p class="cy-feedback" id="cert-note" role="status"></p>
  <div id="cert-sheet" hidden>
    <p class="cert-brand">DigiTransact AI Cybersecurity Academy</p>
    <h2>Certificate of local completion</h2>
    <p class="cert-name" id="cert-name-out"></p>
    <p class="cert-track" id="cert-track-out"></p>
    <p class="cert-statement" id="cert-statement-out"></p>
    <p class="cert-meta" id="cert-meta-out"></p>
    <p class="cert-small">Generated from self-reported progress stored in this browser. Not accredited, not identity verified, not registered with any credential service. Learn AI. Secure AI. Defend your organisation.</p>
  </div>
</section>
<section class="cy-section"><h2>What unlocks a track</h2>
<ol class="cy-shelf">
<li>Mark every lesson in the level done, using the button at the end of each lesson.</li>
<li>Complete the linked assessment and score 70 or more.</li>
<li>Open the track and generate the certificate with your name.</li>
<li>Print it, or save as PDF. Keep your own copy, because there is no registry.</li>
</ol>
<p class="cy-note">Progress and scores stay in this browser. Nothing is sent to DigiTransact AI.</p></section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"WebPage","name":"Certificates of local completion",'
              f'"url":"{BASE}/ai-cybersecurity/certificates/","inLanguage":"en-GB"}}')
    write("certificates/index.html", page("/ai-cybersecurity/certificates/", "Certificates | Cybersecurity Academy",
                                          "Five certificate tracks unlocked by lesson progress and a passing assessment score, generated locally and clearly not accredited.",
                                          main, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/certificates/certificates.js"]))


if __name__ == "__main__":
    projects_page(); videos_page(); certificates_page()

"""Build the assessment centre page. Data lives in assessments.py and is embedded as JSON."""
import json
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
from assessments import ASSESSMENTS  # noqa: E402

OUT = ROOT / "ai-cybersecurity" / "assessment" / "index.html"


def assign_areas(assessments):
    """Spread each assessment's questions across its three areas.

    Questions are ordered thematically in the source, so contiguous thirds keep related
    items together and guarantee that no area is left empty.
    """
    for a in assessments:
        n = len(a["questions"])
        for i, q in enumerate(a["questions"]):
            q["a"] = min(2, (i * 3) // n)


def main():
    assign_areas(ASSESSMENTS)
    cards = "".join(
        f'<button type="button" class="assess-card" data-id="{a["id"]}">'
        f'<strong>{escape(a["name"])}</strong>'
        f'<span>{escape(a["intro"])}</span>'
        f'<small>{len(a["questions"])} questions · {escape(a["time"])} · {escape(a["audience"])}</small>'
        '</button>'
        for a in ASSESSMENTS
    )
    total_q = sum(len(a["questions"]) for a in ASSESSMENTS)
    strip = f"""<ul class="cy-strip">
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg><div><b>{len(ASSESSMENTS)} assessments</b><span>{total_q} questions in total.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4z"/></svg><div><b>Transparent scoring</b><span>Every answer has a defined value.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg><div><b>Stays in your browser</b><span>No account, no upload.</span></div></li>
<li><svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/></svg><div><b>Printable</b><span>A report you can take to a meeting.</span></div></li>
</ul>"""
    main_html = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Assessment</span></nav>
<p class="vc-kicker">Assessment centre</p>
<h1>Where are you now?</h1>
<p class="cy-deck">Nine short self-assessments with transparent scoring. Each gives a score, the areas that need work, recommended controls, three priority actions and a 30-day plan you can print.</p>
{strip}
<div class="cy-sim" role="note"><p><strong>Self-reported, not verified.</strong> These results reflect the answers you give. They are not an audit, a certification or a substitute for independent testing. A low score is a starting point, not a verdict.</p></div>
<section class="cy-lab" aria-labelledby="pick-heading">
  <h2 id="pick-heading">1. Choose an assessment</h2>
  <div class="assess-grid" id="assess-picker" role="group" aria-label="Assessments">{cards}</div>
</section>
<form class="cy-lab" id="assess-form" hidden aria-labelledby="form-heading">
  <h2 id="form-heading">2. Answer the questions</h2>
  <p class="cy-note" id="assess-meta"></p>
  <div id="assess-body"></div>
  <label for="org-name">Organisation or team name (optional, for the report)</label>
  <input type="text" id="org-name" autocomplete="organization" maxlength="80">
  <div class="cy-actions">
    <button type="submit" class="cy-btn cy-btn-primary">See results</button>
    <button type="button" class="cy-btn" id="assess-reset">Start again</button>
  </div>
  <p class="cy-feedback" id="assess-error" role="status"></p>
</form>
<section class="cy-lab" id="assess-result" hidden aria-labelledby="result-heading">
  <h2 id="result-heading">3. Your result</h2>
  <div class="assess-top">
    <div class="score-ring" id="assess-ring"><span id="assess-score">0</span><small>out of 100</small></div>
    <div>
      <p class="cy-tag" id="assess-band"></p>
      <p id="assess-summary"></p>
      <p class="cy-note">Self-reported on <span id="assess-date"></span>. Not an independent assessment.</p>
    </div>
  </div>
  <table class="cy-table" id="assess-areas">
    <caption class="cy-note">Score by area</caption>
    <thead><tr><th scope="col">Area</th><th scope="col">Score</th><th scope="col">Reading</th></tr></thead>
    <tbody></tbody>
  </table>
  <h3>What needs attention</h3>
  <ul class="cy-shelf" id="assess-weak"></ul>
  <h3>Priority actions</h3>
  <ol class="cy-shelf" id="assess-actions"></ol>
  <h3>30-day plan</h3>
  <table class="cy-table" id="assess-plan">
    <thead><tr><th scope="col">Week</th><th scope="col">Action</th><th scope="col">Done when</th></tr></thead>
    <tbody></tbody>
  </table>
  <div class="cy-actions no-print">
    <button type="button" class="cy-btn cy-btn-primary" id="assess-print">Print report</button>
    <button type="button" class="cy-btn" id="assess-copy">Copy as text</button>
    <button type="button" class="cy-btn" id="assess-again">Start another</button>
  </div>
  <p class="cy-feedback" id="copy-note" role="status"></p>
</section>
<section class="cy-section">
  <h2>How the score works</h2>
  <p class="cy-lede">Each question offers four answers worth 0, 1, 2 or 3 points. The score is the total divided by the maximum, as a percentage. Areas are averaged separately so one weak area is visible even when the overall score looks reasonable.</p>
  <ul class="shelf cy-shelf">
    <li><strong>85 to 100.</strong> Strong. Keep the evidence and review annually.</li>
    <li><strong>70 to 84.</strong> Established. Close the gaps below and re-test in 90 days.</li>
    <li><strong>40 to 69.</strong> Developing. Pick the three priority actions and set dates.</li>
    <li><strong>Below 40.</strong> High exposure. Start with the first action this week.</li>
  </ul>
</section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"WebApplication","name":"Cybersecurity assessment centre",'
              f'"url":"{BASE}/ai-cybersecurity/assessment/","applicationCategory":"SecurityApplication",'
              f'"operatingSystem":"Any","offers":{{"@type":"Offer","price":"0","priceCurrency":"GHS"}},'
              f'"description":"{len(ASSESSMENTS)} self-assessments with transparent scoring, recommended controls and a 30-day plan."}}')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = page("/ai-cybersecurity/assessment/", "Cybersecurity assessment centre | Cybersecurity Academy",
                "Nine self-assessments for personal, organisational, AI, agent, cloud and data security. Transparent scoring, priority actions and a printable 30-day plan.",
                main_html, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/assessment/assessment.js"])
    data = json.dumps(ASSESSMENTS, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace("</body>", f'<script type="application/json" id="assess-data">{data}</script>\n</body>')
    OUT.write_text(html, encoding="utf8", newline="\n")
    print(f"{OUT.relative_to(ROOT)} {len(html):,} bytes, {len(ASSESSMENTS)} assessments, {total_q} questions")


if __name__ == "__main__":
    main()

"""Build the policy generator page. Templates live in policies.py."""
import sys
from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
from shell import BASE, page  # noqa: E402
from policies import POLICIES  # noqa: E402

OUT = ROOT / "ai-cybersecurity" / "policy" / "index.html"


def main():
    checks = "".join(
        f'<label class="pol-check"><input type="checkbox" name="policy" value="{p["id"]}"{" checked" if p["id"] in ("infosec", "password", "data") else ""}> <span><strong>{escape(p["title"])}</strong><small>{escape(p["purpose"])}</small></span></label>'
        for p in POLICIES
    )
    sectors = ["Health", "Finance and insurance", "Education", "Small business", "Government", "Telecommunications", "E-commerce", "Non-profit", "Other"]
    sizes = ["1 to 10", "11 to 50", "51 to 200", "201 to 1,000", "More than 1,000"]
    ai_uses = ["Customer support", "Drafting content", "Coding assistance", "Scheduling and admin", "Screening or scoring decisions", "No AI use yet"]
    data_types = ["Personal data", "Health data", "Financial data", "Staff data", "Children's data", "No personal data"]
    main_html = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>Policy generator</span></nav>
<p class="vc-kicker">Policy generator</p>
<h1>Draft a security policy in minutes</h1>
<p class="cy-deck">Answer a few questions, choose the policies you need, and edit the drafts here. Every output is labelled as a draft for review, because a template cannot know your organisation.</p>
<div class="cy-sim" role="note"><p><strong>Draft, not legal advice.</strong> These templates give you a working structure and sensible clauses. They must be reviewed against your own operations and by legal counsel before adoption, especially the data protection and incident reporting sections.</p></div>
<form class="cy-lab" id="pol-form" aria-labelledby="details-heading">
  <h2 id="details-heading">1. Your organisation</h2>
  <label for="org">Organisation name</label>
  <input type="text" id="org" maxlength="80" placeholder="Adinkra Health Services" autocomplete="organization">
  <div class="pol-row">
    <div><label for="sector">Sector</label><select id="sector">{''.join(f'<option>{escape(s)}</option>' for s in sectors)}</select></div>
    <div><label for="size">People</label><select id="size">{''.join(f'<option>{escape(s)}</option>' for s in sizes)}</select></div>
    <div><label for="country">Country</label><input type="text" id="country" value="Ghana" maxlength="60"></div>
  </div>
  <fieldset class="pol-field"><legend>How AI is used</legend>
    {''.join(f'<label><input type="checkbox" name="ai" value="{escape(a)}"> {escape(a)}</label>' for a in ai_uses)}
  </fieldset>
  <fieldset class="pol-field"><legend>Data you handle</legend>
    {''.join(f'<label><input type="checkbox" name="data" value="{escape(d)}"> {escape(d)}</label>' for d in data_types)}
  </fieldset>
  <label for="systems">Main systems, in your words</label>
  <textarea id="systems" rows="2" maxlength="400" placeholder="cloud email, a patient records system, a billing tool and staff laptops"></textarea>
  <label for="extra">Anything the policy must mention (optional)</label>
  <textarea id="extra" rows="2" maxlength="400" placeholder="shared reception accounts, two clinics, insurer reporting"></textarea>
</form>
<section class="cy-lab" aria-labelledby="pick-heading">
  <h2 id="pick-heading">2. Choose policies</h2>
  <div class="cy-actions">
    <button type="button" class="cy-btn" id="pol-all">Select all</button>
    <button type="button" class="cy-btn" id="pol-none">Clear</button>
  </div>
  <div class="pol-list">{checks}</div>
  <button type="button" class="cy-btn cy-btn-primary" id="pol-generate">Generate drafts</button>
  <p class="cy-feedback" id="pol-note" role="status"></p>
</section>
<section class="cy-lab" id="pol-output-wrap" hidden aria-labelledby="out-heading">
  <h2 id="out-heading">3. Edit and export</h2>
  <p class="cy-lede">Edit each draft in place. Copy it into your document system or download as a text file. Replace any square brackets before you circulate it.</p>
  <div class="cy-actions">
    <button type="button" class="cy-btn cy-btn-primary" id="pol-download-all">Download all as one file</button>
  </div>
  <div id="pol-output"></div>
</section>
<section class="cy-section">
  <h2>Before you adopt a draft</h2>
  <ol class="cy-shelf">
    <li>Check the scope against what you actually run, including tools people adopted quietly.</li>
    <li>Give every rule an owner. A policy without an owner is a poster.</li>
    <li>Set a review date and put it in the compliance calendar.</li>
    <li>Have legal counsel read the data protection and incident reporting sections in your jurisdiction.</li>
    <li>Tell staff what changed and why, in one page, before enforcing it.</li>
  </ol>
</section>"""
    jsonld = ('{"@context":"https://schema.org","@type":"WebApplication","name":"Security policy generator",'
              f'"url":"{BASE}/ai-cybersecurity/policy/","applicationCategory":"BusinessApplication",'
              '"offers":{"@type":"Offer","price":"0","priceCurrency":"GHS"},'
              f'"description":"{len(POLICIES)} editable draft security policies generated in the browser."}}')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    html = page("/ai-cybersecurity/policy/", "Security policy generator | Cybersecurity Academy",
                "Generate editable draft policies for AI use, information security, passwords, data protection, agents, incidents, BYOD, remote work, vendors, cloud and awareness.",
                main_html, active="/ai-cybersecurity/", jsonld=jsonld, scripts=["/ai-cybersecurity/policy/policy.js"])
    import json
    data = json.dumps(POLICIES, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    html = html.replace("</body>", f'<script type="application/json" id="pol-data">{data}</script>\n</body>')
    OUT.write_text(html, encoding="utf8", newline="\n")
    print(f"{OUT.relative_to(ROOT)} {len(html):,} bytes, {len(POLICIES)} templates")


if __name__ == "__main__":
    main()

"""Tools for supply chain, journalism and executive paths."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]

PAGES = {
    "supply-chain": {
        "dir": "estimator", "title": "Landed cost estimator",
        "lede": "Goods, freight, insurance, duty, clearance and inland delivery, totalled per unit.",
        "desc": "Estimate a landed cost per unit from six inputs. Rates are yours; the page does no lookup.",
        "form": """
<div class="tool-field"><label for="l-currency">Currency</label><select id="l-currency" name="currency"><option value="GHS" selected>Ghana cedi</option><option value="NGN">Nigerian naira</option><option value="KES">Kenyan shilling</option><option value="GBP">Pound sterling</option><option value="USD">US dollar</option></select></div>
<div class="tool-field"><label for="l-goods">Goods value</label><input id="l-goods" name="goods" type="number" min="0" step="100" value="20000"></div>
<div class="tool-field"><label for="l-freight">Freight</label><input id="l-freight" name="freight" type="number" min="0" step="50" value="3500"></div>
<div class="tool-field"><label for="l-ins">Insurance (per cent of goods)</label><input id="l-ins" name="ins" type="number" min="0" step="0.1" value="1.5"></div>
<div class="tool-field"><label for="l-duty">Duty and VAT (per cent)</label><input id="l-duty" name="duty" type="number" min="0" step="0.5" value="25"></div>
<div class="tool-field"><label for="l-clear">Clearance and port charges</label><input id="l-clear" name="clear" type="number" min="0" step="50" value="1800"></div>
<div class="tool-field"><label for="l-inland">Inland delivery</label><input id="l-inland" name="inland" type="number" min="0" step="50" value="900"></div>
<div class="tool-field"><label for="l-units">Units in the shipment</label><input id="l-units" name="units" type="number" min="1" step="1" value="500"></div>
<div class="tool-field"><label for="l-margin">Target margin (per cent)</label><input id="l-margin" name="margin" type="number" min="0" step="1" value="30"></div>""",
    },
    "journalism": {
        "dir": "checklist", "title": "Claim verification workspace",
        "lede": "Turn a claim into the checks, documents and questions that would confirm or refute it.",
        "desc": "Enter the claim, then generate a checklist and a source log you can download.",
        "form": """
<div class="tool-field" style="grid-column:1/-1"><label for="c-claim">The claim, in one sentence</label><input id="c-claim" name="claim" value="The ministry awarded the contract to a company owned by a former official."></div>
<div class="tool-field"><label for="c-type">Claim type</label><select id="c-type" name="type"><option value="fact">Factual assertion</option><option value="number">Number or figure</option><option value="quote">Quotation</option><option value="image">Image or video</option></select></div>
<div class="tool-field"><label for="c-src">Main source offered</label><select id="c-src" name="src"><option value="doc">Document</option><option value="person">Named person</option><option value="anon">Anonymous source</option><option value="social">Social media post</option><option value="none">None yet</option></select></div>""",
    },
    "executive": {
        "dir": "roi", "title": "AI investment calculator",
        "lede": "Payback, three-year return and the assumption that decides the answer.",
        "desc": "Model licences, integration, training and review time against hours saved and error costs.",
        "form": """
<div class="tool-field"><label for="r-people">People affected</label><input id="r-people" name="people" type="number" min="1" step="1" value="20"></div>
<div class="tool-field"><label for="r-hours">Hours saved per person per week</label><input id="r-hours" name="hours" type="number" min="0" step="0.5" value="2"></div>
<div class="tool-field"><label for="r-cost">Loaded hourly cost (USD)</label><input id="r-cost" name="cost" type="number" min="0" step="1" value="12"></div>
<div class="tool-field"><label for="r-license">Annual licences (USD)</label><input id="r-license" name="license" type="number" min="0" step="100" value="6000"></div>
<div class="tool-field"><label for="r-integrate">One-off integration (USD)</label><input id="r-integrate" name="integrate" type="number" min="0" step="500" value="8000"></div>
<div class="tool-field"><label for="r-training">One-off training (USD)</label><input id="r-training" name="training" type="number" min="0" step="500" value="3000"></div>
<div class="tool-field"><label for="r-review">Review time per output (minutes)</label><input id="r-review" name="review" type="number" min="0" step="1" value="6"></div>
<div class="tool-field"><label for="r-outputs">Outputs per person per week</label><input id="r-outputs" name="outputs" type="number" min="0" step="1" value="5"></div>
<div class="tool-field"><label for="r-errors">Annual error cost avoided (USD)</label><input id="r-errors" name="errors" type="number" min="0" step="100" value="4000"></div>
<div class="tool-field"><label for="r-years">Years to model</label><input id="r-years" name="years" type="number" min="1" max="5" value="3"></div>""",
    },
}


def page_for(key, d):
    form = f"""
<form class="tool-form" data-{key.split('-')[0]}-form>
{d['form']}
</form>
<div class="tool-out" data-{key.split('-')[0]}-out aria-live="polite"><p class="cy-small">Change a value to calculate.</p></div>"""
    body = f"""
<section class="cy-section">
<p class="cy-lede">{esc(d['desc'])}</p>
<div class="tool" id="tool">
<p class="cy-kicker">Tool</p><h3>{esc(d['title'])}</h3>
{form}
</div>
{callout("Illustrative arithmetic", "Every rate and figure is yours. The output is a calculation, not advice, and the assumptions are shown so they can be challenged.")}
<p class="cy-small"><a href="{('/' + key + '/')}">Back to the {key.replace('-', ' ')} path</a></p>
</section>"""
    path = f"/{key}/{d['dir']}/"
    return page(f"{d['title']} | Industry path | DigiTransact AI", d["desc"], path, body,
                kicker="Industry path", h1=d["title"], lede=d["lede"],
                scripts=["/assets/path-tools.js"], current=f"/{key}/")


def build():
    n = 0
    for key, d in PAGES.items():
        root = ROOT / key / d["dir"]
        root.mkdir(parents=True, exist_ok=True)
        (root / "index.html").write_text(page_for(key, d), encoding="utf8")
        n += 1
    print("path tools", n, "pages")


if __name__ == "__main__":
    build()

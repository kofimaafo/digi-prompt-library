"""Industry paths: agribusiness and banking."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]

AGRI = [
    ("crop-health", "Crop health and field data", "leaf",
     "What image diagnosis can do, and what only a field visit can confirm.",
     [("Image diagnosis and its limits", ["A model can recognise patterns associated with a disease. It cannot confirm the cause, the severity or the right treatment without the field context.",
       "Use it to narrow possibilities and to prepare better questions for an extension officer."],
      ["Narrow possibilities, do not pronounce.", "A photo is not a sample.", "Confirm before spending on inputs."],
      "Why is a photo not a diagnosis?"),
      ("Datasets, consent and location", ["Farmer photos, plot locations and yields are personal and commercially sensitive. Collect the minimum and say why.",
       "A dataset built without consent is a liability, not an asset."],
      ["Ask before you collect.", "Store location at the precision you need.", "Record the purpose."],
      "What makes farm data sensitive?"),
      ("Field validation", ["Validation is a person looking at the crop, a sample sent to a lab, or a pattern confirmed across the field.",
       "Build the validation step into the workflow rather than adding it after a wrong recommendation."],
      ["Name who validates.", "Record what they found.", "Feed the result back into records."],
      "Who confirms a diagnosis in your workflow?"),
      ("Records that make advice possible", ["Crop, variety, planting date, inputs, rainfall and observations are the minimum for useful advice.",
       "A notebook beats an app nobody updates."],
      ["Five fields beat fifty.", "Record the date every time.", "Keep it where the farmer works."],
      "What is the minimum record for seasonal advice?")]),
    ("economics", "Farm economics", "wallet",
     "Budgets, break-even prices and what lenders actually assess.",
     [("Budget from operations", ["Build the budget from what you did: seed, fertiliser, labour, transport, losses. Averages hide the biggest cost.",
       "Separate cash costs from the value of family labour, or the profit figure lies."],
      ["List every operation.", "Include transport and losses.", "State the assumptions."],
      "Which cost do farmers most often omit?"),
      ("Yield and break-even price", ["Break-even is total cost divided by saleable output. Everything below that price loses money.",
       "Know the number before the market conversation, not after."],
      ["Calculate per unit, not per season.", "Use saleable output after losses.", "Recheck when input prices move."],
      "Why use saleable output rather than harvested weight?"),
      ("Market intelligence and timing", ["Prices move with supply, season and quality. Track a few buyers and record what they paid.",
       "AI can help you compare and summarise; it cannot know tomorrow's price."],
      ["Record actual prices paid.", "Compare grades, not just totals.", "Do not sell on a rumour."],
      "What should you record after each sale?"),
      ("Credit and insurance", ["Lenders look for records, cash flow and a repayment source. Insurance looks for risk and evidence of loss.",
       "AI can prepare the file; it cannot underwrite."],
      ["Bring records, not estimates.", "Show the repayment source.", "Document losses with dates and photos."],
      "What does a lender need that a farmer often lacks?")]),
    ("advisory", "Advisory at scale", "phone",
     "Messages, local languages and measuring whether advice worked.",
     [("Messages that get acted on", ["One action, one time, one crop. Under sixty words, in the language the farmer thinks in.",
       "A message with three actions is a message with none."],
      ["One action per message.", "Say when to do it.", "Name the crop and the field."],
      "Why one action per message?"),
      ("Local languages and voice", ["Text in Twi, Ga, Ewe or Dagbani needs a native writer, not a translation tool alone. Voice notes suit low literacy.",
       "Test comprehension with five farmers before scaling."],
      ["Native writer reviews.", "Test comprehension.", "Offer voice as well as text."],
      "How do you test whether a message is understood?"),
      ("Automation with checkpoints", ["Automate reminders and routine advice; keep diagnosis, dosing and credit decisions with a person.",
       "A checkpoint is a named person and a maximum wait time."],
      ["Automate the routine.", "Name the checkpoint owner.", "Set a response window."],
      "Which decisions should never be automated?"),
      ("Measuring whether advice worked", ["Track adoption and outcome, not message delivery. Did the farmer act, and did the crop improve?",
       "Ask a sample directly; delivery reports are not evidence of change."],
      ["Measure action, not opens.", "Sample farmers by phone.", "Compare with a similar group."],
      "What is the difference between delivery and adoption?")]),
]

BANK = [
    ("fraud", "Fraud and transaction monitoring", "shield",
     "Patterns, case files and the difference between a flag and a finding.",
     [("Patterns, not verdicts", ["Rules catch known shapes: velocity, unusual hours, new devices, amounts far from a customer's baseline.",
       "A flag is a question. Treating it as a finding produces false accusations and complaints."],
      ["Flags need review.", "Document the baseline.", "Never accuse automatically."],
      "What is a flag?"),
      ("Rules and models together", ["Rules are explainable and brittle; models catch unfamiliar patterns and are harder to explain.",
       "Use rules for known risks and models to prioritise review, with a human deciding."],
      ["Explainable rules for policy.", "Models for triage.", "Humans for decisions."],
      "Why keep explainable rules?"),
      ("Case files and evidence", ["A case file records the alert, the transactions, the customer contact, the decision and the reviewer.",
       "If it is not in the file, it did not happen."],
      ["Record every step.", "Keep timestamps.", "Name the reviewer."],
      "What belongs in a case file?"),
      ("Customer communication", ["Freezes and blocks need clear explanations, a route to resolve and a realistic timeline.",
       "Silence turns a security control into a complaint."],
      ["Explain what and why.", "Give a route and a time.", "Do not disclose detection detail."],
      "What must a customer be told when an account is frozen?")]),
    ("credit", "Credit and customer operations", "banknote",
     "Affordability, memos and the complaints that follow a decision.",
     [("Affordability, not just score", ["A score predicts probability; affordability asks whether this customer can repay from income after obligations.",
       "Both matter, and neither replaces judgement."],
      ["Compute disposable income.", "Stress the rate.", "Record the assumptions."],
      "Why is a score not an affordability test?"),
      ("Credit memo structure", ["Request, repayment source, risks, mitigants, recommendation, conditions.",
       "Separate verified figures from projections."],
      ["Evidence before opinion.", "Name the risks.", "State conditions."],
      "What must a memo separate?"),
      ("Complaints and disputes", ["Log the facts, the rule applied, the outcome and the route to appeal, within the stated timeline.",
       "A dispute handled badly costs more than the original error."],
      ["Log facts first.", "Apply the rule visibly.", "Offer the appeal route."],
      "What makes a dispute decision defensible?"),
      ("KYC without friction", ["Collect what the law requires, explain why, and avoid re-asking for documents already held.",
       "Friction is a risk to inclusion, not a sign of rigour."],
      ["Minimum required data.", "Explain each request.", "Reuse verified documents."],
      "Why does unnecessary friction harm inclusion?")]),
    ("governance", "Compliance and governance", "lock",
     "AML support, explainability and the audit trail.",
     [("AML support and escalation", ["Screening and monitoring generate alerts; analysts assess and escalate. AI can summarise, not decide.",
       "Escalation routes and thresholds must be written and known."],
      ["Summaries, not verdicts.", "Written thresholds.", "Named escalation."],
      "What can AI do in AML work?"),
      ("Explainability", ["A decision must be explainable to the customer, the regulator and the auditor, in language each can follow.",
       "If the model cannot explain, the process around it must."],
      ["Reasons a customer can follow.", "Evidence in the file.", "Model version recorded."],
      "Who needs the explanation?"),
      ("Human approval and audit", ["Payments, closures and credit decisions need a named approver and a record of what they saw.",
       "Approval without evidence is a signature, not a control."],
      ["Name the approver.", "Record what they saw.", "Keep the version."],
      "What makes an approval a control?"),
      ("AI risk in financial services", ["Model risk, data risk, third-party risk and conduct risk all apply to AI systems.",
       "Put each system on a register with an owner and a review date."],
      ["Register every system.", "Assign an owner.", "Review on a schedule."],
      "What belongs on an AI system register?")]),
]

OUTDIRS = {"agribusiness": ("/agribusiness/", AGRI, "leaf", "Farm advice that survives the field"),
           "banking": ("/banking/", BANK, "banknote", "Decisions a regulator can follow")}

TOOLS = {
    "agribusiness": ("/agribusiness/calculator/", "wallet", "Calculator", "Farm profitability calculator",
                     "Enter area, yield, price and costs to see revenue, profit, cost per kilogram and break-even price."),
    "banking": ("/banking/triage/", "banknote", "Simulator", "Affordability and risk triage",
                "Enter income, obligations and a proposed loan to see the payment, the ratio and a review band with reasons."),
}


def hub(key):
    path, mods, ic, lede = OUTDIRS[key]
    route = [(f"{path}{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in mods]
    t = TOOLS[key]
    body = f"""
<section class="cy-section">
{strip([("layers", "Three modules", "Twelve lessons"), ("wrench", "Sector tool", t[4][:44]),
        ("check-circle", "Cases and checks", "Each lesson ends with a question"), ("lock", "Review built in", "Human approval stated")])}
<p class="cy-lede">{esc(lede)}</p>
{steps(route)}
</section>
<section class="cy-section" id="tool">
<p class="cy-kicker">Practice</p><h2>{esc(t[3])}</h2>
{cards([(t[0], t[1], t[2], t[3], t[4])])}
{callout("Illustrative, not advisory", "Figures are examples for teaching. This path is not financial, legal or agronomic advice, and every decision needs a qualified person who knows the case.")}
</section>"""
    title = "AI for agribusiness and extension | DigiTransact AI" if key == "agribusiness" else "AI for banking, fintech and mobile money | DigiTransact AI"
    h1 = "Advice that survives <em>the field</em>" if key == "agribusiness" else "Decisions a <em>regulator</em> can follow"
    return page(title, lede, path, body, kicker="Industry path", h1=h1, lede=lede, current=path)


def module_page(key, i):
    path, mods, ic, lede = OUTDIRS[key]
    slug, title, mic, summary, lessons = mods[i]
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="{path}{mods[i-1][0]}/">← {esc(mods[i-1][1])}</a>')
    if i + 1 < len(mods):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="{path}{mods[i+1][0]}/">{esc(mods[i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), (mic, "Sector focus", "Written for the job"),
        ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="{path}">All modules</a></div>
</section>"""
    return page(f"{title} | Industry path | DigiTransact AI", summary, f"{path}{slug}/", body,
                kicker=f"Module {i+1} of {len(mods)}", h1=title, lede=summary, current=path)


def tool_page(key):
    path, mods, ic, lede = OUTDIRS[key]
    t = TOOLS[key]
    if key == "agribusiness":
        form = """
<form class="tool-form" data-ag-form>
  <div class="tool-field"><label for="g-crop">Crop</label><select id="g-crop" name="crop"><option>Maize</option><option>Cocoa</option><option>Cassava</option><option>Rice</option><option>Yam</option><option>Tomato</option><option>Plantain</option></select></div>
  <div class="tool-field"><label for="g-area">Area (acres)</label><input id="g-area" name="area" type="number" min="0.1" step="0.1" value="1"></div>
  <div class="tool-field"><label for="g-yield">Saleable yield (kg)</label><input id="g-yield" name="yield" type="number" min="0" step="10" value="800"></div>
  <div class="tool-field"><label for="g-price">Price (GHS per kg)</label><input id="g-price" name="price" type="number" min="0" step="0.1" value="3.50"></div>
  <div class="tool-field"><label for="g-seed">Seed and planting (GHS)</label><input id="g-seed" name="seed" type="number" min="0" step="10" value="120"></div>
  <div class="tool-field"><label for="g-fert">Fertiliser and inputs (GHS)</label><input id="g-fert" name="fert" type="number" min="0" step="10" value="480"></div>
  <div class="tool-field"><label for="g-labour">Labour (GHS)</label><input id="g-labour" name="labour" type="number" min="0" step="10" value="600"></div>
  <div class="tool-field"><label for="g-transport">Transport and other (GHS)</label><input id="g-transport" name="transport" type="number" min="0" step="10" value="250"></div>
</form>
<div class="tool-out" data-ag-out aria-live="polite"><p class="cy-small">Change a value to see the budget.</p></div>"""
        intro = "Example figures for a one-acre maize plot. Replace every value with your own records; the defaults are not benchmarks."
    else:
        form = """
<form class="tool-form" data-bk-form>
  <div class="tool-field"><label for="b-income">Monthly net income (GHS)</label><input id="b-income" name="income" type="number" min="0" step="100" value="4500"></div>
  <div class="tool-field"><label for="b-oblig">Existing monthly obligations (GHS)</label><input id="b-oblig" name="oblig" type="number" min="0" step="50" value="900"></div>
  <div class="tool-field"><label for="b-amount">Loan requested (GHS)</label><input id="b-amount" name="amount" type="number" min="0" step="500" value="20000"></div>
  <div class="tool-field"><label for="b-term">Term (months)</label><input id="b-term" name="term" type="number" min="1" max="120" value="24"></div>
  <div class="tool-field"><label for="b-rate">Annual rate (per cent)</label><input id="b-rate" name="rate" type="number" min="0" step="0.5" value="28"></div>
  <div class="tool-field"><label for="b-ltv">Collateral or guarantor</label><select id="b-ltv" name="coll"><option value="none">None recorded</option><option value="partial">Partial</option><option value="full">Full cover</option></select></div>
</form>
<div class="tool-out" data-bk-out aria-live="polite"><p class="cy-small">Change a value to see the triage.</p></div>"""
        intro = "Example figures for a personal loan. The output is a review prompt, not a credit decision."
    body = f"""
<section class="cy-section">
<p class="cy-lede">{esc(intro)}</p>
<div class="tool" id="tool">
<p class="cy-kicker">{esc(t[2])}</p><h3>{esc(t[3])}</h3>
{form}
</div>
{callout("Human decision required",
         "This page shows arithmetic and a review band. It does not know the customer, the policy or the law. A qualified person must decide, and the file must record why.", "warn")}
</section>"""
    return page(f"{t[3]} | Industry path | DigiTransact AI", t[4], t[0], body, kicker="Industry path",
                h1=t[3], lede=t[4], scripts=[f"{path}tool.js"], current=path)


def build():
    for key in OUTDIRS:
        path, mods, ic, lede = OUTDIRS[key]
        root = ROOT / path.strip("/")
        root.mkdir(exist_ok=True)
        (root / "index.html").write_text(hub(key), encoding="utf8")
        for i, m in enumerate(mods):
            d = root / m[0]
            d.mkdir(exist_ok=True)
            (d / "index.html").write_text(module_page(key, i), encoding="utf8")
        td = root / TOOLS[key][0].strip("/").split("/")[-1]
        td.mkdir(exist_ok=True)
        (td / "index.html").write_text(tool_page(key), encoding="utf8")
    print("industry", sum(2 + len(v[1]) for v in OUTDIRS.values()), "pages")


if __name__ == "__main__":
    build()

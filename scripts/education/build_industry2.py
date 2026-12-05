"""Industry paths: supply chain, journalism, executive governance."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]

PATHS = {
    "supply-chain": {
        "path": "/supply-chain/", "icon": "truck", "lede": "Trade documents, landed cost and risk across borders, with the paperwork that decides the shipment.",
        "h1": "The paperwork <em>moves the goods</em>",
        "mods": [
            ("documents", "Documents and customs", "list",
             "The document set, classification and permits.",
             [("One document set", ["Invoice, packing list, bill of lading, certificate of origin and permits must agree on description, weight and value.",
               "Customs reads all three. A mismatch holds the goods."],
              ["Check agreement before shipping.", "Keep a copy of every version.", "Date every document."],
              "Which fields must agree across documents?"),
              ("Classifying goods", ["Classification uses material, function and tariff language, not brand names or marketing copy.",
                "A vague description invites delay or a different duty rate."],
              ["Describe material and use.", "Check the tariff code with a licensed agent.", "Record the ruling."],
              "Why does a brand name make a poor description?"),
              ("Permits and standards", ["Some goods need permits, standards or licences that change. Check the current rule for the product and destination.",
                "A permit found after arrival is a cost, not a formality."],
              ["Check before ordering.", "Use the authority or a licensed agent.", "Record the date checked."],
              "When should permits be checked?"),
              ("A shipment file", ["One folder per shipment: documents, correspondence, payments, clearances and photos.",
                "A file that can be handed to an auditor is worth more than a memory."],
              ["One folder per shipment.", "Name files consistently.", "Back up off the laptop."],
              "What belongs in a shipment file?")]),
            ("cost", "Landed cost and pricing", "wallet",
             "The full cost of goods before you quote a price.",
             [("Landed cost lines", ["Goods, freight, insurance, duty, clearance, port charges and inland delivery. Most traders forget at least two.",
               "Build the sheet once and reuse it."],
              ["List every line.", "Date the rates.", "Compare with the actual invoice."],
              "Which cost do traders most often forget?"),
              ("Duty and tax estimates", ["Duty depends on classification, value, origin and current rates. Estimates must name the date, source and assumption.",
                "An old rate can erase the margin."],
              ["State the source and date.", "Show the assumption.", "Recheck before quoting."],
              "What must an estimate disclose?"),
              ("Pricing and margin", ["Price from landed cost plus a margin that covers returns, delays and currency movement.",
                "A price that ignores delay is a price that loses money."],
              ["Price from landed cost.", "Add a delay allowance.", "Review when rates move."],
              "What should a margin cover besides profit?"),
              ("Compare suppliers honestly", ["Compare delivered cost, terms, quality risk and lead time, not the unit price alone.",
                "A cheaper unit with a longer lead time can cost more."],
              ["Compare landed cost.", "Compare terms.", "Record quality issues."],
              "Why compare delivered cost?")]),
            ("risk", "Routes, risk and disruption", "globe",
             "Planning for the delay that always comes.",
             [("Lead times and buffers", ["Plan backwards from when goods are needed, with slack at the longest leg, usually clearance and inland delivery.",
                "A plan without slack is a wish."],
              ["Plan backwards.", "Put slack at the slowest leg.", "Share the timeline."],
              "Where does slack belong?"),
              ("Supplier and route risk", ["Single sourcing, single routes and single currencies are concentrations. Record them and qualify alternatives.",
                "Risk you can name is risk you can manage."],
              ["Name concentrations.", "Qualify alternatives.", "Review annually."],
              "What is concentration risk?"),
              ("Tracking and communication", ["A tracking number is not an answer. Customers and buyers need the exception, the cause and the new date.",
                "Communicate before they ask."],
              ["Report exceptions early.", "Give a new date.", "Name the contact."],
              "What does a buyer need when a shipment slips?"),
              ("Post-shipment review", ["Compare planned and actual cost and time. Feed the difference into the next quote.",
                "Reviews turn experience into margin."],
              ["Compare plan and actual.", "Record the cause.", "Adjust the next quote."],
              "What does a review change?")]),
        ]},
    "journalism": {
        "path": "/journalism/", "icon": "newspaper", "lede": "Verification, synthetic media and a newsroom workflow that keeps the byline trustworthy.",
        "h1": "Verify first, <em>publish second</em>",
        "mods": [
            ("verification", "Verification", "check-circle",
             "Claims, sources and the evidence behind a sentence.",
             [("Two sources or a caveat", ["A claim needs a primary document or two independent sources. Without that, it is an allegation and must be reported as one.",
               "AI can find and summarise; it cannot confirm."],
              ["Name the evidence.", "Corroborate independently.", "Label allegations."],
              "What makes a claim verified?"),
              ("Documents and provenance", ["Check who produced the document, when, and whether the version you have is complete.",
                "A summary can hide the paragraph that changes the story."],
              ["Read the source in full.", "Check metadata where possible.", "Keep the original."],
              "Why read the whole document?"),
              ("Source protection", ["Protect identities in notes, chats and files. Metadata and cloud sync leak more than people expect.",
                "Protection is a workflow, not a promise."],
              ["Strip metadata before sharing.", "Use secure channels.", "Need-to-know only."],
              "What leaks a source without an interview?"),
              ("Corrections", ["Correct quickly, visibly and with the date. A correction protects trust more than silence.",
                "Never quietly edit a published claim."],
              ["Correct in public.", "Date the change.", "Explain what was wrong."],
              "Why is a visible correction safer than a silent edit?")]),
            ("synthetic", "Synthetic media and deepfakes", "video",
             "What you can and cannot conclude from a clip.",
             [("Detection is not proof", ["Detection tools produce probabilities and fail on short or compressed clips. A score is a reason to investigate, not a finding.",
               "Do not publish a detection score as evidence."],
              ["Investigate, do not conclude.", "Look for the original.", "Ask the subject."],
              "What can a detection score support?"),
              ("Provenance and first appearance", ["Find where a clip first appeared, who uploaded it and whether a higher-quality original exists.",
                "Provenance beats pixel inspection."],
              ["Trace the first upload.", "Check the source account.", "Look for the original file."],
              "What is stronger than pixel analysis?"),
              ("Interviewing the subject", ["Ask the person whether they said it, on what occasion and whether a recording exists.",
                "A denial is a fact to report, not proof."],
              ["Ask directly.", "Request the original.", "Report the answer accurately."],
              "What does a denial prove?"),
              ("Publishing synthetic content", ["Label it, explain how it was made and why you are publishing it. Never pass a recreation off as documentary.",
                "The audience needs to know what they are looking at."],
              ["Label clearly.", "Explain the making.", "Keep the original."],
              "What must accompany a recreation?")]),
            ("workflow", "Newsroom workflow", "layers",
             "Where AI helps and where the editor signs.",
             [("Research and transcription", ["AI speeds up document search and transcription. Every quote is checked against the audio.",
                "Speed is not accuracy."],
              ["Check quotes against audio.", "Keep timestamps.", "Log corrections."],
              "What is the source of truth for a quote?"),
              ("Drafting and headlines", ["Drafts and headline options are fine; the published headline must be supported by the story.",
                "Never let the headline overclaim."],
              ["Support the headline.", "Rewrite overclaims.", "Check numbers."],
              "What must a headline be?"),
              ("Editorial sign-off", ["Name who approves AI-assisted work, what they check and what gets disclosed.",
                "Approval without a record is not a control."],
              ["Name the approver.", "Record the checks.", "Disclose where required."],
              "What makes sign-off a control?"),
              ("Metrics that do not corrupt the work", ["Track reach and trust signals, not just clicks. Sensational framing wins the day and loses the year.",
                "Measure what you want repeated."],
              ["Track corrections.", "Track subscriber trust.", "Avoid clickbait loops."],
              "Which metric protects trust?")]),
        ]},
    "executive": {
        "path": "/executive/", "icon": "compass", "lede": "Decisions, money, vendors and oversight, without the programming.",
        "h1": "Lead the decision, <em>not the demo</em>",
        "mods": [
            ("strategy", "Strategy and use cases", "compass",
             "Choosing where AI earns its place.",
             [("What AI is good at now", ["Strong at drafting, summarising, classification and search. Weak at accountability, novel judgement and facts it was not given.",
                "Calibrate before you commit."],
              ["Match the task to the strength.", "Keep accountability human.", "Test with your own data."],
              "Which decisions should never be delegated?"),
              ("Choosing the first use case", ["Pick work that is frequent, document heavy and easy to measure, and away from safety, credit and law.",
                "A boring first project that works beats an impressive one that stalls."],
              ["Frequent and measurable.", "Low regulatory risk.", "Named owner."],
              "What makes a good first use case?"),
              ("Readiness", ["Readiness is data quality, process clarity, skills and sponsorship, not enthusiasm.",
                "A pilot on messy data proves nothing."],
              ["Check data quality.", "Name the process owner.", "Secure sponsorship."],
              "What does readiness actually mean?"),
              ("A one-page strategy", ["Objectives, use cases, owners, spend, measures and decision dates.",
                "If it needs ten pages to explain, it will not be funded."],
              ["One page.", "Named owners.", "Dated decisions."],
              "How long should a strategy be?")]),
            ("investment", "Investment, vendors and return", "chart",
             "Costing it properly and buying it carefully.",
             [("Whole cost", ["Licences, integration, training, review time and rework. Benefits need a number and an owner.",
                "Review time is a cost, not a saving."],
              ["Include integration.", "Cost the review.", "Name the benefit owner."],
              "Which cost do business cases omit?"),
              ("Return on investment", ["Model a base case, a downside and a stop rule. A single optimistic number is a sales document.",
                "Say what would make you stop."],
              ["Three scenarios.", "State assumptions.", "Define the stop rule."],
              "Why model a downside?"),
              ("Vendor due diligence", ["Ask for failure data, data handling, evaluation results, liability terms and exit.",
                "A demo is not evidence."],
              ["Ask about failures.", "Read the data terms.", "Check the exit."],
              "What should you ask that vendors rarely volunteer?"),
              ("Contracts and lock-in", ["Data use, model changes, price escalation, service levels and the right to leave with your data.",
                "Lock-in is a commercial decision, not a technical accident."],
              ["Own your data.", "Cap price rises.", "Test the exit."],
              "What must the exit clause cover?")]),
            ("governance", "Governance and the board", "shield",
             "Oversight that fits on one page.",
             [("A register and an owner", ["Every AI system needs an owner, a purpose, a data map, an evaluation and a review date.",
                "Unregistered systems are unmanaged risk."],
              ["Register every system.", "Name the owner.", "Set the review date."],
              "What belongs on the register?"),
              ("Risk the board should see", ["Incidents, regulatory exposure, concentration, spend and the quality of evaluation.",
                "Four lines per quarter beats a deck nobody reads."],
              ["Report incidents.", "Report spend.", "Report evaluation quality."],
              "What does the board need quarterly?"),
              ("Accountability and disclosure", ["Name who signs for each system and what customers are told.",
                "Accountability cannot be delegated to a model."],
              ["Name the signatory.", "Disclose where it matters.", "Record the decision."],
              "Who signs for an AI system?"),
              ("Workforce and change", ["Start with tasks, not roles. Say what changes, train for it and be honest about what does not.",
                "Silence creates rumours and resistance."],
              ["Map tasks.", "Train specifically.", "Communicate early."],
              "Where does workforce planning start?")]),
        ]},
}


TOOL = {
    "supply-chain": ("/supply-chain/estimator/", "wallet", "Landed cost estimator", "Goods, freight, insurance, duty, clearance and inland delivery, totalled per unit."),
    "journalism": ("/journalism/checklist/", "check-circle", "Claim verification workspace", "Turn a claim into checks, source requirements and a downloadable source log."),
    "executive": ("/executive/roi/", "chart", "AI investment calculator", "Payback and three-year return from hours saved, review time and one-off costs."),
}


def hub(key):
    d = PATHS[key]
    route = [(f"{d['path']}{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in d["mods"]]
    body = f"""
<section class="cy-section">
{strip([("layers", "Three modules", "Twelve lessons"), ("check-circle", "Cases and checks", "One question per lesson"),
        ("lock", "Judgement kept human", "Stated in every module"), ("clock", "About an hour", "Short reads")])}
<p class="cy-lede">{esc(d['lede'])}</p>
{steps(route)}
</section>
<section class="cy-section">
<h2>How this path is assessed</h2>
<p>Each lesson ends with a question you should be able to answer from the text. The capstone for this path is a one-page brief to a decision maker, using the evidence from the modules.</p>
<p class="cy-kicker">Practice</p><h2>{esc(TOOL[key][2])}</h2>
{cards([(TOOL[key][0], TOOL[key][1], "Tool", TOOL[key][2], TOOL[key][3])])}
</section>"""
    return page(f"{d['h1'].replace('<em>', '').replace('</em>', '')} | Industry path | DigiTransact AI",
                d["lede"], d["path"], body, kicker="Industry path", h1=d["h1"], lede=d["lede"], current=d["path"])


def module_page(key, i):
    d = PATHS[key]
    slug, title, ic, summary, lessons = d["mods"][i]
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="{d["path"]}{d["mods"][i-1][0]}/">← {esc(d["mods"][i-1][1])}</a>')
    if i + 1 < len(d["mods"]):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="{d["path"]}{d["mods"][i+1][0]}/">{esc(d["mods"][i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), (ic, "Sector focus", "Written for the job"),
        ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="{d['path']}">All modules</a></div>
</section>"""
    return page(f"{title} | Industry path | DigiTransact AI", summary, f"{d['path']}{slug}/", body,
                kicker=f"Module {i+1} of 3", h1=title, lede=summary, current=d["path"])


def build():
    n = 0
    for key, d in PATHS.items():
        root = ROOT / d["path"].strip("/")
        root.mkdir(exist_ok=True)
        (root / "index.html").write_text(hub(key), encoding="utf8"); n += 1
        for i, m in enumerate(d["mods"]):
            sub = root / m[0]
            sub.mkdir(exist_ok=True)
            (sub / "index.html").write_text(module_page(key, i), encoding="utf8"); n += 1
    print("industry2", n, "pages")


if __name__ == "__main__":
    build()

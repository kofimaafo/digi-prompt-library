"""AI evaluation, auditing and guardrails academy."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "engineering" / "evaluation"
OUT.mkdir(parents=True, exist_ok=True)

MODULES = [
    ("what-to-test", "What to test", "flask",
     "Behaviour, accuracy and the things a demo never shows.",
     [("Define the behaviour first", ["Write what the system must do in observable terms: answer from sources, refuse out of scope, return valid JSON, stay under a cost limit.",
       "A test that cannot fail is not a test."],
      ["Observable criteria only.", "One test per behaviour.", "State the pass threshold before you run."],
      "Why must a criterion be observable?"),
      ("Accuracy is not enough", ["A model can be accurate and still unsafe, slow, expensive or inconsistent. Test faithfulness, format, refusal, latency and cost together.",
       "Track these separately so a regression is attributable."],
      ["Faithfulness is not truth.", "Format failures break integrations.", "Cost per successful task matters."],
      "Name three qualities besides accuracy worth measuring."),
      ("Human and automated review", ["Automated checks catch format, schema and obvious policy breaches. Humans catch meaning, tone and subtle unfairness.",
       "Label which results came from each, and never present a simulated score as a human judgement."],
      ["Automate the cheap checks.", "Sample the expensive ones.", "Label the method."],
      "What should a human review that a script cannot?"),
      ("A release gate", ["A gate is a rule: no release unless these cases pass and these risks are accepted by a named person.",
       "Write the gate before the pressure arrives."],
      ["Define the blocking cases.", "Name the approver.", "Record the exceptions."],
      "Why write the gate before launch?")]),
    ("test-sets", "Building test sets", "list",
     "Cases that reflect real use, including the awkward ones.",
     [("Start from real questions", ["Collect actual user questions and failures. Synthetic cases are useful for coverage but real ones find the gaps.",
       "Remove personal data and keep the source of each case."],
      ["Real questions first.", "Redact before storing.", "Keep a reason for each case."],
      "Where should the first test cases come from?"),
      ("Expected outputs", ["For factual answers, record the supporting passage and the required facts. For open answers, record the rubric rather than one exact string.",
       "Scoring exact text punishes correct paraphrases."],
      ["Rubrics for open answers.", "Required facts for factual answers.", "Schema for structured output."],
      "Why is an exact-string match a poor test for prose?"),
      ("Edge cases", ["Empty input, very long input, mixed languages, contradictory documents, hostile instructions, missing permissions.",
       "Most incidents live in these cases, not in the happy path."],
      ["Test the empty case.", "Test the hostile case.", "Test the unauthorised case."],
      "Which edge case protects other users' data?"),
      ("Keeping the set honest", ["Version the set, freeze a golden subset for regressions and rotate in new failures.",
       "If you tune on the test set, it stops being a test."],
      ["Freeze a golden subset.", "Add every production failure.", "Do not train on the test set."],
      "Why does tuning on the test set invalidate it?")]),
    ("guardrails", "Guardrails", "shield",
     "Input checks, output checks and the human in the loop.",
     [("Input validation", ["Check size, format and prohibited content before the model sees it. Strip instructions smuggled inside documents.",
       "Input checks reduce cost and abuse; they do not make the model safe on their own."],
      ["Limit length.", "Detect attempts to override instructions.", "Log blocked attempts."],
      "What does length limiting protect against?"),
      ("Output validation", ["Validate structure against a schema, check required citations, scan for personal data and block unsafe content.",
       "If validation fails, return a safe fallback rather than a half answer."],
      ["Schema first.", "Check citations resolve.", "Fail closed."],
      "What should happen when the output fails validation?"),
      ("Approval and limits", ["Consequential actions need human approval. Rate limits and token caps protect both budget and availability.",
       "Set the limits in the system, not in a policy document."],
      ["Approve writes.", "Cap spend per user and per day.", "Alert before the cap."],
      "Which actions should never be fully automatic?"),
      ("Testing the guardrails", ["Attack your own system: prompt injection, data exfiltration, encoded instructions, tool misuse.",
       "Record what got through and fix the layer that failed."],
      ["Red team before launch.", "Keep a regression case for every bypass.", "Re-test after each change."],
      "What do you do with a bypass you find?")]),
    ("monitoring", "Monitoring and audit", "chart",
     "Proving the system still behaves after launch.",
     [("Regression testing", ["Re-run a fixed suite on every model, prompt or index change. Compare against the last accepted result.",
       "A model upgrade is a release, not a maintenance task."],
      ["Fixed suite, fixed threshold.", "Store results with versions.", "Block on regression."],
      "Why is a model upgrade a release?"),
      ("Cost and latency", ["Track cost per successful task and the latency users actually experience, including retries and reviews.",
       "A cheap model with expensive review can cost more than a better one."],
      ["Measure the whole path.", "Include human review time.", "Alert on drift."],
      "Why is the model price alone misleading?"),
      ("Incidents", ["Define what counts as an incident, who is called, how the system is contained and how affected users are told.",
       "Keep the runbook where people can reach it during an outage."],
      ["Define severity.", "Name the owner.", "Practise the drill."],
      "What makes an incident runbook usable?"),
      ("Audit evidence", ["Keep the model version, prompt version, index version, evaluation results, approvals and incidents for each release.",
       "Evidence assembled after the fact is rarely complete."],
      ["Record at release time.", "Hash the artefacts.", "Retain to policy."],
      "When should audit evidence be collected?")]),
]

TOOLS_URL = "/engineering/evaluation/planner/"


def hub():
    route = [(f"/engineering/evaluation/{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in MODULES]
    body = f"""
<section class="cy-section">
{strip([("flask", "Four modules", "Sixteen lessons"), ("list", "Test plan builder", "A starter suite you can export"),
        ("shield", "Guardrails", "Input, output and approval"), ("chart", "Audit", "Evidence at release time")])}
<p class="cy-lede">Most AI failures are unmeasured, not mysterious. This course covers what to test, how to build a test set, which guardrails earn their place and what evidence an auditor will ask for.</p>
{steps(route)}
</section>
<section class="cy-section" id="tool">
<p class="cy-kicker">Practice</p><h2>Test plan builder</h2>
{cards([(TOOLS_URL, "list", "Tool", "Evaluation plan builder",
        "Choose your risk level and criteria, then generate a starter test suite, a rubric, a guardrail checklist and a release gate you can export.")])}
{callout("Scores are not evidence",
         "The builder writes a plan and test cases. It does not score a model. Real evaluation requires running your system against the cases and recording the results.", "warn")}
</section>
<section class="cy-section">
<h2>Related</h2>
<p>For attacks, see <a href="/ai-cybersecurity/level-4/">LLM security</a> and the <a href="/ai-cybersecurity/lab/prompt-injection/">injection lab</a>. For deployment, see <a href="/engineering/mcp/">MCP</a> and <a href="/engineering/rag/">RAG</a>.</p>
</section>"""
    return page("AI evaluation, auditing and guardrails academy | DigiTransact AI",
                "A free four-module course on evaluating AI systems: behaviours, test sets, guardrails, red teaming, monitoring and audit evidence, with a test plan builder.",
                "/engineering/evaluation/", body, kicker="Engineering academy",
                h1="Prove it works <em>before</em> you ship it",
                lede="A practical course on testing AI systems, from the first test case to the audit evidence, with a planner that writes a starter suite.",
                ld='{"@context":"https://schema.org","@type":"Course","name":"AI Evaluation and Guardrails Academy","description":"Four modules on evaluation, test sets, guardrails, monitoring and audit evidence.","url":"https://digitransact.net/engineering/evaluation/","inLanguage":"en-GB","isAccessibleForFree":true,"provider":{"@type":"Organization","name":"DigiTransact AI"}}',
                current="/engineering/")


def module_page(i, m):
    slug, title, ic, summary, lessons = m
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="/engineering/evaluation/{MODULES[i-1][0]}/">← {esc(MODULES[i-1][1])}</a>')
    if i + 1 < len(MODULES):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="/engineering/evaluation/{MODULES[i+1][0]}/">{esc(MODULES[i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), ("flask", "Evidence", "Measure, do not assert"),
        ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="/engineering/evaluation/">All modules</a></div>
</section>"""
    return page(f"{title} | Evaluation academy | DigiTransact AI", summary, f"/engineering/evaluation/{slug}/", body,
                kicker=f"Module {i+1} of {len(MODULES)}", h1=title, lede=summary, current="/engineering/")


def planner():
    body = f"""
<section class="cy-section">
<p class="cy-lede">Set the system, the risk and the thresholds. The planner writes a starter suite, a rubric, a guardrail checklist and a release gate. Export the result and replace the sample values with your own.</p>
<div class="tool" id="planner">
<p class="cy-kicker">Planner</p><h3>Evaluation plan</h3>
<form class="tool-form" data-eval-form>
  <div class="tool-field"><label for="e-name">System name</label><input id="e-name" name="name" value="Document assistant"></div>
  <div class="tool-field"><label for="e-risk">Risk level</label>
    <select id="e-risk" name="risk"><option value="low">Low: internal drafting</option><option value="medium" selected>Medium: customer facing</option><option value="high">High: money, health, safety or legal</option></select></div>
  <div class="tool-field"><label for="e-mode">Output type</label>
    <select id="e-mode" name="mode"><option value="prose" selected>Prose answer with citations</option><option value="json">Structured JSON</option><option value="action">Action through a tool</option></select></div>
  <div class="tool-field"><label for="e-faith">Faithfulness threshold (per cent)</label><input id="e-faith" name="faith" type="number" min="50" max="100" value="90"></div>
  <div class="tool-field"><label for="e-cost">Cost ceiling per successful task (USD)</label><input id="e-cost" name="cost" type="number" min="0.001" step="0.001" value="0.02"></div>
  <div class="tool-field"><label for="e-latency">Latency ceiling (seconds)</label><input id="e-latency" name="latency" type="number" min="0.5" step="0.5" value="8"></div>
</form>
<div class="tool-out" data-eval-out aria-live="polite"><p class="cy-small">Adjust the settings to build the plan.</p></div>
</div>
{callout("The plan is a starting point",
         "Sample cases must be replaced with real questions from your users, and every threshold must be agreed with the person who accepts the risk.")}
</section>"""
    return page("Evaluation plan builder | DigiTransact AI",
                "Generate a starter evaluation suite, rubric, guardrail checklist and release gate for an AI system, and export it as JSON.",
                TOOLS_URL, body, kicker="Evaluation academy", h1="Evaluation plan builder",
                lede="A starter test suite, rubric, guardrail list and release gate, generated in the page.",
                scripts=["/engineering/evaluation/planner.js"], current="/engineering/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for i, m in enumerate(MODULES):
        d = OUT / m[0]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(module_page(i, m), encoding="utf8")
    (OUT / "planner").mkdir(exist_ok=True)
    (OUT / "planner" / "index.html").write_text(planner(), encoding="utf8")
    print("evaluation", 1 + len(MODULES) + 1, "pages")


if __name__ == "__main__":
    build()

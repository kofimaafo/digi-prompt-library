import json
from pathlib import Path
from shell import *
import data_micro
import data_micro2
import data_micro3
import data_micro4
import data_micro5
import data_micro6
import data_micro7

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "micro-courses"
OUT.mkdir(exist_ok=True)

OUTLINES = data_micro.OUTLINES
FULL = {c["id"]: c for c in (data_micro.TRADERS, data_micro2.TEACHERS, data_micro2.CYBER)}
for _m in (data_micro3, data_micro4, data_micro5, data_micro6, data_micro7):
    for _c in _m.COURSES:
        assert _c["id"] not in FULL, _c["id"]
        FULL[_c["id"]] = _c
for _cid, _c in FULL.items():
    assert _cid in [o[0] for o in data_micro.OUTLINES], _cid
    assert len(_c["days"]) == 7, (_cid, len(_c["days"]))
CATS = [
    ("business", "Business and entrepreneurship"),
    ("education", "Education"),
    ("agriculture", "Agriculture"),
    ("media", "Media"),
    ("finance", "Finance"),
    ("trade", "Trade and procurement"),
    ("people", "People and HR"),
    ("public", "Public service"),
    ("leadership", "Leadership"),
    ("security", "Security"),
    ("technical", "Technical"),
    ("creative", "Creative"),
]


def meta(cid):
    return next(o for o in OUTLINES if o[0] == cid)


def quiz_block(day_no, qs):
    out = ['<div class="edu-quiz" data-quiz>']
    for qi, (q, opts, correct, reason) in enumerate(qs, 1):
        name = f"q{day_no}-{qi}"
        out.append(f'<div class="edu-q"><p>{esc(q)}</p>')
        for oi, o in enumerate(opts):
            out.append(f'<label class="edu-opt"><input type="radio" name="{name}" value="{oi}" '
                       f'data-correct="{1 if oi == correct else 0}"><span>{esc(o)}</span></label>')
        out.append(f'<p class="edu-feedback" data-reason="{esc(reason)}" hidden></p></div>')
    out.append("</div>")
    return "".join(out)


def day_panel(cid, n, d, first):
    prompts = "".join(
        f'<li><span>{esc(p)}</span><button type="button" class="cy-btn" data-copy="{esc(p)}">Copy prompt</button></li>'
        for p in d["prompts"])
    body = "".join(f"<p>{esc(p)}</p>" for p in d["body"])
    return f"""<section class="edu-day" id="{cid}-day-{n}" data-day-panel="{n}"{' hidden' if not first else ''}>
<p class="cy-kicker">Day {n} of 7</p><h3>{esc(d['t'])}</h3>
<p><strong>Objective.</strong> {esc(d['objective'])}</p>
{body}
<p><strong>Example.</strong> {esc(d['example'])}</p>
<h4>Three prompts to use</h4><ul class="edu-prompts">{prompts}</ul>
<h4>Assignment</h4><p>{esc(d['task'])}</p>
<h4>Knowledge check</h4>{quiz_block(n, d['quiz'])}
<h4>Action</h4><p>{esc(d['action'])}</p>
<h4>Recap</h4><p>{esc(d['recap'])}</p>
<div class="edu-complete">
  <button type="button" class="cy-btn cy-btn-primary" data-micro-mark="{n}">Mark day {n} complete</button>
  <span class="cy-small" data-micro-mark-note="{n}"></span>
</div>
</section>"""


def course_page(cid):
    oid, title, cat, ic, audience, day_titles = meta(cid)
    full = FULL.get(cid)
    cat_label = dict(CATS).get(cat, cat)
    if not full:
        items = "".join(f"<li><strong>Day {n}.</strong> {esc(t)}</li>" for n, t in enumerate(day_titles, 1))
        body = f"""
<section class="cy-section">
{strip([("clock", "Seven days", "10 to 20 minutes a day"), ("phone", "Phone first", "Written for a small screen"),
        ("book", "Outline ready", "Full lesson text in production")])}
<p class="cy-lede">{esc(audience)}</p>
<h2>The seven days</h2>
<ol class="edu-daylist">{items}</ol>
{callout("This course is outlined, not yet written",
         "The seven-day structure is set. Lesson text, prompts and checks are being written and will appear here. No placeholder content is shown in the meantime.", "warn")}
<div class="cy-actions"><a class="cy-btn cy-btn-primary" href="/micro-courses/">Browse written courses</a>
<a class="cy-btn" href="mailto:im@digitransact.net?subject=Micro-course%20request%20{cid}">Ask for this course first</a></div>
</section>"""
        return page(f"{title} | Micro-courses | DigiTransact AI", f"Seven-day micro-course outline: {title}.",
                    f"/micro-courses/{cid}/", body, kicker=f"{cat_label} · seven days", h1=title,
                    lede=audience, current="/micro-courses/")

    tabs = "".join(
        f'<button type="button" class="edu-tab" role="tab" id="tab-{cid}-{n}" aria-controls="{cid}-day-{n}" '
        f'aria-selected="{"true" if n == 1 else "false"}" data-tab="{n}">Day {n}</button>'
        for n in range(1, 8))
    panels = "".join(day_panel(cid, n, d, n == 1) for n, d in enumerate(full["days"], 1))
    day1 = full["days"][0]
    chat = f"""<div class="edu-chat" aria-label="WhatsApp-style preview">
<div class="edu-chat-head">{icon("phone")}<span>DigiTransact AI · Day 1</span></div>
<div class="edu-chat-body">
<div class="edu-bubble">Welcome to {esc(title)}. Today: {esc(day1['t']).lower()}.<time>07:00</time></div>
<div class="edu-bubble">Objective: {esc(day1['objective'])}<time>07:00</time></div>
<div class="edu-bubble">Try this prompt: {esc(day1['prompts'][0][:140])}…<time>07:01</time></div>
<div class="edu-bubble user">Done. I will send my answer.<time>07:12</time></div>
<div class="edu-bubble">Good. Assignment: {esc(day1['task'])}<time>07:12</time></div>
</div></div>"""
    body = f"""
<section class="cy-section">
{strip([("clock", "Seven days", "10 to 20 minutes a day"), ("phone", "Phone first", "Short days, copy-ready prompts"),
        ("check-circle", "Self-checked", "Three questions per day"), ("download", "Printable", "Print or save as PDF")])}
<div class="cy-progress" data-progress><span data-progress-bar style="width:0%"></span></div>
<p class="cy-small" data-progress-text>0 of 7 days complete in this browser.</p>
<div class="edu-tabs" role="tablist" aria-label="Choose a day">{tabs}</div>
{panels}
<div class="edu-actions no-print">
  <button type="button" class="cy-btn" data-prev>Previous day</button>
  <button type="button" class="cy-btn" data-next>Next day</button>
  <button type="button" class="cy-btn" data-print>Print or save as PDF</button>
  <button type="button" class="cy-btn" data-reset>Reset progress</button>
</div>
<p class="edu-feedback" data-done-note hidden></p>
{callout("How this course runs",
         "One day at a time, on a phone. Each day has an objective, an example, three copy-ready prompts, an assignment and three questions. Progress is stored in this browser only.", "ok")}
</section>
<section class="cy-section no-print">
<p class="cy-kicker">On WhatsApp</p><h2>What the messages look like</h2>
<div class="edu-grid-2">{chat}
<div><p>This is a preview, not a live WhatsApp connection. The browser course works without any messaging integration. A WhatsApp channel would need approved templates, opt-in consent and opt-out handling before it could send a single message.</p>
<ul class="edu-points"><li>Consent recorded before the first message.</li><li>One lesson a day, at the time the learner chooses.</li>
<li>Opt out at any time, honoured on the next message.</li><li>No learner data in the message text.</li></ul></div></div>
</section>"""
    ld = json.dumps({
        "@context": "https://schema.org", "@type": "Course", "name": title,
        "description": audience, "url": f"https://digitransact.net/micro-courses/{cid}/",
        "inLanguage": "en-GB", "isAccessibleForFree": True,
        "provider": {"@type": "Organization", "name": "DigiTransact AI"},
        "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online",
                              "courseWorkload": "PT15M"}}, ensure_ascii=False)
    return page(f"{title} | Seven-day micro-course | DigiTransact AI", f"{audience} A free seven-day micro-course with daily prompts, assignments and checks.",
                f"/micro-courses/{cid}/", body, kicker=f"{cat_label} · seven days", h1=title, lede=audience,
                ld=ld, scripts=["/micro-courses/micro.js"], current="/micro-courses/")


def hub():
    groups = []
    for key, label in CATS:
        items = [o for o in OUTLINES if o[2] == key]
        if not items:
            continue
        lis = []
        for cid, title, cat, ic, audience, days in items:
            state = "ready" if cid in FULL else "outline"
            tag = "Full course" if state == "ready" else "Outline"
            lis.append(f'<li><a class="cy-card" href="/micro-courses/{cid}/">{icon(ic)}'
                       f'<span class="edu-badge" data-state="{state}">{tag}</span>'
                       f'<strong>{esc(title)}</strong><span>{esc(audience)}</span></a></li>')
        groups.append(f'<h2 id="{key}">{esc(label)}</h2><ul class="cy-grid">{"".join(lis)}</ul>')
    ready = [o for o in OUTLINES if o[0] in FULL]
    body = f"""
<section class="cy-section">
{strip([("phone", "25 courses", "Seven days each, written for a phone"),
        ("clock", "10 to 20 minutes a day", "Short enough for a lunch break"),
        ("check-circle", f"{len(ready)} of 25 written in full", "Lesson text, prompts and checks"),
        ("globe", "Free, no registration", "Progress stays in your browser")])}
<p class="cy-lede">Each course runs for seven days. Every day has one objective, one example, three copy-ready prompts, one assignment and three questions. Read on the site, or print the week and work offline.</p>
{callout("All twenty-five are written",
         "Every course has seven days of lesson text, three prompts, an assignment and three questions. Nothing is padded, and every prompt is meant to be copied and edited.", "ok")}
</section>
<section class="cy-section">
{''.join(groups)}
</section>
<section class="cy-section">
<h2>Go deeper by sector</h2>
<p>Two professional paths extend the same topics with sector tools. <a href="/agribusiness/">AI for agribusiness</a> covers crop health, farm economics and advisory at scale. <a href="/banking/">AI for banking and mobile money</a> covers fraud triage, affordability and compliance.</p>
</section>
<section class="cy-section">
<h2>How the week is built</h2>
{flow(["Objective", "Explanation", "Example", "Three prompts", "Assignment", "Three questions", "Recap"])}
<p>Each day takes 10 to 20 minutes. The prompts are written to be copied into any assistant, with placeholders in curly brackets that you replace with your own facts.</p>
</section>"""
    return page("Seven-day AI micro-courses for phones | DigiTransact AI",
                "Twenty-five free seven-day micro-courses for traders, teachers, farmers, journalists, finance staff and public servants, written for a phone screen.",
                "/micro-courses/", body, kicker="Micro-courses",
                h1="One week. One skill. <em>One phone.</em>",
                lede="Short professional courses built for limited data, limited time and a basic smartphone. Free, no registration, progress kept locally.",
                current="/micro-courses/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for cid, *_ in OUTLINES:
        d = OUT / cid
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(course_page(cid), encoding="utf8")
    print("micro-courses", len(OUTLINES) + 1, "pages;", len(FULL), "full")


if __name__ == "__main__":
    build()

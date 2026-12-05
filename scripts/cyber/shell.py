"""Shared shell and components for the DigiTransact AI Cybersecurity Academy.

Static pages are generated so that every lesson, link and breadcrumb stays consistent.
Run python scripts/cyber/build.py from the repository root.
"""
from datetime import date
from html import escape as html_escape

BASE = "https://digitransact.net"
ROOT = "/ai-cybersecurity"
REVIEWED = date(2026, 12, 5)
REVIEWED_TEXT = f"{REVIEWED.day} {REVIEWED.strftime('%B %Y')}"

ICONS = {
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "shield-check": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
    "radar": '<path d="M19.07 4.93A10 10 0 1 0 4.93 19.07"/><path d="M12 12 4 4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="M2 12h2"/><path d="M20 12h2"/><circle cx="12" cy="12" r="3"/>',
    "key": '<circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 8.1-8.1"/><path d="m16 7 3 3"/><path d="m19 4 2 2"/>',
    "bug": '<path d="m8 2 1.5 1.5"/><path d="M14.5 3.5 16 2"/><path d="M9 7.5a3 3 0 0 1 6 0v6a3 3 0 0 1-6 0z"/><path d="M12 7.5V2"/><path d="M5 11h4"/><path d="M15 11h4"/><path d="M5 16h4"/><path d="M15 16h4"/><path d="m6 20 2-2"/><path d="m18 20-2-2"/>',
    "lock": '<rect width="18" height="11" x="3" y="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "network": '<rect x="16" y="16" width="6" height="6" rx="1"/><rect x="2" y="16" width="6" height="6" rx="1"/><rect x="9" y="2" width="6" height="6" rx="1"/><path d="M5 16v-2a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v2"/><path d="M12 12V8"/>',
    "brain": '<path d="M12 5a3 3 0 0 0-3 3v9a3 3 0 0 0 6 0V8a3 3 0 0 0-3-3z"/><path d="M9 12H6a3 3 0 0 1 0-6h1"/><path d="M15 12h3a3 3 0 0 0 0-6h-1"/>',
    "alert": '<path d="m21.7 18-8-14a2 2 0 0 0-3.4 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.7-3z"/><path d="M12 9v4"/><path d="M12 17h.01"/>',
    "check": '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.9 4.9 1.4 1.4"/><path d="m17.7 17.7 1.4 1.4"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.3 17.7-1.4 1.4"/><path d="m19.1 4.9-1.4 1.4"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>',
    "arrow": '<path d="M5 12h14"/><path d="m13 6 6 6-6 6"/>',
    "layers": '<path d="m12 2 9 5-9 5-9-5 9-5z"/><path d="m3 12 9 5 9-5"/><path d="m3 17 9 5 9-5"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9"/><path d="M16 3.1a4 4 0 0 1 0 7.8"/>',
    "file": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="M8 13h8"/><path d="M8 17h5"/>',
    "terminal": '<path d="m4 17 6-6-6-6"/><path d="M12 19h8"/>',
}


def icon(name, cls=""):
    body = ICONS[name]
    extra = f' class="{cls}"' if cls else ""
    return (
        f'<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" '
        f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
        f'stroke-linejoin="round"{extra}>{body}</svg>'
    )


def theme_toggle():
    return (
        '<button type="button" class="cy-toggle" data-theme-toggle aria-label="Colour mode: switch theme">'
        + icon("sun", "sun") + icon("moon", "moon") + "<span>Colour mode</span></button>"
    )


NAV = [
    ("/ai-cybersecurity/", "Academy"),
    ("/ai-cybersecurity/#levels", "Levels"),
    ("/ai-cybersecurity/#practice", "Labs"),
    ("/ai-cybersecurity/prompts/", "Prompts"),
    ("/ai-cybersecurity/tools/", "Tools"),
    ("/ai-cybersecurity/assessment/", "Assess"),
    ("/ai-cybersecurity/glossary/", "Glossary"),
    ("/ai-cybersecurity/policy/", "Policies"),
]


def page(path, title, description, main, active="", jsonld="", wide=False, scripts=()):
    """Full HTML document. path is the site-relative route, e.g. /ai-cybersecurity/."""
    canonical = BASE + path
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>'
        for href, label in NAV
    )
    ld = f'<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    extra_scripts = "".join(f'<script defer src="{src}"></script>\n' for src in scripts)
    wrap = "wrap wide" if wide else "wrap"
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html_escape(title)}</title>
<meta name="description" content="{html_escape(description)}">
<link rel="canonical" href="{canonical}">
<link rel="icon" type="image/svg+xml" href="/assets/brand/logo.svg">
<meta property="og:type" content="article">
<meta property="og:site_name" content="DigiTransact AI Learning Centre">
<meta property="og:title" content="{html_escape(title)}">
<meta property="og:description" content="{html_escape(description)}">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/vibe-coding/academy.css">
<link rel="stylesheet" href="/ai-cybersecurity/cyber.css">
<script defer src="/ai-cybersecurity/cyber.js"></script>
{extra_scripts}
{ld}
</head>
<body>
<a class="vc-skip" href="#main">Skip to main content</a>
<header class="vc-bar cy-bar">
  <a href="/">DigiTransact AI Learning Centre</a>
  <nav aria-label="Cybersecurity Academy">{nav}</nav>
  {theme_toggle()}
</header>
<main class="{wrap}" id="main">
{main}
</main>
<footer class="cy-foot">
  <p><strong>DigiTransact AI Cybersecurity Academy</strong> · Learn AI. Secure AI. Defend Your Organisation.</p>
  <p>Simulations use synthetic events and fictional organisations. Nothing here targets a real system. Last reviewed {REVIEWED_TEXT}. <a href="/privacy">Privacy</a> · <a href="/">Learning Centre</a></p>
</footer>
</body>
</html>
"""


def lesson_block(lesson, level_id, index):
    lid = f"{level_id}-{lesson['slug']}"
    opts = "".join(
        f'<label><input type="radio" name="{lid}" value="{i}"> {html_escape(opt)}</label>'
        for i, opt in enumerate(lesson["check"]["a"])
    )
    takes = "".join(f"<li>{html_escape(t)}</li>" for t in lesson["take"])
    paras = "".join(f"<p>{html_escape(p)}</p>" for p in lesson["body"])
    return f"""<details class="cy-lesson" id="{lesson['slug']}" data-lesson="{lid}">
<summary><span class="cy-dot" aria-hidden="true"></span><span>{index}. {html_escape(lesson['title'])}<br><small>{html_escape(lesson['deck'])}</small></span><span aria-hidden="true">⌄</span></summary>
<div class="cy-body">
{paras}
<div class="cy-take"><strong>Take away</strong><ul>{takes}</ul></div>
<div class="cy-check" data-check="{lid}" data-answer="{lesson['check']['correct']}" data-yes="{html_escape(lesson['check'].get('yes', 'Correct. ' + lesson['take'][0]))}" data-no="{html_escape(lesson['check'].get('no', 'Not this one. Re-read the take away and try again.'))}">
<fieldset><legend>Check yourself: {html_escape(lesson['check']['q'])}</legend>{opts}</fieldset>
<p class="cy-feedback" role="status"></p>
</div>
<div class="cy-done"><button type="button" data-mark>Mark as done</button> <span class="cy-note" data-save-note></span></div>
</div>
</details>"""


def level_page(level):
    lessons = "".join(lesson_block(l, level["id"], i + 1) for i, l in enumerate(level["lessons"]))
    total = len(level["lessons"])
    strip = "".join(
        f'<li>{icon(s["icon"])}<div><b>{html_escape(s["title"])}</b><span>{html_escape(s["text"])}</span></div></li>'
        for s in level["strip"]
    )
    prev_next = []
    if level.get("prev"):
        p = level["prev"]
        prev_next.append(f'<a class="cy-btn" href="{p[1]}">← {html_escape(p[0])}</a>')
    if level.get("next"):
        n = level["next"]
        prev_next.append(f'<a class="cy-btn cy-btn-primary" href="{n[1]}">{html_escape(n[0])} {icon("arrow")}</a>')
    jsonld = (
        '{"@context":"https://schema.org","@type":"LearningResource",'
        f'"name":"{level["title"]}","description":"{level["description"]}",'
        f'"url":"{BASE}{level["path"]}","inLanguage":"en-GB","isAccessibleForFree":true,'
        '"provider":{"@type":"Organization","name":"DigiTransact AI"}}'
    )
    breadcrumb = (
        '{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":['
        f'{{"@type":"ListItem","position":1,"name":"Home","item":"{BASE}/"}},'
        f'{{"@type":"ListItem","position":2,"name":"Cybersecurity Academy","item":"{BASE}/ai-cybersecurity/"}},'
        f'{{"@type":"ListItem","position":3,"name":"{level["short"]}","item":"{BASE}{level["path"]}"}}]}}'
    )
    frameworks = ""
    if level.get("frameworks"):
        rows = "".join(
            f'<tr><th scope="row"><a href="{url}" rel="noopener">{html_escape(name)}</a></th><td>{html_escape(note)}</td></tr>'
            for name, note, url in level["frameworks"]
        )
        frameworks = (
            '<section class="cy-section" id="frameworks"><h2>Frameworks and law you will meet</h2>'
            '<p class="cy-lede">Plain-English summaries, each linked to the primary source. Read the source before you rely on a summary, and check the current version.</p>'
            f'<table class="cy-table"><caption class="cy-note">Primary sources, checked {REVIEWED_TEXT}</caption>'
            '<thead><tr><th scope="col">Framework</th><th scope="col">What it is for</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></section>'
        )
    main = f"""<nav aria-label="Breadcrumb"><a href="/">Home</a> · <a href="/ai-cybersecurity/">Cybersecurity Academy</a> · <span>{html_escape(level['short'])}</span></nav>
<p class="vc-kicker">{html_escape(level['kicker'])}</p>
<h1>{html_escape(level['title'])}</h1>
<p class="cy-deck">{html_escape(level['description'])}</p>
<p class="cy-note">Suggested study time: {level['hours']} hours, including the lesson checks.</p>
<ul class="cy-strip" data-reveal>{strip}</ul>
<div class="cy-progress">
  <div class="cy-bar-outer"><div class="cy-bar-in" data-progress-bar="{total}"></div></div>
  <p><span data-progress-count>0</span> of {total} lessons marked done in this level. Progress stays in this browser.</p>
</div>
<section class="cy-section">
<h2>Lessons</h2>
<p class="cy-lede">Open a lesson, read the short explanation, then answer the check. Each lesson links onward at the bottom of the level.</p>
{lessons}
</section>
{frameworks}
<nav class="cy-actions" aria-label="Level navigation">{''.join(prev_next)}</nav>"""
    return page(level["path"], level["title"] + " | Cybersecurity Academy", level["description"], main, active="/ai-cybersecurity/", jsonld=jsonld + breadcrumb)

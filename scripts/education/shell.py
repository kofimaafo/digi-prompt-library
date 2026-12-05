"""Shared shell for the DigiTransact AI Education Centre expansion.

Reuses the academy design tokens (/vibe-coding/academy.css) and the
cybersecurity component library (/ai-cybersecurity/cyber.css) so the new
sections look like the rest of the Learning Centre.
"""
from datetime import date
from html import escape as esc

BASE = "https://digitransact.net"
REVIEWED = date(2026, 12, 5)
REVIEWED_TEXT = f"{REVIEWED.day} {REVIEWED.strftime('%B %Y')}"

ICONS = {
    "cpu": '<rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/><path d="M9 2v2M15 2v2M9 20v2M15 20v2M2 9h2M2 15h2M20 9h2M20 15h2"/>',
    "hard-drive": '<line x1="22" y1="12" x2="2" y2="12"/><path d="M5.45 5.11 2 12v6a2 2 0 0 0 2 2h16a2 2 0 0 0 2-2v-6l-3.45-6.89A2 2 0 0 0 16.76 4H7.24a2 2 0 0 0-1.79 1.11z"/><line x1="6" y1="16" x2="6.01" y2="16"/><line x1="10" y1="16" x2="10.01" y2="16"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" y1="15" x2="12" y2="3"/>',
    "wallet": '<path d="M20 12V8H6a2 2 0 0 1 0-4h12v4"/><path d="M4 6v12a2 2 0 0 0 2 2h14v-4"/><path d="M18 12a2 2 0 0 0 0 4h4v-4z"/>',
    "globe": '<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>',
    "book": '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>',
    "layers": '<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>',
    "check": '<polyline points="20 6 9 17 4 12"/>',
    "check-circle": '<path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/>',
    "arrow": '<line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/>',
    "play": '<polygon points="6 3 20 12 6 21 6 3"/>',
    "chart": '<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>',
    "server": '<rect x="2" y="2" width="20" height="8" rx="2"/><rect x="2" y="14" width="20" height="8" rx="2"/><line x1="6" y1="6" x2="6.01" y2="6"/><line x1="6" y1="18" x2="6.01" y2="18"/>',
    "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>',
    "mic": '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="22"/>',
    "image": '<rect x="3" y="3" width="18" height="18" rx="2"/><circle cx="8.5" cy="8.5" r="1.5"/><polyline points="21 15 16 10 5 21"/>',
    "video": '<polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2"/>',
    "graduation": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/>',
    "map": '<polygon points="1 6 1 22 8 18 16 22 23 18 23 2 16 6 8 2 1 6"/><line x1="8" y1="2" x2="8" y2="18"/><line x1="16" y1="6" x2="16" y2="22"/>',
    "phone": '<rect x="5" y="2" width="14" height="20" rx="2"/><line x1="12" y1="18" x2="12.01" y2="18"/>',
    "search": '<circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "users": '<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "building": '<rect x="4" y="2" width="16" height="20" rx="2"/><path d="M9 22v-4h6v4"/><path d="M8 6h.01M16 6h.01M8 10h.01M16 10h.01M8 14h.01M16 14h.01"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.48 19 2c1 2 2 4.18 2 8 0 5.5-4.78 10-10 10Z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>',
    "banknote": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2"/><path d="M6 12h.01M18 12h.01"/>',
    "truck": '<rect x="1" y="3" width="15" height="13"/><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>',
    "newspaper": '<path d="M4 22h16a2 2 0 0 0 2-2V4a2 2 0 0 0-2-2H8a2 2 0 0 0-2 2v16a2 2 0 0 1-2 2Zm0 0a2 2 0 0 1-2-2v-9c0-1.1.9-2 2-2h2"/><path d="M18 14h-8M15 18h-5M10 6h8v4h-8V6Z"/>',
    "briefcase": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
    "bot": '<rect x="3" y="8" width="18" height="12" rx="2"/><circle cx="12" cy="14" r="1"/><path d="M12 8V4M8 4h8"/><path d="M7 20v-2M17 20v-2"/>',
    "database": '<ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M3 5v14a9 3 0 0 0 18 0V5"/><path d="M3 12a9 3 0 0 0 18 0"/>',
    "flask": '<path d="M9 3h6v5l4 9a2 2 0 0 1-1.8 3H6.8A2 2 0 0 1 5 17l4-9V3z"/><path d="M8 3h8"/>',
    "wrench": '<path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"/>',
    "compass": '<circle cx="12" cy="12" r="10"/><polygon points="16.24 7.76 14.12 14.12 7.76 16.24 9.88 9.88 16.24 7.76"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M6.3 17.7l-1.4 1.4M19.1 4.9l-1.4 1.4"/>',
    "moon": '<path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9z"/>',
    "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    "refresh": '<polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/>',
    "spark": '<path d="M12 2v4M12 18v4M4.9 4.9l2.8 2.8M16.3 16.3l2.8 2.8M2 12h4M18 12h4M6.3 17.7l-1.4 1.4M19.1 4.9l-1.4 1.4"/>',
    "list": '<line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/>',
    "award": '<circle cx="12" cy="8" r="6"/><path d="M15.5 12.9 17 22l-5-3-5 3 1.5-9.1"/>',
}

NAV = [
    ("Local AI", "/local-ai/"),
    ("Country packs", "/country-packs/"),
    ("Micro-courses", "/micro-courses/"),
    ("Engineering", "/engineering/"),
    ("Creative", "/visual/"),
    ("Advisor", "/advisor/"),
    ("Answers", "/answers/learn-ai/"),
    ("Prompt library", "/prompts/"),
]


def icon(name, cls=""):
    path = ICONS.get(name, ICONS["spark"])
    c = f' class="{cls}"' if cls else ""
    return (f'<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" '
            f'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round"{c}>{path}</svg>')


def header(current):
    items = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if current == href else ""}>{esc(label)}</a>'
        for label, href in NAV)
    return f"""<header class="vc-bar cy-bar">
  <a href="/">DigiTransact AI Learning Centre</a>
  <nav aria-label="Education Centre">{items}<a href="/ai-cybersecurity/">Cyber academy</a></nav>
  <button type="button" class="cy-toggle" data-theme-toggle aria-label="Colour mode: switch theme">{icon("sun", "sun")}{icon("moon", "moon")}<span>Colour mode</span></button>
</header>"""


def footer(label):
    return f"""<footer class="cy-foot">
  <p><strong>{esc(label)}</strong> · DigiTransact AI Education Centre</p>
  <p>Free to read, no registration. Progress is stored in your browser only. Last reviewed {REVIEWED_TEXT}. <a href="/privacy">Privacy</a> · <a href="/">Learning Centre</a></p>
</footer>"""


def page(title, description, path, body, *, ld="", scripts=(), current=None, kicker="", h1="", lede="",
         wide=False):
    """Render a full page. body is the main content after the hero."""
    url = BASE + path
    head_ld = f'<script type="application/ld+json">{ld}</script>' if ld else ""
    extra = "".join(f'<script defer src="{s}"></script>' for s in scripts)
    hero = ""
    if h1:
        hero = f"""<section class="cy-hero"><p class="cy-kicker">{esc(kicker)}</p><h1>{h1}</h1>
<p class="cy-deck">{lede}</p></section>"""
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/svg+xml" href="/assets/brand/logo.svg">
<meta property="og:type" content="article">
<meta property="og:site_name" content="DigiTransact AI Education Centre">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/vibe-coding/academy.css">
<link rel="stylesheet" href="/ai-cybersecurity/cyber.css">
<link rel="stylesheet" href="/education/edu.css">
<script defer src="/ai-cybersecurity/cyber.js"></script>
{extra}
{head_ld}
</head>
<body>
<a class="vc-skip" href="#main">Skip to main content</a>
{header(current or path)}
<main id="main"{' class="cy-wrap edu-wide"' if wide else ' class="cy-wrap"'}>
{hero}
{body}
</main>
{footer(title.split('|')[0].strip())}
</body>
</html>
"""


def strip(items):
    out = "".join(f'<li>{icon(i)}<div><b>{esc(t)}</b><span>{esc(d)}</span></div></li>' for i, t, d in items)
    return f'<ul class="cy-strip">{out}</ul>'


def cards(items):
    """items: (href, icon, tag, title, text)"""
    out = "".join(
        f'<li><a class="cy-card" href="{href}">{icon(i)}<span class="cy-tag">{esc(tag)}</span>'
        f'<strong>{esc(t)}</strong><span>{esc(x)}</span></a></li>'
        for href, i, tag, t, x in items)
    return f'<ul class="cy-grid">{out}</ul>'


def steps(items):
    """items: (href, title, note, meta)"""
    out = []
    for n, (href, t, note, meta) in enumerate(items, 1):
        out.append(f"""<li><a class="cy-step" href="{href}"><span class="cy-num">{n}</span>
<span><strong>{esc(t)}</strong><small>{esc(note)}</small></span>
<span class="cy-arrow">{esc(meta)}</span></a></li>""")
    return f'<ol class="cy-map">{"".join(out)}</ol>'


def flow(items):
    return '<ul class="cy-flow">' + "".join(f"<li>{esc(i)}</li>" for i in items) + "</ul>"


def callout(title, body, kind="note"):
    return f'<div class="cy-callout cy-callout-{kind}"><strong>{esc(title)}</strong><p>{body}</p></div>'


def table(caption, headers, rows, note=""):
    head = "".join(f"<th scope=\"col\">{esc(h)}</th>" for h in headers)
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    n = f'<p class="cy-small">{note}</p>' if note else ""
    return (f'<div class="cy-table-wrap"><table class="cy-table"><caption>{esc(caption)}</caption>'
            f"<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>{n}")


def lesson(num, title, paragraphs, bullets=(), check="", anchor=""):
    ps = "".join(f"<p>{p}</p>" for p in paragraphs)
    bl = ""
    if bullets:
        bl = '<ul class="edu-points">' + "".join(f"<li>{b}</li>" for b in bullets) + "</ul>"
    ch = f'<p class="edu-check"><strong>Check yourself.</strong> {check}</p>' if check else ""
    a = f' id="{anchor}"' if anchor else ""
    return f"""<article class="edu-lesson"{a}>
<p class="cy-kicker">Lesson {num}</p><h3>{title}</h3>{ps}{bl}{ch}</article>"""

"""Learning path advisor and portfolio builder."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]

ADVISOR = (ROOT / "advisor")
PORTFOLIO = (ROOT / "portfolio")
ADVISOR.mkdir(exist_ok=True)
PORTFOLIO.mkdir(exist_ok=True)


def advisor_page():
    roles = [("entrepreneur", "Business owner or trader"), ("teacher", "Teacher or lecturer"),
             ("student", "Student"), ("it", "IT or security professional"), ("manager", "Manager or executive"),
             ("public", "Public servant"), ("creator", "Journalist or content creator"), ("jobseeker", "Changing career")]
    goals = [("understand", "Understand AI properly"), ("work", "Use AI in my daily work"),
             ("build", "Build tools and automations"), ("secure", "Defend systems and data"),
             ("lead", "Lead AI adoption"), ("teach", "Teach or train others"), ("earn", "Earn with AI skills")]
    exp = [("none", "None yet"), ("chat", "I use chatbots"), ("build", "I build with AI"), ("engineer", "I engineer systems")]
    time = [("low", "Under an hour"), ("mid", "1 to 3 hours"), ("high", "3 to 8 hours"), ("max", "More than 8 hours")]
    countries = [("ghana", "Ghana"), ("nigeria", "Nigeria"), ("kenya", "Kenya"), ("uk", "United Kingdom"),
                 ("us", "United States"), ("other", "Elsewhere")]
    devices = [("phone", "A basic phone"), ("smartphone", "A smartphone"), ("laptop", "A laptop")]

    def opts(items, name):
        return "".join(f'<label class="edu-opt"><input type="radio" name="{name}" value="{v}"'
                       f'{" checked" if i == 0 else ""}><span>{esc(t)}</span></label>'
                       for i, (v, t) in enumerate(items))

    body = f"""
<section class="cy-section">
<p class="cy-lede">Eight questions. The advice is generated in this page from the courses that already exist, so every recommendation is a real link, not a sales pitch.</p>
<form class="tool" data-adv-form>
<div class="tool-field"><label>What do you do?</label>{opts(roles, 'role')}</div>
<div class="tool-field"><label>What do you want first?</label>{opts(goals, 'goal')}</div>
<div class="tool-field"><label>Experience with AI</label>{opts(exp, 'exp')}</div>
<div class="tool-field"><label>Time each week</label>{opts(time, 'time')}</div>
<div class="tool-field"><label>Country</label>{opts(countries, 'country')}</div>
<div class="tool-field"><label>Main device</label>{opts(devices, 'device')}</div>
</form>
<div class="tool-out" data-adv-out aria-live="polite"><p class="cy-small">Change an answer to update the roadmap.</p></div>
<div class="edu-actions"><button type="button" class="cy-btn" data-adv-print>Print the roadmap</button></div>
{callout("What this does not do",
         "It does not create an account, store your answers on a server or issue a certificate. The roadmap is generated locally and disappears when you clear the page.")}
</section>"""
    return page("Learning path advisor | DigiTransact AI",
                "Answer eight questions and get a free learning roadmap across the cybersecurity, local AI, micro-course and engineering academies.",
                "/advisor/", body, kicker="Guidance", h1="Where should <em>you</em> start?",
                lede="Eight questions, one honest route through the Learning Centre.",
                scripts=["/advisor/advisor.js"], current="/advisor/")


def portfolio_page():
    body = f"""
<section class="cy-section">
<p class="cy-lede">Record the projects you finish, the tools you used and the prompts that worked. Everything stays in this browser, and you can export or print it as a portfolio.</p>
<div class="tool" id="portfolio">
<p class="cy-kicker">Your record</p><h3>Add a project</h3>
<form class="tool-form" data-pf-form>
  <div class="tool-field"><label for="p-title">Project title</label><input id="p-title" name="title" maxlength="80" placeholder="Farm advisory SMS prototype"></div>
  <div class="tool-field"><label for="p-course">Course or path</label><input id="p-course" name="course" maxlength="80" placeholder="AI for Agricultural Extension Officers"></div>
  <div class="tool-field" style="grid-column:1/-1"><label for="p-problem">Problem addressed</label><input id="p-problem" name="problem" maxlength="160" placeholder="Farmers were not getting timely pest warnings"></div>
  <div class="tool-field" style="grid-column:1/-1"><label for="p-desc">What you built</label><textarea id="p-desc" name="desc" rows="3" maxlength="600" style="min-height:5rem;padding:.5rem;border:1px solid var(--line);border-radius:.4rem;background:var(--paper);color:var(--ink);font:inherit"></textarea></div>
  <div class="tool-field"><label for="p-tools">Tools used, comma separated</label><input id="p-tools" name="tools" maxlength="120" placeholder="WhatsApp, ChatGPT, Google Sheets"></div>
  <div class="tool-field"><label for="p-skills">Skills demonstrated, comma separated</label><input id="p-skills" name="skills" maxlength="120" placeholder="Prompt design, data cleaning, testing"></div>
  <div class="tool-field" style="grid-column:1/-1"><label for="p-prompt">Best prompt</label><textarea id="p-prompt" name="prompt" rows="2" maxlength="400" style="min-height:4rem;padding:.5rem;border:1px solid var(--line);border-radius:.4rem;background:var(--paper);color:var(--ink);font:inherit"></textarea></div>
  <div class="tool-field"><label for="p-date">Completion date</label><input id="p-date" name="date" type="date"></div>
</form>
<div class="edu-actions"><button type="button" class="cy-btn cy-btn-primary" data-pf-add>Add to portfolio</button>
<button type="button" class="cy-btn" data-pf-export>Export JSON</button>
<button type="button" class="cy-btn" data-pf-markdown>Download Markdown</button>
<button type="button" class="cy-btn" data-pf-print>Print</button></div>
<p class="edu-feedback" data-pf-note hidden></p>
<div class="tool-out" data-pf-out aria-live="polite"><p class="cy-small">No projects yet. Add one above.</p></div>
</div>
{callout("Before you share it",
         "A portfolio can contain employer or client information. Review it before sending, and only include work you are allowed to disclose. Nothing is published by this page.", "warn")}
</section>"""
    return page("Portfolio builder | DigiTransact AI",
                "Record finished projects, the tools and prompts used, and export or print a portfolio. Stored in your browser only.",
                "/portfolio/", body, kicker="Your work", h1="A portfolio you <em>actually finish</em>",
                lede="Record the project, the problem, the prompts and the evidence. Export it when you need it.",
                scripts=["/portfolio/portfolio.js"], current="/portfolio/")


(ADVISOR / "index.html").write_text(advisor_page(), encoding="utf8")
(PORTFOLIO / "index.html").write_text(portfolio_page(), encoding="utf8")
print("learner 2 pages")

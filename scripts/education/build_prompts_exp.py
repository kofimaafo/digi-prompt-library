"""Prompt library expansion, batch 1 of 6: 60 prompts across the new academies."""
from pathlib import Path
from shell import *
import data_prompts2
import data_prompts3
import data_prompts4
import data_prompts5
import data_prompts6
import data_prompts7
import data_prompts8
import data_prompts9
import data_prompts10
import data_prompts11
import data_prompts12
import data_prompts13

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "prompts"
OUT.mkdir(exist_ok=True)

# (title, category, prompt, variables)
P = [
    ("Local hardware sizing", "Local AI", "I have {RAM} GB of RAM and {VRAM} GB of video memory. I want to run a {SIZE}B model at {QUANT}. Tell me whether it fits, what to expect in speed, and which quantisation you would choose.", "RAM, VRAM, SIZE, QUANT"),
    ("Model licence check", "Local AI", "Summarise the licence terms for {MODEL}. State commercial use, redistribution, user thresholds and anything I must display. Quote the terms you rely on.", "MODEL"),
    ("Deployment runbook", "Local AI", "Write a deployment runbook for {TOOL} on {OS}. Include prerequisites, install, model pull, service start, health check, backup and how to roll back.", "TOOL, OS"),
    ("Data flow map", "Local AI", "Map the data flow for a local AI assistant serving {USERS} staff. Show where prompts, logs, backups and telemetry go, and where data could leave the network.", "USERS"),
    ("Offline field kit", "Local AI", "Design an offline AI kit for a field office with {DEVICE} and no internet for {DAYS} days. List models, storage, power and update steps.", "DEVICE, DAYS"),
    ("Privacy claim review", "Local AI", "Review this claim: '{CLAIM}'. Identify what it assumes about telemetry, logs, staff access and backups, and rewrite it accurately.", "CLAIM"),
    ("Cost comparison", "Local AI", "Compare hosted and local costs for {TOKENS} million tokens a month. Show hardware, power, maintenance and break-even, with assumptions listed.", "TOKENS"),
    ("Model evaluation set", "Local AI", "Write ten test questions for {USE_CASE} that would expose a weak local model. Include one question the corpus cannot answer.", "USE_CASE"),
    ("Image prompt, product", "Visual", "Write an image prompt for {PRODUCT} on {SURFACE}, {LIGHT}, {LENS}, {RATIO}. Avoid text, logos and reflections that misrepresent the product.", "PRODUCT, SURFACE, LIGHT, LENS, RATIO"),
    ("Character sheet", "Visual", "Write a reusable character description for {CHARACTER} that keeps age, build, hair, clothing and distinguishing features consistent across images.", "CHARACTER"),
    ("Storyboard six frames", "Visual", "Turn this brief into six storyboard frames: {BRIEF}. For each, give the shot, the action, the audio and the duration.", "BRIEF"),
    ("Negative list", "Visual", "List the artefacts likely in {SUBJECT} images and write a negative prompt that reduces them without flattening the style.", "SUBJECT"),
    ("Shot list", "Visual", "Build a shot list for a {DURATION}-second video about {TOPIC}. Include angle, movement, duration and continuity notes.", "DURATION, TOPIC"),
    ("Rights check", "Visual", "List the rights questions to settle before using this generated image in {CONTEXT}: {DESCRIPTION}. Cover likeness, style, platform terms and disclosure.", "CONTEXT, DESCRIPTION"),
    ("Local context prompt", "Visual", "Rewrite this image prompt so the setting reads as {PLACE}: {PROMPT}. Name architecture, clothing, signage and light.", "PLACE, PROMPT"),
    ("Brand consistency", "Visual", "Create a one-page visual rule set for {BRAND}: palette, type, framing, light and what must never appear.", "BRAND"),
    ("Video prompt", "Visual", "Write a video prompt for a {DURATION}-second shot of {SUBJECT} with {MOVE}. Include lighting, lens and continuity instructions.", "DURATION, SUBJECT, MOVE"),
    ("Caption pass", "Audio", "Split this transcript into subtitles of two lines, about 42 characters each, and give timings at {CPS} characters per second: {TEXT}", "CPS, TEXT"),
    ("Voice direction", "Audio", "Write text-to-speech direction for this script: {SCRIPT}. Specify voice, pace, pauses and how to read names and figures.", "SCRIPT"),
    ("Pronunciation list", "Audio", "List the names, places and terms in this script that a synthesiser is likely to mispronounce, with phonetic guidance: {SCRIPT}", "SCRIPT"),
    ("Podcast run of show", "Audio", "Plan a {MINUTES}-minute episode on {TOPIC}: segments, timings, questions, and where to place the call to action.", "MINUTES, TOPIC"),
    ("Transcript correction", "Audio", "Compare this transcript with the notes and list corrections by type: names, numbers, jargon, punctuation: {TRANSCRIPT}", "TRANSCRIPT"),
    ("Dubbing plan", "Audio", "Plan a dubbing workflow for {SOURCE} to {TARGET}. Include translation, timing, recording, native review and disclosure.", "SOURCE, TARGET"),
    ("Localisation test", "Audio", "Write five test sentences that would reveal whether {LANGUAGE} speech recognition and synthesis handle real usage, including a name and a number.", "LANGUAGE"),
    ("Consent script", "Audio", "Draft a voice-cloning consent script covering purpose, scope, duration, withdrawal and deletion.", ""),
    ("Audio rights check", "Audio", "List the rights to clear before publishing this audio piece: {DESCRIPTION}. Separate voice, music, script and platform terms.", "DESCRIPTION"),
    ("Farm budget", "Agribusiness", "Build a budget for {CROP} on {AREA} acres using these costs: {COSTS}. Show cost per kilogram, break-even price and margin.", "CROP, AREA, COSTS"),
    ("Crop diagnosis questions", "Agribusiness", "A farmer reports {SYMPTOMS} on {CROP}. List possible causes and the field checks that would distinguish them. Do not recommend a treatment yet.", "SYMPTOMS, CROP"),
    ("Advisory message", "Agribusiness", "Write a 60-word SMS advisory for {CROP} farmers about {ISSUE}. One action, one time, plain language.", "CROP, ISSUE"),
    ("Extension training plan", "Agribusiness", "Plan a 60-minute session for extension officers on {TOPIC}, with practice and a one-page handout.", "TOPIC"),
    ("Loan file checklist", "Banking", "List the documents a lender needs for {LOAN_TYPE}, and the questions each document answers.", "LOAN_TYPE"),
    ("Fraud case note", "Banking", "Write a case note for this alert: {ALERT}. Include facts, checks, decision options and what must not be concluded yet.", "ALERT"),
    ("Credit memo", "Banking", "Draft a credit memo for {REQUEST}. Separate verified figures from projections and name the risks and mitigants.", "REQUEST"),
    ("Customer decline letter", "Banking", "Write a decline letter for {PRODUCT} that gives the reason, the evidence and the appeal route, in plain language.", "PRODUCT"),
    ("Dispute reply", "Banking", "Draft a reply to this dispute: {CASE}. State what happened, what will happen, and when.", "CASE"),
    ("AML summary", "Banking", "Summarise these alerts for an analyst: {ALERTS}. Rank by risk and say what to check before escalating.", "ALERTS"),
    ("Landed cost sheet", "Supply chain", "Build a landed cost sheet for {GOODS} from {ORIGIN} to {DESTINATION}. Name every line and the source of each rate.", "GOODS, ORIGIN, DESTINATION"),
    ("Customs description", "Supply chain", "Write a customs description for {PRODUCT} using material, function and model. Avoid brand names and marketing language.", "PRODUCT"),
    ("Shipment checklist", "Supply chain", "Create a shipment checklist for {ROUTE} with owners, dates and the documents required at each step.", "ROUTE"),
    ("Supplier comparison", "Supply chain", "Compare these suppliers on landed cost, terms, quality risk and lead time: {SUPPLIERS}. Recommend, with reasons.", "SUPPLIERS"),
    ("Delay communication", "Supply chain", "Write a message to a buyer about a {DAYS}-day delay on {SHIPMENT}. Give the cause, the new date and the mitigation.", "DAYS, SHIPMENT"),
    ("Claim verification plan", "Journalism", "A claim says {CLAIM}. List the primary documents, the people to ask and the checks that would confirm or refute it.", "CLAIM"),
    ("Synthetic media questions", "Journalism", "List the questions to answer before publishing this clip: {CLIP}. Cover provenance, first appearance and a request for the original.", "CLIP"),
    ("Correction notice", "Journalism", "Draft a correction for this error: {ERROR}. State what was wrong, what is right and the date.", "ERROR"),
    ("Interview question set", "Journalism", "Write twelve questions for {SUBJECT} that ask for dates, figures and documents, with follow-ups.", "SUBJECT"),
    ("Headline check", "Journalism", "Write five headlines for this story and mark any that overclaim: {STORY}", "STORY"),
    ("Executive one-pager", "Executive", "Write a one-page AI strategy for {ORGANISATION}: objectives, three use cases, owners, spend, measures and decision dates.", "ORGANISATION"),
    ("Vendor questions", "Executive", "Write fifteen due diligence questions for an AI vendor, covering failure data, data handling, evaluation, liability and exit.", ""),
    ("ROI scenarios", "Executive", "Build base, downside and upside cases for {INVESTMENT}. State assumptions and the stop rule.", "INVESTMENT"),
    ("Board update", "Executive", "Write a quarterly board update on AI: systems live, incidents, spend, evaluation quality and decisions needed.", ""),
    ("AI register entry", "Executive", "Write a register entry for {SYSTEM}: owner, purpose, data, evaluation, risk, review date.", "SYSTEM"),
    ("Workforce task map", "Executive", "Map five roles to tasks and mark each as assisted, automated or unchanged. Add the training each change needs.", ""),
    ("Study plan", "Learning", "I have {WEEKS} weeks and {HOURS} hours a week to learn {TOPIC}. Build a plan with weekly tests.", "WEEKS, HOURS, TOPIC"),
    ("Explain simply", "Learning", "Explain {CONCEPT} three ways: to a beginner, to a practitioner, and to an examiner. Then ask me three questions.", "CONCEPT"),
    ("Portfolio entry", "Learning", "Turn these notes into a portfolio entry with problem, approach, tools, evidence and what I would do differently: {NOTES}", "NOTES"),
    ("Feedback on my draft", "Learning", "Review this draft against the question and list what is missing before I submit: {DRAFT}", "DRAFT"),
    ("Course outline", "Learning", "Draft a four-week course outline for {AUDIENCE} on {TOPIC}, with objectives, practice and assessment.", "AUDIENCE, TOPIC"),
    ("Assessment rubric", "Learning", "Write a rubric for {TASK} with four criteria, three levels and observable descriptors.", "TASK"),
    ("Micro-course day", "Learning", "Write one day of a seven-day course on {TOPIC}: objective, explanation, example, three prompts, assignment and three questions.", "TOPIC"),
    ("Deployment security review", "Engineering", "Review this deployment plan for prompt injection, data leakage, tool permissions and logging gaps: {PLAN}", "PLAN"),
]

P = P + data_prompts2.P2 + data_prompts3.P3 + data_prompts4.P4 + data_prompts5.P5 + data_prompts6.P6 + data_prompts7.P7 + data_prompts8.P8 + data_prompts9.P9 + data_prompts10.P10 + data_prompts11.P11 + data_prompts12.P12 + data_prompts13.P13

CATS = []
for _, c, _, _ in P:
    if c not in CATS:
        CATS.append(c)


def hub():
    chips = "".join(f'<button type="button" class="cy-chip" data-cat="{esc(c)}">{esc(c)}</button>' for c in ["All"] + CATS)
    items = []
    for i, (t, c, prompt, vars_) in enumerate(P, 1):
        items.append(f"""<li class="pr-prompt" data-cat="{esc(c)}" data-text="{esc((t + ' ' + prompt).lower())}">
<p class="pr-cat">{esc(c)} · {i:02d}</p><h3>{esc(t)}</h3>
<pre class="pr-body" tabindex="0">{esc(prompt)}</pre>
{f'<p class="pr-var">Variables: {esc(vars_)}</p>' if vars_ else ''}
<button type="button" class="cy-btn" data-copy="{esc(prompt)}">Copy prompt</button></li>""")
    body = f"""
<section class="cy-section">
{strip([("layers", f"{len(P)} prompts", "The full library, written not padded"), ("search", "Search and filter", "By category, in the page"),
        ("check-circle", "Copy ready", "Curly brackets mark what you replace"), ("refresh", "Checked by script", "No duplicate titles or prompts")])}
<p class="cy-lede">Original prompts for the new academies. Replace anything in curly brackets with your own facts, and check the output before using it.</p>
<div class="edu-actions">
  <label class="cy-small" for="pr-search">Search</label>
  <input id="pr-search" type="search" placeholder="Search title or prompt" style="min-height:44px;padding:.45rem .6rem;border:1px solid var(--line);border-radius:.4rem;background:var(--paper);color:var(--ink);max-width:22rem">
</div>
<div class="edu-chiprow" data-chips>{chips}</div>
<p class="cy-small" data-count>{len(P)} prompts shown.</p>
<p class="cy-small">Producing an image, video or audio piece? The <a href="/visual/studio/">visual studio</a> and the <a href="/audio/studio/">audio studio</a> turn a brief into a shot list, storyboard timings and a timed run sheet.</p>
<ul class="cy-grid" data-list>{''.join(items)}</ul>
</section>"""
    return page(f"Prompt library: {len(P)} prompts | DigiTransact AI",
                f"{len(P)} original prompts for local AI, visual, audio, agribusiness, banking, supply chain, journalism, executive and engineering work.",
                "/prompts/", body, kicker="Prompt library", h1="Prompts you can <em>use today</em>",
                lede=f"{len(P)} prompts across the new academies, each with variables you replace.",
                scripts=["/prompts/prompts.js"], current="/prompts/")


(OUT / "index.html").write_text(hub(), encoding="utf8")
print("prompts", len(P), "entries, 1 page")

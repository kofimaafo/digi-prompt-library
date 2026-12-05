"""AI voice, music and audio localisation academy."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "audio"
OUT.mkdir(exist_ok=True)

LANGS = ["Twi", "Ga", "Ewe", "Dagbani", "Hausa", "Yoruba", "Igbo", "Swahili", "Amharic", "Oromo", "African Pidgin varieties"]

MODULES = [
    ("fundamentals", "Audio fundamentals", "mic",
     "Sample rate, loudness, rooms and what actually makes a recording usable.",
     [("Sample rate, depth and channels", ["Sample rate is how often the waveform is measured; bit depth is how precisely each measurement is stored. Speech at 44.1 or 48 kHz, 16 or 24 bit, is plenty.",
       "Mono is fine for a single voice. Stereo matters for music and for a sense of place."],
      ["48 kHz for video work.", "Mono voice is easier to edit.", "Keep a lossless master."],
      "Why record a single voice in mono?"),
      ("Loudness, not volume", ["Perceived loudness is measured in LUFS. Podcasts and social video each have a target; mastering for one and publishing to another sounds wrong.",
       "Aim for a consistent integrated loudness and a peak ceiling below clipping."],
      ["Match the platform's loudness target.", "Leave headroom.", "Normalise at the end, not the start."],
      "Why normalise at the end?"),
      ("Rooms and microphones", ["A quiet room with soft surfaces beats an expensive microphone in a bare one. Echo and background hum are harder to fix than a dull tone.",
       "Record a few seconds of room tone for every session."],
      ["Kill echo before buying gear.", "Record room tone.", "Keep the microphone off-axis for plosives."],
      "What is room tone for?"),
      ("Formats and files", ["WAV for masters, MP3 or AAC for delivery, and a consistent naming scheme so you can find the right take.",
       "Keep the original recording. Every processed version is derived."],
      ["WAV master, compressed delivery.", "Name takes by date and version.", "Never edit the only copy."],
      "Which file should you keep as the master?")]),
    ("transcription", "Transcription and captions", "list",
     "Turning speech into text people can trust and read.",
     [("Speech to text", ["Recognition is good on clean speech and weaker on accents, code-switching and background noise. Whisper and whisper.cpp are common local options.",
       "Always compare the transcript with the audio before publishing a quote."],
      ["Check names and numbers first.", "Keep timestamps.", "Correct against the audio, not the guess."],
      "What should you check first in a transcript?"),
      ("Speakers and diarisation", ["Diarisation labels who spoke when. It is a guess, and it fails when voices are similar or overlap.",
       "Label speakers yourself on any recording that will be quoted."],
      ["Verify each speaker turn.", "Mark unclear segments.", "Do not publish an unverified attribution."],
      "Why verify diarisation before quoting?"),
      ("Subtitles that can be read", ["Caption lines have a length and a reading-speed limit. Two lines, around 42 characters each, and roughly 15 to 20 characters per second is a workable default.",
       "Break at natural phrase boundaries, not mid-thought."],
      ["Two lines maximum.", "Break on sense.", "Keep captions inside safe areas."],
      "What makes a caption unreadable?"),
      ("Correcting a transcript", ["Fix names, numbers, jargon and punctuation. Keep a note of what you changed and why.",
       "If a quote changes meaning, you cannot call it a quote."],
      ["Log corrections.", "Do not smooth away meaning.", "Keep the raw transcript."],
      "When does correcting become misquoting?")]),
    ("voice", "Voice production", "spark",
     "Synthesis, recording and the podcast chain.",
     [("Text to speech", ["Synthesis is fast and consistent, and it still mispronounces names, numbers and local terms. Give it a pronunciation list and check the output.",
       "Pace matters more than voice choice: slower reads sound more credible."],
      ["Write numbers as words.", "Provide pronunciations.", "Listen to the whole file."],
      "What should you give the synthesiser besides the script?"),
      ("Voiceover scripts", ["A voiceover script is written for the ear: short sentences, one idea per line, breath marks, and numbers spelled out.",
       "Read it aloud and cut what you stumble on."],
      ["Short sentences.", "Mark breaths.", "Spell out figures."],
      "Why mark breaths in a script?"),
      ("Podcasts and interviews", ["Plan segments with times, prepare questions, record room tone and keep a backup. Edit for clarity, not for perfection.",
       "Levels and room tone do more for perceived quality than heavy processing."],
      ["Plan segment timings.", "Record a backup.", "Cut filler, keep meaning."],
      "What improves perceived quality most?"),
      ("Restoration and noise reduction", ["Reduction tools remove hiss and hum but also eat consonants. Use the minimum setting and compare before and after.",
       "If the recording is unusable, re-record rather than over-process."],
      ["Use the least processing that works.", "Check consonants after.", "Keep the untreated copy."],
      "What is lost when noise reduction is too strong?")]),
    ("localisation", "Localisation, consent and rights", "globe",
     "Dubbing and translation across African languages, honestly.",
     [("Support varies by language", ["Recognition, translation and voice quality differ per language and change often. Twi, Ga, Ewe and Dagbani have far less support than English or Swahili.",
       "Check each language separately on the platform you intend to use, on the day you use it."],
      ["Test with real sentences.", "Do not assume a listed language works well.", "Record what you tested."],
      "Why test each language separately?"),
      ("Dubbing workflow", ["Translate, adapt for timing, record or synthesise, then have a native speaker review. Machine translation alone rarely preserves idiom.",
       "Keep subtitles and audio consistent, or viewers notice."],
      ["Native review is mandatory.", "Adapt for timing.", "Keep a glossary."],
      "Who must review a dubbed track?"),
      ("Voice cloning and consent", ["A clone needs explicit, recorded permission from the speaker, with scope and duration. It is not implied by an existing recording.",
       "Never clone a public figure for endorsement or satire without clear legal advice."],
      ["Written consent.", "Defined scope and end date.", "Withdraw means delete."],
      "What does consent for cloning need to state?"),
      ("Disclosure and rights", ["Label synthetic voice where a listener could be misled. Music and voice rights sit with composers, performers and libraries, not with the tool.",
       "Check the platform's commercial terms and your local law."],
      ["Label synthetic voice.", "Check music rights.", "Keep licences on file."],
      "Which rights sit outside the AI tool?")]),
]

TOOLS_URL = "/audio/studio/"


def hub():
    route = [(f"/audio/{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in MODULES]
    body = f"""
<section class="cy-section">
{strip([("mic", "Four modules", "Sixteen lessons"), ("list", "Three audio tools", "Script, captions, localisation plan"),
        ("globe", "Eleven languages named", "Tested, not assumed"), ("lock", "Consent first", "Cloning and disclosure")])}
<p class="cy-lede">A practical course on transcription, voiceover, podcasting and multilingual delivery, written for people working across African languages.</p>
{steps(route)}
</section>
<section class="cy-section" id="tools">
<p class="cy-kicker">Practice</p><h2>Audio production studio</h2>
{cards([(TOOLS_URL, "mic", "Studio", "Script, captions and localisation",
        "Turn a script into a voiceover plan, split a transcript into timed subtitles, and generate a localisation checklist per language.")])}
</section>
<section class="cy-section">
<h2>Next</h2>
<p>If you also produce the visuals, the <a href="/visual/">visual and video storytelling academy</a> covers prompts, storyboards and rights.</p>
</section>
<section class="cy-section" id="languages">
<p class="cy-kicker">Languages</p><h2>What we teach you to check</h2>
<p>{esc(', '.join(LANGS))}.</p>
{callout("We do not claim support",
         "Speech recognition, translation and voice generation support differs by language, by platform and by month. The course teaches you to test support for your language and to use human transcription, translation and review where machine support is weak.", "warn")}
</section>"""
    return page("AI voice, music and audio localisation academy | DigiTransact AI",
                "A free four-module course on AI audio: transcription, captions, voiceover, podcasting, localisation across African languages, consent and disclosure, with three tools.",
                "/audio/", body, kicker="Audio academy", h1="Sound that <em>travels</em>",
                lede="Transcription, voiceover and localisation, built around human review rather than machine claims.",
                ld='{"@context":"https://schema.org","@type":"Course","name":"AI Voice and Audio Localisation Academy","description":"Four modules on AI audio, transcription, captions, voiceover, localisation, consent and disclosure.","url":"https://digitransact.net/audio/","inLanguage":"en-GB","isAccessibleForFree":true,"provider":{"@type":"Organization","name":"DigiTransact AI"}}',
                current="/audio/")


def module_page(i, m):
    slug, title, ic, summary, lessons = m
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="/audio/{MODULES[i-1][0]}/">← {esc(MODULES[i-1][1])}</a>')
    if i + 1 < len(MODULES):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="/audio/{MODULES[i+1][0]}/">{esc(MODULES[i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), ("mic", m[3], "Short reads"), ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="/audio/">All modules</a></div>
</section>"""
    return page(f"{title} | Audio academy | DigiTransact AI", summary, f"/audio/{slug}/", body,
                kicker=f"Module {i+1} of {len(MODULES)}", h1=title, lede=summary, current="/audio/")


def studio():
    body = f"""
<section class="cy-section">
<p class="cy-lede">Three tools in one page. Write a voiceover plan, split a transcript into timed subtitles and build a localisation checklist; estimate what a dub does to the running time; then build a recording run sheet with clock times. Nothing is uploaded and no voice is generated here.</p>
<div class="tool" id="script">
<p class="cy-kicker">Tool one</p><h3>Voiceover and caption builder</h3>
<form class="tool-form" data-vo-form>
  <div class="tool-field" style="grid-column:1/-1"><label for="a-text">Script or transcript</label>
    <textarea id="a-text" name="text" rows="6" style="min-height:8rem;padding:.5rem;border:1px solid var(--line);border-radius:.4rem;background:var(--paper);color:var(--ink);font:inherit">Welcome to the market update. Tomato prices rose this week in Kumasi. Traders report strong demand from restaurants, and supply is steady. We will check again next Friday.</textarea></div>
  <div class="tool-field"><label for="a-voice">Voice direction</label>
    <select id="a-voice" name="voice"><option selected>warm, measured, mid pace</option><option>bright and energetic, faster</option><option>calm and authoritative, slower</option><option>conversational, informal</option></select></div>
  <div class="tool-field"><label for="a-cps">Reading speed (characters per second)</label><input id="a-cps" name="cps" type="number" min="8" max="25" value="15"></div>
  <div class="tool-field"><label for="a-lang">Target language</label>
    <select id="a-lang" name="lang"><option>English</option><option>Twi</option><option>Ga</option><option>Ewe</option><option>Dagbani</option><option>Hausa</option><option>Yoruba</option><option>Igbo</option><option>Swahili</option><option>Amharic</option><option>Oromo</option><option>Pidgin</option></select></div>
</form>
<div class="tool-out" data-vo-out aria-live="polite"><p class="cy-small">Edit the script to build the outputs.</p></div>
</div>
<div class="tool" id="dubbing">
<p class="cy-kicker">Tool two</p><h3>Dub length estimator</h3>
<form class="tool-form" data-dl-form>
  <div class="tool-field"><label for="d-mins">Source duration, minutes</label><input id="d-mins" name="mins" type="number" min="0" max="600" value="3"></div>
  <div class="tool-field"><label for="d-secs">Seconds</label><input id="d-secs" name="secs" type="number" min="0" max="59" value="0"></div>
  <div class="tool-field"><label for="d-expansion">Expansion assumption (per cent)</label><input id="d-expansion" name="expansion" type="number" min="0" max="60" value="15"></div>
  <div class="tool-field"><label for="d-tolerance">Overrun you can accept (per cent)</label><input id="d-tolerance" name="tolerance" type="number" min="0" max="30" value="5"></div>
  <div class="tool-field"><label for="d-lang">Target language</label>
    <select id="d-lang" name="lang"><option>English</option><option>Twi</option><option>Ga</option><option>Ewe</option><option>Dagbani</option><option>Hausa</option><option>Yoruba</option><option>Igbo</option><option>Swahili</option><option>Amharic</option><option>Oromo</option><option>French</option><option>Arabic</option><option>Pidgin</option></select></div>
</form>
<div class="tool-out" data-dl-out aria-live="polite"><p class="cy-small">Change a value to estimate the dubbed length.</p></div>
</div>
<div class="tool" id="session">
<p class="cy-kicker">Tool three</p><h3>Session plan builder</h3>
<form class="tool-form" data-sp-form>
  <div class="tool-field"><label for="p-start">Start time</label><input id="p-start" name="start" type="time" value="09:00"></div>
  <div class="tool-field"><label for="p-segments">Segments</label><input id="p-segments" name="segments" type="number" min="1" max="12" value="4"></div>
  <div class="tool-field"><label for="p-segmin">Minutes per segment</label><input id="p-segmin" name="segMin" type="number" min="5" max="120" value="25"></div>
  <div class="tool-field"><label for="p-buffer">Buffer between segments (minutes)</label><input id="p-buffer" name="buffer" type="number" min="0" max="60" value="10"></div>
  <div class="tool-field"><label for="p-guests">Guests</label><input id="p-guests" name="guests" type="number" min="0" max="8" value="2"></div>
</form>
<div class="tool-out" data-sp-out aria-live="polite"><p class="cy-small">Change a value to rebuild the run sheet.</p></div>
</div>
{callout("No voice is generated",
         "This page writes the plan and the subtitle file. Generating audio needs a platform and, for a real person's voice, recorded consent. Always have a native speaker review a localised track.", "warn")}
<p class="cy-small">Need a starting point? Search the <a href="/prompts/">600-prompt library</a> for caption, dubbing and session prompts.</p>
</section>"""
    return page("Audio production studio | DigiTransact AI",
                "Build a voiceover plan, timed SRT subtitles, a localisation checklist, a dub length estimate and a recording run sheet, in the browser.",
                TOOLS_URL, body, kicker="Audio academy", h1="Audio production studio",
                lede="Script, subtitles, dub timing and a run sheet.", scripts=["/audio/studio.js"], current="/audio/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for i, m in enumerate(MODULES):
        d = OUT / m[0]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(module_page(i, m), encoding="utf8")
    (OUT / "studio").mkdir(exist_ok=True)
    (OUT / "studio" / "index.html").write_text(studio(), encoding="utf8")
    print("audio", 1 + len(MODULES) + 1, "pages")


if __name__ == "__main__":
    build()

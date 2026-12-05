"""AI visual and video storytelling academy."""
from pathlib import Path
from shell import *

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "visual"
OUT.mkdir(exist_ok=True)

PLATFORMS = [
    ("Midjourney", "https://www.midjourney.com/", "Image generation", "Blocks automated checks; open in a browser"),
    ("Adobe Firefly", "https://firefly.adobe.com/", "Image and video generation", "Adobe account"),
    ("Ideogram", "https://ideogram.ai/", "Image generation with text rendering", "Free tier available"),
    ("Leonardo AI", "https://leonardo.ai/", "Image generation", "Blocks automated checks"),
    ("Runway", "https://runwayml.com/", "Video generation and editing", "Account required"),
    ("Kling AI", "https://klingai.com/", "Video generation", "Account required"),
    ("Luma AI", "https://lumalabs.ai/", "Video and 3D capture", "Account required"),
    ("Pika", "https://pika.art/", "Short video generation", "Account required"),
    ("Canva", "https://www.canva.com/", "Design with generated assets", "Blocks automated checks"),
]

MODULES = [
    ("fundamentals", "How image and video models work", "image",
     "What the model responds to, and where your control actually sits.",
     [("Prompts are not commands", ["An image model is trained on pairs of images and descriptions. Your prompt steers it toward a region of that training, not toward an exact specification.",
       "That is why the same prompt returns different results and why small wording changes matter more than length."],
      ["Specific nouns beat adjectives.", "The model does not know your brand.", "Variation is normal, not failure."],
      "Why does the same prompt produce different images?"),
      ("Aspect, resolution and framing", ["Aspect ratio changes composition, not just cropping. A square image pushes the subject to the centre; a wide frame invites context.",
       "Generate at the ratio you will publish. Cropping a wide image into a portrait usually loses the subject."],
      ["Choose the ratio before you generate.", "Do not upscale a bad composition.", "Leave space for text overlays."],
      "Why decide the aspect ratio before generating?"),
      ("Seeds, references and consistency", ["A seed fixes the starting noise, which helps reproduce a look. Reference images carry style or identity more reliably than words.",
       "Neither guarantees consistency across many images. Plan for review and replacement."],
      ["Keep the seed with the prompt.", "Use references for character and style.", "Expect drift across a set."],
      "What does a seed actually fix?"),
      ("Video adds time", ["Video models generate frames with implied motion. You control the shot, the camera move and the duration, but not the physics.",
       "Short shots are more reliable than long ones. Build a sequence from several clips rather than one long take."],
      ["One idea per shot.", "Keep clips short.", "Check hands, text and reflections."],
      "Why build a sequence from short clips?")]),
    ("prompting", "Visual prompt craft", "layers",
     "Subject, light, lens, style and what to leave out.",
     [("The five-part prompt", ["Write the subject and action, the setting, the light, the lens or style, and the render intent. Add negatives separately.",
       "A prompt is a brief, not a poem. Concrete nouns and spatial words do most of the work."],
      ["Subject first, style last.", "Name the light direction.", "Say what you do not want."],
      "Which part of a prompt carries the composition?"),
      ("Light is the cheapest upgrade", ["Soft window light, hard midday sun, rim light and overcast skies produce recognisably different images.",
       "If an image looks wrong, change the light before changing the model."],
      ["Describe direction, quality and time of day.", "Avoid 'beautiful lighting'.", "Match the light across a set."],
      "What should replace the word beautiful?"),
      ("Character and brand consistency", ["Write a fixed character sheet: age range, build, hair, clothing, distinguishing features. Reuse it word for word.",
       "Use reference images where the platform supports them, and accept that small differences will remain."],
      ["Keep a character sheet in your notes.", "Lock wardrobe and palette.", "Review every frame before publishing."],
      "What belongs in a character sheet?"),
      ("Negatives and failure modes", ["Models add text, extra fingers, warped reflections and impossible geometry. List the failures you keep seeing as negatives.",
       "Check the image at full size before you accept it. Thumbnails hide the damage."],
      ["Name the artefacts you see.", "Reject, do not repair, when possible.", "Inspect at 100 per cent."],
      "Why inspect at full size?")]),
    ("production", "Production workflow", "video",
     "From a client brief to a shot list, stills and a cut.",
     [("Brief, then storyboard", ["A brief states the audience, the message, the format and the deadline. A storyboard turns it into frames with a purpose.",
       "Draw six to twelve frames. Each frame needs one line of action and one line of audio."],
      ["One message per video.", "Storyboard before generating.", "Agree the format with the client."],
      "What does each storyboard frame need?"),
      ("Shot lists and continuity", ["A shot list names the angle, the subject, the duration and the transition. Continuity keeps wardrobe, light and props consistent.",
       "Number the shots and keep them in one place; generation is chaotic without a list."],
      ["Number every shot.", "Record lens and light per shot.", "Check continuity between clips."],
      "Why number the shots?"),
      ("Product and brand assets", ["Product shots need a clean background, consistent light and a true colour match. Generate variations, then retouch the chosen one.",
       "For brand assets, lock the palette and typeface before generating anything."],
      ["Match the real product colour.", "Keep a palette file.", "Do not let the model invent packaging."],
      "What must never be invented in a product image?"),
      ("Editing and delivery", ["Edit for the platform: duration, captions, safe areas, file size. Social video is watched without sound more often than with it.",
       "Export at the platform's recommended ratio and check the first three seconds."],
      ["Burn in captions.", "Check safe areas.", "Test on a phone."],
      "Why check the first three seconds?")]),
    ("rights", "Rights, consent and disclosure", "shield",
     "What you may use, what you must say, and what to check first.",
     [("Copyright is not one rule", ["Copyright varies by country, and platform terms add their own conditions. Owning a generated file is not the same as owning the style or the likeness in it.",
       "This is orientation, not legal advice. Check your jurisdiction and the platform terms."],
      ["Read the terms for commercial use.", "Keep records of what you generated.", "Get advice for high-value work."],
      "Why is platform terms not the end of the question?"),
      ("Likeness and consent", ["Generating a recognisable person without consent is a legal and ethical risk, and several jurisdictions now regulate deepfakes explicitly.",
       "Use synthetic people for fictional work, and written consent for real ones."],
      ["No real faces without consent.", "Do not imply endorsement.", "Keep consent records."],
      "What does consent cover in a campaign?"),
      ("Disclosure", ["Label synthetic images and video where the audience could be misled, especially in news, advertising and public information.",
       "A caption is cheap; a correction is not."],
      ["Label where it matters.", "Do not present synthetic as documentary.", "Keep the label visible."],
      "When is a label required?"),
      ("Working with African contexts", ["Generated images default to Western scenes. Specify setting, clothing, architecture and language on signage to avoid generic output.",
       "Better results come from local reference images you have the right to use."],
      ["Name the place and the detail.", "Use local references with permission.", "Check cultural accuracy with someone local."],
      "Why does a generic prompt produce a generic place?")]),
]

TOOLS_URL = "/visual/studio/"


def hub():
    route = [(f"/visual/{m[0]}/", m[1], m[3], f"{len(m[4])} lessons") for m in MODULES]
    rows = [(esc(n), f'<a href="{u}" rel="noopener">{esc(u.replace("https://", "").rstrip("/"))}</a>', esc(c), esc(note)) for n, u, c, note in PLATFORMS]
    body = f"""
<section class="cy-section">
{strip([("image", "Four modules", "Sixteen lessons"), ("video", "Production studio", "Prompt, shot list and checklist"),
        ("check-circle", "Checked " + REVIEWED_TEXT, "Every platform link tested"), ("lock", "Rights covered", "Consent and disclosure")])}
<p class="cy-lede">A practical course on generating and directing images and short video for real work, with a studio that turns a brief into prompts and a shot list.</p>
{steps(route)}
</section>
<section class="cy-section" id="tools">
<p class="cy-kicker">Practice</p><h2>Visual production studio</h2>
{cards([(TOOLS_URL, "image", "Studio", "Prompt and shot builder",
        "Describe a scene once, then generate an image prompt, a video prompt, a shot list line and a pre-publish checklist.")])}
</section>
<section class="cy-section">
<h2>Next</h2>
<p>Sound is the other half of the story. The <a href="/audio/">voice and audio localisation academy</a> covers transcription, subtitles and dubbing across African languages.</p>
</section>
<section class="cy-section" id="platforms">
<p class="cy-kicker">Reference</p><h2>Platforms this course covers</h2>
{table("Platform categories, checked " + REVIEWED_TEXT, ["Platform", "Official site", "Category", "Access note"], rows,
       "Categories describe what the platform is for, not a claim about its current features or pricing. Three sites block automated checks; open them in a browser.")}
{callout("Verify before you quote a client",
         "Features, limits and prices change without notice. Check the platform's own documentation on the day you plan the work.", "warn")}
</section>"""
    return page("AI visual and video storytelling academy | DigiTransact AI",
                "A free four-module course on AI image and video production: prompting, consistency, storyboards, shot lists, rights, consent and disclosure, with a production studio.",
                "/visual/", body, kicker="Creative academy", h1="Direct the image, <em>not just the prompt</em>",
                lede="A practical course on AI image and short video production for brands, campaigns and social work, with a studio that builds the brief.",
                ld='{"@context":"https://schema.org","@type":"Course","name":"AI Visual and Video Storytelling Academy","description":"Four modules on AI image and video production, prompting, storyboards, rights and disclosure.","url":"https://digitransact.net/visual/","inLanguage":"en-GB","isAccessibleForFree":true,"provider":{"@type":"Organization","name":"DigiTransact AI"}}',
                current="/visual/")


def module_page(i, m):
    slug, title, ic, summary, lessons = m
    html = "".join(lesson(n, t, p, b, c, anchor=f"l{n}") for n, (t, p, b, c) in enumerate(lessons, 1))
    nav = []
    if i > 0:
        nav.append(f'<a class="cy-btn" href="/visual/{MODULES[i-1][0]}/">← {esc(MODULES[i-1][1])}</a>')
    if i + 1 < len(MODULES):
        nav.append(f'<a class="cy-btn cy-btn-primary" href="/visual/{MODULES[i+1][0]}/">{esc(MODULES[i+1][1])} →</a>')
    body = f"""
<section class="cy-section">
{strip([("list", "Four lessons", "About 15 minutes"), ("image", m[3], "Short reads"), ("check-circle", "Self-checked", "Answers are in the text")])}
{html}
<div class="cy-actions">{''.join(nav)}<a class="cy-btn" href="/visual/">All modules</a></div>
</section>"""
    return page(f"{title} | Visual academy | DigiTransact AI", summary, f"/visual/{slug}/", body,
                kicker=f"Module {i+1} of {len(MODULES)}", h1=title, lede=summary, current="/visual/")


def studio():
    body = f"""
<section class="cy-section">
<p class="cy-lede">Three tools on one page. Build an image prompt, a video prompt and a shot list from one scene, time a storyboard that adds up, then run a rights and disclosure check before you publish. Nothing is uploaded and no image is generated here.</p>
<div class="tool" id="studio">
<p class="cy-kicker">Tool one</p><h3>Prompt and shot builder</h3>
<form class="tool-form" data-vis-form>
  <div class="tool-field"><label for="v-subject">Subject and action</label><input id="v-subject" name="subject" value="a market trader arranging tomatoes"></div>
  <div class="tool-field"><label for="v-place">Setting</label><input id="v-place" name="place" value="an open-air market in Kumasi at sunrise"></div>
  <div class="tool-field"><label for="v-light">Light</label>
    <select id="v-light" name="light"><option>soft morning window light</option><option selected>warm low sun with long shadows</option><option>overcast diffused daylight</option><option>hard midday sun</option><option>neon and practical lights at night</option></select></div>
  <div class="tool-field"><label for="v-lens">Lens and camera</label>
    <select id="v-lens" name="lens"><option>35mm, eye level</option><option selected>50mm, chest height</option><option>85mm portrait, shallow depth</option><option>24mm wide, low angle</option><option>drone wide shot</option></select></div>
  <div class="tool-field"><label for="v-style">Style</label>
    <select id="v-style" name="style"><option selected>documentary photograph</option><option>editorial product shot</option><option>cinematic still</option><option>flat illustration</option><option>3D render</option></select></div>
  <div class="tool-field"><label for="v-ratio">Aspect ratio</label>
    <select id="v-ratio" name="ratio"><option value="1:1">1:1 square</option><option value="4:5" selected>4:5 portrait</option><option value="9:16">9:16 vertical</option><option value="16:9">16:9 landscape</option></select></div>
  <div class="tool-field"><label for="v-motion">Camera move (video)</label>
    <select id="v-motion" name="motion"><option>slow push in</option><option selected>slow pan right</option><option>handheld follow</option><option>static locked off</option><option>crane up</option></select></div>
  <div class="tool-field"><label for="v-duration">Shot duration (seconds)</label><input id="v-duration" name="duration" type="number" min="2" max="15" value="5"></div>
  <div class="tool-field"><label for="v-negative">Avoid</label><input id="v-negative" name="negative" value="text, logos, extra fingers, warped faces"></div>
</form>
<div class="tool-out" data-vis-out aria-live="polite"><p class="cy-small">Change a field to rebuild the prompts.</p></div>
</div>
<div class="tool" id="storyboard">
<p class="cy-kicker">Tool two</p><h3>Storyboard builder</h3>
<form class="tool-form" data-sb-form>
  <div class="tool-field" style="grid-column:1/-1"><label for="s-brief">Scene or story, in steps</label><input id="s-brief" name="brief" value="a trader unpacks tomatoes at dawn, two customers buy, she counts cash, then she closes the stall"></div>
  <div class="tool-field"><label for="s-shots">Frames</label><input id="s-shots" name="shots" type="number" min="3" max="12" value="6"></div>
  <div class="tool-field"><label for="s-total">Total duration (seconds)</label><input id="s-total" name="total" type="number" min="6" max="180" value="30"></div>
  <div class="tool-field"><label for="s-style">Style</label>
    <select id="s-style" name="style"><option selected>documentary</option><option>cinematic</option><option>social advert</option><option>explainer</option></select></div>
  <div class="tool-field"><label for="s-ratio">Aspect ratio</label>
    <select id="s-ratio" name="ratio"><option value="16:9" selected>16:9 landscape</option><option value="9:16">9:16 vertical</option><option value="1:1">1:1 square</option><option value="4:5">4:5 portrait</option></select></div>
</form>
<div class="tool-out" data-sb-out aria-live="polite"><p class="cy-small">Change the brief to rebuild the storyboard.</p></div>
</div>
<div class="tool" id="rights">
<p class="cy-kicker">Tool three</p><h3>Rights and disclosure check</h3>
<form class="tool-form" data-rr-form>
  <div class="tool-field"><label for="r-use">Where it will be used</label>
    <select id="r-use" name="use"><option value="ad">Paid advertising</option><option value="editorial">Editorial or news</option><option value="social" selected>Organic social post</option><option value="internal">Internal or training</option></select></div>
  <div class="tool-field"><label for="r-people">People in the image</label>
    <select id="r-people" name="people"><option value="none">No people</option><option value="synthetic" selected>Synthetic people only</option><option value="consented">Real people with consent</option><option value="none-consent">Real people without consent</option></select></div>
  <div class="tool-field"><label for="r-brands">Third-party brands or logos visible</label>
    <select id="r-brands" name="brands"><option value="no" selected>No</option><option value="yes">Yes</option></select></div>
  <div class="tool-field"><label for="r-place">Location</label>
    <select id="r-place" name="place"><option value="public" selected>Public place</option><option value="private">Private property</option><option value="sacred">Site of cultural or religious importance</option></select></div>
  <div class="tool-field"><label for="r-mislead">Could a viewer mistake this for a real event?</label>
    <select id="r-mislead" name="mislead"><option value="no" selected>No</option><option value="yes">Yes</option></select></div>
</form>
<div class="tool-out" data-rr-out aria-live="polite"><p class="cy-small">Change a field to rebuild the check.</p></div>
</div>
{callout("What the studio cannot check",
         "It cannot tell whether the generated image is accurate, licensed for your use or acceptable to the community it depicts. That review stays with you.", "warn")}
<p class="cy-small">Need a starting point? Search the <a href="/prompts/">600-prompt library</a> for image, storyboard and rights prompts.</p>
</section>"""
    return page("Visual production studio | DigiTransact AI",
                "Build an image prompt, a video prompt and a shot list, time a storyboard, and run a rights and disclosure check, all in the browser.",
                TOOLS_URL, body, kicker="Visual academy", h1="Visual production studio",
                lede="Prompt, shot list, storyboard timings and a rights check.", scripts=["/visual/studio.js"], current="/visual/")


def build():
    (OUT / "index.html").write_text(hub(), encoding="utf8")
    for i, m in enumerate(MODULES):
        d = OUT / m[0]
        d.mkdir(exist_ok=True)
        (d / "index.html").write_text(module_page(i, m), encoding="utf8")
    (OUT / "studio").mkdir(exist_ok=True)
    (OUT / "studio" / "index.html").write_text(studio(), encoding="utf8")
    print("visual", 1 + len(MODULES) + 1, "pages")


if __name__ == "__main__":
    build()

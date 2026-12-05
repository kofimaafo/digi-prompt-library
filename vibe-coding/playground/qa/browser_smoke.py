from playwright.sync_api import sync_playwright, expect
from pathlib import Path
import json, os

base = "http://127.0.0.1:18761/vibe-coding/"
with sync_playwright() as p:
    b = p.chromium.launch(channel=os.getenv("VIBE_BROWSER", "chrome"))
    c = b.new_context(permissions=["clipboard-read", "clipboard-write"])
    page = c.new_page()
    page.set_default_timeout(4000)
    errors = []
    external = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on(
        "request",
        lambda r: (
            external.append(r.url)
            if r.url.startswith("http")
            and not r.url.startswith("http://127.0.0.1:18761/")
            else None
        ),
    )

    def go(slug):
        assert page.goto(base + slug + "/").ok

    def val(id):
        return page.locator("#" + id).input_value()

    def text(id):
        return page.locator("#" + id).inner_text()

    def fill(id, v):
        page.locator("#" + id).fill(v)

    def click(id):
        page.locator("#" + id).click()

    def choose(id, i):
        page.select_option("#" + id, index=i)

    def dl(id):
        with page.expect_download() as event:
            click(id)
        d = event.value
        return d.suggested_filename, Path(d.path()).read_text(encoding="utf-8")

    def count():
        return page.evaluate("localStorage.length")

    go("playground")
    assert count() == 0
    for id in [
        "name",
        "type",
        "problem",
        "audience",
        "features",
        "tech",
        "design",
        "data",
        "auth",
        "payment",
        "ai",
        "security",
        "deploy",
    ]:
        fill(id, "Fixture " + id)
    choose("platform", 2)
    page.get_by_text("Generate planning pack").press("Enter")
    out = val("out")
    assert all(
        k in out
        for k in [
            "Fixture name",
            "Fixture deploy",
            "Claude Code",
            "Fixture problem",
            "Fixture security",
        ]
    )
    docs = []
    for i in range(5):
        choose("kind", i)
        docs.append(val("out"))
    assert len(set(docs)) == 5
    choose("kind", 0)
    fill("out", "Fictional revised lesson")
    choose("kind", 1)
    choose("kind", 0)
    assert val("out") == "Fictional revised lesson"
    click("copy")
    assert page.evaluate("navigator.clipboard.readText()") == val("out")
    assert dl("txt")[1] == dl("md")[1] == val("out")
    assert count() == 0
    click("save")
    assert count() == 1
    page.reload()
    assert not val("out")
    click("restore")
    assert val("out") == "Fictional revised lesson"
    click("forget")
    assert count() == 0
    print(
        "PASS playground: five distinct documents, thirteen inputs, platform, edits, copy, both downloads, explicit save/restore/delete"
    )
    go("builder")
    pal = page.locator("#palette button")
    assert pal.count() == 12
    for i in range(12):
        pal.nth(i).press("Enter")
    page.get_by_role("button", name="Move up Header at position 2", exact=True).press(
        "Enter"
    )
    assert page.locator("#rows li strong").first.inner_text() == "Header"
    page.get_by_role("button", name="Remove Form at position 3", exact=True).click()
    fill("screenName", "Fixture screen")
    page.get_by_role("button", name="Add screen").click()
    pal.nth(2).drag_to(page.locator("#canvas"))
    assert "Form" in text("rows")
    tree = json.loads(dl("tree")[1])
    assert [len(x["children"]) for x in tree["screens"]] == [11, 1]
    assert "Fixture screen" in dl("spec")[1]
    assert "Header" in val("prompt")
    assert count() == 0
    print(
        "PASS builder: 12 component types, keyboard reorder, removal, second screen, real drag/drop, JSON and Markdown hierarchy exports"
    )
    go("enhancer")
    fill("draft", "Build something")
    page.get_by_text("Assess prompt").click()
    weak = int(text("score"))
    assert 0 < weak < 100
    assert page.locator("#criteria li").count() == 8
    variants = []
    for i in range(3):
        choose("level", i)
        variants.append(val("improved"))
    assert len(set(variants)) == 3 and all("Build something" in v for v in variants)
    fill(
        "draft",
        "Build a tracker for traders who currently lose count. Must record sales in HTML with offline storage. Mobile layout with keyboard access. Protect privacy and validate each input. Test invalid values and provide source files.",
    )
    assert page.locator("#results").is_hidden()
    page.get_by_text("Assess prompt").click()
    assert int(text("score")) == 100
    assert count() == 0
    print(
        "PASS enhancer: weak score",
        weak,
        "rich score 100; eight explanations and three distinct improved versions",
    )
    go("simulator")
    console = page.locator("#console")
    expect(console).to_contain_text("Card ready")
    assert page.locator("iframe").get_attribute("sandbox") == "allow-scripts"
    f = page.frames[-1]
    assert f.evaluate("self.origin") == "null"
    assert page.evaluate('document.querySelector("iframe").contentDocument===null')
    assert "connect-src 'none'" in f.locator("meta[http-equiv]").get_attribute(
        "content"
    )
    fill("ask", "How can I test this?")
    click("hint")
    assert "Check challenge" in text("chat")
    fill("code", val("code").replace("Market welcome", "Makola Market"))
    expect(page.frame_locator("iframe").locator("h1")).to_have_text("Makola Market")
    click("check")
    expect(console).to_contain_text("Challenge passed")
    choose("challenge", 1)
    click("tab-js")
    fill("code", val("code").replace('"Checked"', '"In stock"'))
    click("run")
    expect(console).to_contain_text("Preview ready")
    page.frame_locator("iframe").get_by_role("button").press("Enter")
    click("check")
    expect(console).to_contain_text("Challenge passed")
    assert "In stock" in json.loads(dl("download")[1])["js"]
    choose("challenge", 2)
    fill(
        "code",
        val("code").replace("<input", '<label for="item">Demo name</label><input'),
    )
    click("check")
    expect(console).to_contain_text("Challenge passed")
    click("tab-css")
    fill("code", "h1 { color: royalblue; }")
    click("run")
    expect(console).to_contain_text("Preview ready")
    assert (
        page.frame_locator("iframe")
        .locator("h1")
        .evaluate("e=>getComputedStyle(e).color")
        == "rgb(65, 105, 225)"
    )
    click("tab-js")
    fill("code", "const sample = 1;")
    click("run")
    expect(console).to_contain_text("Error: JavaScript line 1")
    click("tab-html")
    fill("code", "<h1>Fixture</h1><video></video>")
    click("run")
    expect(console).to_contain_text("Skipped unsupported HTML element: VIDEO")
    assert page.frame_locator("iframe").locator("video").count() == 0
    click("reset")
    expect(console).to_contain_text("Panel ready")
    assert not val("code").startswith("<h1>Fixture")
    for i in [0, 1, 2]:
        choose("device", i)
        assert (
            page.locator("iframe").evaluate("e=>e.offsetWidth") <= [1500, 768, 375][i]
        )
    assert count() == 0
    print(
        "PASS simulator: all three challenges, automatic preview, HTML/CSS/JS edits, console/error reporting, widths, reset, download, simulated conversation, opaque sandbox and resource policy"
    )
    # Benign negative checks; do not run arbitrary JavaScript in the preview.
    go("playground")
    page.get_by_text("Generate planning pack").click()
    assert page.locator("#name").evaluate("e=>!e.validity.valid")
    click("restore")
    assert "No saved" in text("status")
    go("builder")
    fill("screenName", "HOME")
    page.get_by_text("Add screen", exact=True).click()
    assert "unique" in text("status")
    assert page.locator("#screen option").count() == 1
    page.set_viewport_size({"width": 320, "height": 760})
    fill("screenName", "A" * 50)
    page.get_by_text("Add screen", exact=True).click()
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
        "Long screen name overflows phone layout"
    )
    go("simulator")
    click("tab-css")
    fill("code", '@import "practice-styles.css";')
    click("run")
    expect(console).to_contain_text(
        "CSS imports, URLs and external assets are not supported"
    )
    click("reset")
    expect(console).to_contain_text("Card ready")
    assert count() == 0
    print(
        "PASS empty and duplicate inputs, long screen name, unsupported stylesheet import"
    )
    for mode in ["dark", "light"]:
        page.emulate_media(color_scheme=mode)
        for slug in ["playground", "builder", "simulator", "enhancer"]:
            page.set_viewport_size({"width": 320, "height": 760})
            go(slug)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
                mode,
                slug,
            )
            page.keyboard.press("Tab")
            assert (
                page.evaluate("document.activeElement.textContent")
                == "Skip to workspace"
            )
            page.get_by_text("Reading settings").click()
            click("size")
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth"), (
                mode,
                slug,
                "large",
            )
            click("theme")
            assert (
                page.evaluate("document.body.dataset.light")
                == str(mode == "dark").lower()
            )
    print(
        "PASS all pages: 320px, light/dark, increased text size, keyboard skip navigation"
    )
    assert not errors, errors
    assert not external, external
    print("PASS zero uncaught page errors or external HTTP requests")
    b.close()

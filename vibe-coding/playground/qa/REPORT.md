# Interactive tools: local browser QA

**Result:** The local smoke suite passed in separate clean Chrome and Edge contexts on Windows. Both are Chromium-based. Only a loopback static file server was used. No deploy, login, payment, live AI request or backend execution was performed.

| Tool | Evidence from the browser |
|---|---|
| Playground | Filled all 13 project fields and selected Claude Code. Generated five distinct documents. Verified that edits survive document switches; clipboard, text and Markdown downloads matched the edited content. Browser storage remained empty until Save; reload did not disclose the saved document until Restore, and Delete removed the entry. Empty required fields prevented generation. |
| Builder | Added all 12 components by keyboard, reordered and removed rows, created a second screen and dragged a component onto it. Parsed the JSON download and verified 11 components on the first screen and one on the second. Checked the named second screen in the Markdown export. Duplicate screen names were rejected. |
| Simulator | Completed three challenges with heading, button and label fixtures. Verified automatic preview refresh, a real keyboard-activated button, computed CSS colour, tutor reply, console output, supported-code errors, reset, source download and three preview sizes. The iframe had only `allow-scripts`, an opaque origin, no parent DOM access via `contentDocument`, and `connect-src 'none'`. A benign unsupported video element was omitted and a stylesheet import rejected. Learner JavaScript is interpreted as a small documented subset; not a general JavaScript runtime. |
| Enhancer | A minimal prompt scored 6/100 and a detailed fixture scored 100/100. Verified eight criterion explanations and three distinct improved prompts retaining the original text. Changing the draft hid the stale result. The scores measure rule coverage, not code quality or safety. |

Across these flows, the suite recorded no uncaught page errors or off-origin HTTP requests. It did not send any sensitive data. All four routes passed 320 CSS-pixel viewport checks in light and dark mode, including after increasing text size. Keyboard-first navigation reached the skip link. Runtime JavaScript files also passed `node --check`.

## Regression fixes

- Keeping the skip link out of normal flow in both focus states fixed a layout shift that could cancel a pointer click immediately after keyboard navigation. The suite tabs to the link and then opens Reading settings by pointer.
- A valid 50-character screen name without spaces caused horizontal scrolling on a phone. The workspace now wraps long text. The exact 320-pixel regression case passes.

## Reproduce

From the repository root, start `python -m http.server 18761 --bind 127.0.0.1`. In a separate shell with Python Playwright and local Chrome installed, run `python vibe-coding/playground/qa/browser_smoke.py`. Set `VIBE_BROWSER=msedge` to run against an installed Edge browser. The test uses temporary browser contexts and reads downloaded fixtures in those contexts; it requires no production configuration.

**Limits:** These checks do not establish WCAG conformance, prove sandbox security, or cover physical mobile devices, screen-reader audio, Firefox or Safari. Browser-assisted voices and clipboard availability depend on the browser and its permissions.

# DigiTransact AI Vibe Coding Playground

From Idea to Application. A free, browser-only workspace for turning an application idea into a reviewed brief, a working frontend prototype and an honest readiness check.

Route: `/vibe-coding/playground/`

## What the learner can do

| Step | Where | What happens |
|---|---|---|
| Describe an idea | `briefs/` | Five-step wizard produces a structured prompt using the `/ROLE … /LOOP` framework, plus fourteen planning documents. |
| Choose a platform | `briefs/` | Nineteen adapters reuse the verified platform notes and official links from the academy's tool register. |
| Review the prompt | `briefs/` | Rule-based analyser scores eight weighted criteria out of 100 and shows an improved version. |
| Build | `playground/` | Thirty starter templates, four editable files, an AI suggestion panel with review-before-apply, and a restricted live preview. |
| Design visually | `design/` | Twenty-two component types, multiple screens, flow connections, HTML/CSS export and a handoff into the workspace. |
| Check and export | `playground/` | Structural checks, a readiness table separating planned, implemented, tested and not assessed, and a ZIP export with README. |

Nothing is uploaded. Saved projects, prompts and history stay in the learner's browser until they export them.

## Files

```
vibe-coding/playground/
  index.html studio.css studio.js   the workspace shell
  briefs/                           wizard, model, review, catalogue
  runtime/                          templates, simulation, sandboxed render
  editor/                           editor, diagnostics, packaging, readiness, export
  design/                           visual builder
  service/                          opt-in live adapter, wire contract, README
  qa/                               browser tests and earlier smoke report
netlify/functions/vcp-assist.mjs    function entry point (disabled by default)
netlify/vcp/                        handler, budget table, tests
```

## Security model

- Preview runs in `<iframe sandbox="allow-scripts">` — an opaque origin with no same-origin access, so learner code cannot read the parent page, cookies or storage.
- The preview document carries `default-src 'none'; connect-src 'none'; form-action 'none'` and its relative `styles.css`/`app.js` references are inlined, so nothing is fetched.
- Console output returns through `postMessage`, and the parent accepts only strings from that frame.
- Exports are allowlisted: four source files, saved prompts, documents, settings and checks. A content scan blocks private keys, credentials, local paths, personal contact details and embedded base64 data.
- Destructive actions — replacing files, restoring a version, deleting the device copy, replacing a saved copy and applying a live suggestion — require confirmation.
- Live AI is enabled on `digitransact.net` for DeepSeek `deepseek-flash`, reusing the site's existing tutor credentials. It stays fail-closed: remove `VCP_ENABLED` or the prices and the option disappears. See `service/README.md`.

## Tests

```sh
# Unit and contract tests (Node 22, no dependencies)
node --test vibe-coding/playground/runtime/tests/catalog.test.mjs
node --test vibe-coding/playground/runtime/tests/simulation.test.mjs
node --test vibe-coding/playground/editor/tests/export.test.mjs
node --test vibe-coding/playground/briefs/tests/review.test.mjs
node --test netlify/vcp/assist.test.mjs

# Budget reservation
python netlify/vcp/budget_test.py

# Browser journeys and accessibility (needs playwright-core and axe-core)
node vibe-coding/playground/qa/test-studio.cjs
node vibe-coding/playground/qa/test-studio-extra.cjs
node vibe-coding/playground/qa/test-accessibility.cjs
```

The browser tests expect a static server on `http://127.0.0.1:18763` serving the repository root, and `playwright-core` plus `axe-core` resolvable from the working directory.

## Limits

- The simulator implements a documented instruction set. Unsupported requests are refused with a message, never faked as live model output.
- The readiness dashboard counts evidence. It never awards a security or production score from code inspection alone.
- Screenshot analysis is manual. No vision model is configured, and the page says so.
- Markup is shown as text in the editor. HTML conformance is not linted.
- Physical mobile devices, screen-reader audio, Firefox and Safari are not covered by the automated checks.

## Configuration

Live mode needs the environment variables and Turso table listed in `vibe-coding/playground/service/README.md`. Leave `VCP_ENABLED` unset and the route returns `503` while the browser keeps the option disabled.

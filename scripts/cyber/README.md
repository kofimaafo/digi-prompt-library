# AI Cybersecurity Academy: build notes

Static generator for `/ai-cybersecurity/`. No framework, no build step beyond Python.

## Build

```bash
python scripts/cyber/build.py
```

Writes:

- `ai-cybersecurity/index.html` (hub, level map, progress)
- `ai-cybersecurity/level-1/` to `level-7/` (98 lessons, each anchored for deep links)
- lesson checks and progress run from `ai-cybersecurity/cyber.js`

The prompt injection lab is hand-written: `ai-cybersecurity/lab/prompt-injection/index.html` plus `lab.js`. All simulation logic is client-side and deterministic.

## Editing content

Lesson text lives in `scripts/cyber/content_l1.py` to `content_l7.py`. Each level is a dict with `strip`, `lessons` and, for Level 7, `frameworks`. A lesson needs:

```python
{"slug": "...", "title": "...", "deck": "...", "body": ["p1", "p2"],
 "take": ["...", "...", "..."],
 "check": {"q": "...", "a": ["...", "..."], "correct": 0, "yes": "...", "no": "..."}}
```

Layout and shared components are in `shell.py`. Rebuild after any content change.

## Conventions

- British English, no em dashes, no invented statistics or testimonials.
- Never claim accreditation. Simulations are labelled as simulations.
- Framework links point to primary sources and carry a review date.
- Accessibility target: WCAG 2.2 AA. `node cyber-test.cjs` in the QA workspace runs axe at two widths and two themes.

## Known gaps

Built: levels 1 to 7, the prompt injection lab, the virtual SOC, the network simulator, the agent security playground and four practice exercises. Not built yet: prompt library, tools academy, assessment centre, policy generator, glossary, projects, video hub and certificates. Unbuilt pages are not linked, so there are no dead links.

# Prompt, command and workflow tools — local verification

Entry routes: `/vibe-coding/prompts/`, `/vibe-coding/commands/`, `/vibe-coding/workflow/`. Static HTML provides prompt content, references and direct task links. JavaScript handles filtering, customisation, copying, stage assembly and Markdown downloads. No AI service, credentials, runtime packages or deployment are required.

From the repository root, rebuild and verify:

```sh
node vibe-coding/prompts/build.cjs
node --test vibe-coding/prompts/catalog.test.cjs vibe-coding/workflow/tools.test.cjs
node vibe-coding/prompts/dedup.cjs D:/Dev/digiprompt-mobile-deploy/data/prompts.json
node vibe-coding/prompts/browser-check.cjs
```

The browser check uses Node 22+ and local Chrome (override the executable with `CHROME_BIN`); it starts and closes a loopback-only HTTP server and an isolated temporary profile. It writes to the system clipboard during the copy tests.

- Corpus: 210 distinct titles, examples and templates across 15 categories; each category has 14 tasks. All requested metadata and placeholders passed schema checks.
- Originality: compared the normalised template, filled example prompt, title and task description against all 6,000 existing prompt bodies. No exact duplicates and no three-word Jaccard scores at or above 0.55. Highest observed score: 0.05556. Existing file SHA-256: `8820e11aa0e752726a398276bd689b4e6c99204188f14554e3104fb9b3b36705`. Wording checks do not rule out conceptual overlap in common subjects.
- UI: locally exercised search and zero results, 210 navigable entries, direct fragment links, variable editing and real clipboard writes in all 15 categories. Exercised all 14 command expansions with project context and constraints. Input containing literal angle brackets and an ampersand remained text.
- Workflow: verified all eight ordered stages, project context, stage decisions, preserved manual edits, real clipboard copy and downloaded Markdown byte-for-byte against the preview.
- Browser: checked the three tools and 15 category pages at 360 CSS pixels without page overflow or uncaught JavaScript exceptions. Not a comprehensive screen-reader or cross-browser audit.
- Security: the workflows generate instructions only. Cybersecurity tasks are limited to defensive review and controls. No production actions or active vulnerability testing were performed.

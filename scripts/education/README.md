# Education Centre expansion

Static pages generated from data modules in this folder. Reuses the academy design tokens
(`/vibe-coding/academy.css`) and the cyber component library (`/ai-cybersecurity/cyber.css`),
with additions in `/education/edu.css`.

## Build

```
python scripts/education/build_local.py      # /local-ai/ hub, 6 modules, tools page
python scripts/education/build_countries.py  # /country-packs/ hub and 5 packs
python scripts/education/build_micro.py      # /micro-courses/ hub and 25 course pages
python scripts/education/build_hub.py        # retired status page, /education/ now redirects
python scripts/education/build_prompts_exp.py # /prompts/ library, 600 prompts
python scripts/education/check_prompts.py    # counts, duplicates and variables in the library
```

Run from the repository root. Every page is written as `index.html`, so URLs stay clean.

## Content rules

- Facts about licences, rates, laws and examinations name the institution and, on country
  packs, link the official site with a checked date.
- Calculators label every assumption and never fetch live prices or exchange rates.
- Commands in the deployment generator follow the official documentation for Ollama,
  Open WebUI, llama.cpp and vLLM. Users are told to check the installed version.
- All 25 micro-courses are written in full. The builder still supports outline-only entries for future additions.
- Certificates and progress records are local and are not accredited.

## Adding a country

Append an entry to `PACKS` in `build_countries.py` with the same fields, verify the five
official links, then rebuild. The hub table updates itself.

## Adding a micro-course

1. Add a tuple to `OUTLINES` in `data_micro.py`: id, title, category, icon, audience, seven day titles.
2. To write it in full, add a course dict with `id`, `status: ready` and seven `days`,
   each with `t, objective, body, example, prompts, task, quiz, action, recap`.
3. Rebuild. The hub badge changes from Outline to Full course automatically.

## Tests

`dt-visual-work/learn-hub/edu-test.cjs` (Playwright) covers the catalogues, calculator
outputs, quiz feedback, progress persistence, links, axe at two widths and two themes,
mobile overflow and console errors.

## Known gaps

- The visual, audio, industry and technical academies from the brief are not built.
- No administration backend, freshness register or WhatsApp delivery.
- `/privacy` exists in production but not in this repository checkout.

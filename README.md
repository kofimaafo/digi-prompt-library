# Digi Prompt Library

A static, self-contained website that catalogs **3,000 production-grade prompts**.

- **Stack:** Plain HTML + CSS + vanilla JS. No build step. No external dependencies. Works offline.

## Contents

| Path | Purpose |
| --- | --- |
| `index.html` | Landing page with category cards, stats, and global search |
| `category.html` | Browse prompts by category (driven by `?cat=` query) |
| `prompt.html` | Individual prompt detail page (driven by `?id=` query) |
| `about.html` | About + attribution |
| `assets/css/style.css` | Single stylesheet |
| `assets/brand/logo.svg` | Custom twin-star brand mark |
| `assets/brand/aurora.svg` | Decorative SVG divider |
| `assets/images/*.jpg` | Hero + 6 category photos (Pexels Free Licence) — see `assets/IMAGES.md` |
| `assets/js/app.js` | Client-side search + render logic |
| `assets/js/data.js` | Inlined prompt dataset (all 3,000 records) |
| `assets/js/data-summary.js` | Aggregated stats for the landing page |
| `data/prompts.json` | Raw JSON export (used to build `data.js`) |

## How to view

Open `index.html` directly in any modern browser, or serve the folder:

```bash
# from inside the folder
python -m http.server 8000
# then open http://localhost:8000
```

## Data fields per prompt

- Category (one of 6)
- Subcategory
- Prompt (the actual prompt text)
- Input Required
- Difficulty (Beginner / Intermediate / Advanced)
- Use Case

## Imagery

All photography is local and licensed under the Pexels Free Licence (free for
commercial use, no attribution required). The brand logo and aurora divider are
custom SVG. See `assets/IMAGES.md` for the full asset manifest with sources and
licence notes.

## Counts

- 6 categories x 500 prompts = 3,000 total
- Difficulty mix: 1,189 Intermediate, 1,156 Advanced, 655 Beginner

## Attribution

Photography from Pexels under the Pexels Free Licence. Brand mark and aurora
are original SVG created for this project.

**Designed and built by DigiTransact AI.**

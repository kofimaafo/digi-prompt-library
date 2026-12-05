"""Check the built prompt library page: counts, duplicates, variables.

Run after build_prompts_exp.py. Exits non-zero on any problem.
"""
import re
import sys
from collections import Counter
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HTML = (ROOT / "prompts" / "index.html").read_text(encoding="utf8")

items = re.findall(
    r'<li class="pr-prompt" data-cat="([^"]+)" data-text="[^"]*">\s*'
    r'<p class="pr-cat">[^<]*</p><h3>(.*?)</h3>\s*'
    r'<pre class="pr-body" tabindex="0">(.*?)</pre>\s*'
    r'(?:<p class="pr-var">Variables: (.*?)</p>)?',
    HTML, re.S)

problems = []
if not items:
    problems.append("no prompt items parsed")

titles = [unescape(t) for _, t, _, _ in items]
prompts = [unescape(p) for _, _, p, _ in items]
cats = [unescape(c) for c, _, _, _ in items]

for name, seq in (("title", titles), ("prompt", prompts)):
    dup = [k for k, v in Counter(seq).items() if v > 1]
    if dup:
        problems.append(f"duplicate {name}: {dup[:5]}")

for (cat, title, body, varfield) in items:
    title, body = unescape(title), unescape(body)
    declared = [v.strip() for v in unescape(varfield or "").split(",") if v.strip()]
    used = sorted(set(re.findall(r"\{([A-Z0-9_]+)\}", body)))
    if used != sorted(declared):
        problems.append(f"{title}: used {used} declared {declared}")
    if not body.strip():
        problems.append(f"{title}: empty prompt")
    if len(body) > 400:
        problems.append(f"{title}: prompt {len(body)} chars, too long for a card")

chips = re.findall(r'<button type="button" class="cy-chip" data-cat="([^"]+)">', HTML)
count_note = re.search(r'<p class="cy-small" data-count>(\d+) prompts shown\.</p>', HTML)
if not count_note:
    problems.append("count line missing")
elif int(count_note.group(1)) != len(items):
    problems.append(f"count line says {count_note.group(1)}, page has {len(items)}")

print(f"prompts {len(items)}, categories {len(chips) - 1}")
print("per category:", ", ".join(f"{k} {v}" for k, v in Counter(cats).most_common()))
if problems:
    print("PROBLEMS:")
    for p in problems[:40]:
        print(" -", p)
    sys.exit(1)
print("OK no duplicates, variables match, count line correct")

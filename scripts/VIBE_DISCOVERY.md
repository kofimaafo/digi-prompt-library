# Review-only site integration

The worktree is not a complete publisher snapshot. **Do not replace a live site with its contents.** Existing tracked pages are patched in place. Modern pages absent from the worktree came from `D:/Dev/digiprompt-mobile-deploy`; the shell catalogue came from `C:/Users/PRECISION/dt-visual-work/unified-shell`. The publisher, original shell and all remote services are read-only inputs. In particular, the legacy root `llms.txt`, homepage and prompt data in the sparse checkout are not replacements for newer publisher assets.

## Refresh and verify after any curriculum or prompt change

From the review worktree in Git Bash:

```sh
python scripts/vibe_discovery.py
python scripts/vibe_discovery.py --check
export PYTHONDONTWRITEBYTECODE=1
publisher=D:/Dev/digiprompt-mobile-deploy
shell=C:/Users/PRECISION/dt-visual-work/unified-shell
chrome="$LOCALAPPDATA/ms-playwright/chromium_headless_shell-1234/chrome-headless-shell-win64/chrome-headless-shell.exe"
uv run --offline --with playwright python scripts/test_vibe_discovery.py --publisher "$publisher" --shell "$shell" --chromium "$chrome"
```

`--check` is read-only and fails if generated files are stale. The default generator requires every top-level section; `--partial` is only for developing while another section is unfinished. The generator discovers public `vibe-coding/**/index.html` by each page's actual canonical URL, including nested lessons, projects, platform tutorials and prompt categories. Prompt anchors are separately indexed by homepage search, not treated as sitemap pages. The palette's pre-existing `Prompt` rows remain reserved for its order-pinned `/p/` dataset. Do not append anchored academy prompts to those pinned rows.

The smoke test compares entire original records (including their order), checks unique titles/descriptions, semantic landmarks, structured data, exact canonical coverage and gzip consistency, and drives the homepage search, glossary, shared Learn menu and command palette with Chromium. The browser can only read local fixtures; requests to unfamiliar hosts and all non-GET requests are blocked. The test does not verify a live site or propose publishing.

## Review against the modern source instead of the sparse checkout

```sh
export TMPDIR="$LOCALAPPDATA/hermes/cache/scratch"
preview="$TMPDIR/vibe-review-$RANDOM-$RANDOM"
python scripts/vibe_discovery.py --publisher "$publisher" --shell "$shell" --preview "$preview"
uv run --offline --with playwright python scripts/test_vibe_discovery.py --publisher "$publisher" --shell "$shell" --preview "$preview" --chromium "$chrome"
```

This creates integration files only in a **new** scratch directory. It starts from the modern publisher and shell rather than copying legacy worktree files. Unchanged site assets are read directly from the publisher by the browser test. Look at diffs against the same input baseline. Keep any newer independent edits in the target snapshot, and rebuild from those inputs before any future release review. No deploy commands are included.

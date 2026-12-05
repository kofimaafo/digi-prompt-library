# Live AI mode: configuration and security

Live AI is **off by default**. Simulation mode needs no configuration, no account and no network. Only enable live mode if you own the provider account and accept its costs.

## What the service does

`POST /.netlify/functions/vcp-assist` accepts `{consent: true, instruction, files}` where `files` contains exactly `index.html`, `styles.css`, `app.js` and `project.json`, each under 16 KB and 32 KB in total. It returns a plain-text message and, optionally, complete replacement text for changed files. It never executes code, never returns a backend service and never receives a provider key from the browser.

The browser sends nothing until the learner selects **Live AI** and confirms a dialog naming the four files.

## Required environment variables

| Variable | Purpose |
|---|---|
| `VCP_ENABLED` | Must be exactly `true`. Any other value disables the route. |
| `VCP_ORIGIN` | Exact HTTPS origin allowed to call the function, for example `https://digitransact.net`. |
| `VCP_PROVIDER` | `openai` or `groq`. |
| `VCP_PROVIDER_KEY` | Provider API key. Server-side only. |
| `VCP_MODEL` | Provider model identifier. |
| `VCP_DB_HOST` | Turso host, `*.turso.io`. Holds the atomic budget counter. |
| `VCP_DB_TOKEN` | Turso token for the budget counter only. |
| `VCP_IP_SECRET` | At least 32 characters. Hashes the requester IP; the raw IP is not stored. |
| `VCP_INPUT_USD_MICROS_PER_MTOK` | Input price in millionths of a US dollar per million tokens. |
| `VCP_OUTPUT_USD_MICROS_PER_MTOK` | Output price, same unit. |
| `VCP_LIFETIME_USD_MICROS` | Hard lifetime spend cap, same unit. |

If any value is missing or malformed the function returns `503` and the browser keeps live mode disabled. Prices are never hard-coded or guessed; read them from the provider's current price list when you fill them in.

## Budget table

Create the counter table before enabling the route:

```sh
turso db shell <database> < netlify/vcp/budget.sql
```

Each request reserves its worst-case cost before calling the provider, so the spend cap holds even across concurrent requests. `netlify/vcp/budget_test.py` exercises the reservation logic locally.

## Limits enforced

- JSON only, no compressed bodies, 64 KB request ceiling.
- Origin and exact-host checks; requests with a foreign `Origin` are rejected.
- Two-tier rate limiting: a server counter plus Netlify's per-IP window.
- Provider call timeout and bounded response parsing.
- Output is validated against the four allowed file names and size caps before it reaches the browser.
- The system prompt marks project files as untrusted data and forbids following embedded instructions, adding network calls, requesting secrets or claiming execution.

## What is not covered

- No vision or screenshot upload is supported by this service. The designer's screenshot route is manual only and says so.
- The simulator interprets a documented JavaScript subset. Treat it as a teaching aid, not a security boundary for hostile code.
- Live responses are model output. Review every change before applying it; the workspace requires that review.

## Tests

```sh
node --test netlify/vcp/assist.test.mjs
python netlify/vcp/budget_test.py
```

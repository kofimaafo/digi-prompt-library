# Live AI mode: configuration and security

Live AI is **off by default**. Simulation mode needs no configuration, no account and no network. Only enable live mode if you own the provider account and accept its costs.

## What the service does

`POST /.netlify/functions/vcp-assist` accepts `{consent: true, instruction, files}` where `files` contains exactly `index.html`, `styles.css`, `app.js` and `project.json`, each under 16 KB and 32 KB in total. It returns a plain-text message and, optionally, complete replacement text for changed files. It never executes code, never returns a backend service and never receives a provider key from the browser.

The browser sends nothing until the learner selects **Live AI** and confirms a dialog naming the four files.

## Provider

DeepSeek, model `deepseek-flash`, at `https://api.deepseek.com/chat/completions` in OpenAI-compatible JSON mode. The function reuses the site's existing `TUTOR_API_KEY` credentials, so no second copy of the secret is stored. Set `VCP_PROVIDER_KEY` only if the playground should be billed separately from the tutor.

## Environment variables

| Variable | Purpose |
|---|---|
| `VCP_ENABLED` | Must be exactly `true`. Any other value disables the route. |
| `VCP_ORIGIN` | Exact HTTPS origin allowed to call the function, `https://digitransact.net`. |
| `VCP_PROVIDER` | `deepseek`. Falls back to the site's `TUTOR_API_URL` host when unset. |
| `VCP_MODEL` | Falls back to `TUTOR_MODEL` (`deepseek-flash`). |
| `VCP_PROVIDER_KEY` | Optional. Falls back to `TUTOR_API_KEY`. Server-side only. |
| `VCP_IP_SECRET` | At least 32 characters. Hashes the requester IP; the raw IP is not stored. |
| `VCP_INPUT_USD_MICROS_PER_MTOK` | Input price in millionths of a US dollar per million tokens. |
| `VCP_OUTPUT_USD_MICROS_PER_MTOK` | Output price, same unit. |
| `VCP_DAILY_USD_MICROS` | Daily spend ceiling across all users. |
| `VCP_DAILY_REQUESTS_PER_IP` | Daily request ceiling per hashed IP. Default 8. |

Prices are not hard-coded. The deployed values follow the DeepSeek published peak rate (input $0.30, output $1.20 per million tokens) and must be revised when the provider changes its price list. If any value is missing or malformed the function returns `503` and the browser keeps live mode disabled.

## Usage controls

Two counters live in the Netlify Blobs store `vcp-budget`, keyed by UTC date:

- `spend/<date>` holds reserved micro-dollars for the day.
- `ip/<hmac>/<date>` holds the request count for that hashed address.

Each request reserves its worst-case cost before the provider call, so the daily ceiling holds except for one reservation per in-flight concurrent request. Netlify's per-IP rate limit (10 requests per minute) is applied by the function configuration. Set a spending limit in the DeepSeek console as the hard financial backstop.

## Limits enforced

- JSON only, no compressed bodies, 64 KB request ceiling.
- Exact origin and host checks; foreign origins rejected.
- 20-second provider timeout and bounded response parsing.
- Output validated against the four allowed names and size caps before it reaches the browser.
- The system prompt marks project files as untrusted data and forbids following embedded instructions, adding network calls, requesting secrets or claiming execution.
- Failures return a generic 502; provider text is never forwarded.

## What is not covered

- No vision or screenshot upload. The designer's screenshot route is manual and says so.
- The simulator interprets a documented JavaScript subset. It is a teaching aid, not a boundary for hostile code.
- Live responses are model output. The workspace requires review before applying a change.

## Tests

```sh
node --test netlify/vcp/assist.test.mjs
python netlify/vcp/build.py
```

`build.py` writes `netlify/vcp/vcp-assist.zip` containing the entry, library, contract and bundled Blobs client. Upload that archive with runtime `nodejs24.x`.

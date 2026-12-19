# DAVID PRIME

**An offline-first personal assistant project with its own memory layer, command language, and iPhone-friendly web app.**

## Current status

### v0.7 — multi-provider orchestration
- Gateway can call OpenAI, Anthropic Claude, Google Gemini, and Mistral in parallel.
- It returns each configured model's answer with its provider/model label and reports partial failures.
- Providers are optional: only those with both a server-side API key and model ID are called.
- No provider credentials are configured by this commit; the gateway is not deployed automatically.

### v0.6 — local model architecture documented
- Added LOCAL_MODEL.md with the native iOS inference plan and device constraints
- Identified a small Core ML runtime candidate; no native app is built or installed yet

### v0.5 — provider-neutral AI gateway
- Persian, right-to-left mobile chat interface
- Browser-local notes and chat history
- Configurable HTTPS gateway URL
- `worker.js` is no longer tied to Groq
- The gateway accepts any trusted server implementing the OpenAI-compatible Chat Completions format
- Provider settings are server-side: `AI_BASE_URL`, `AI_API_KEY`, and `AI_MODEL`
- No provider has been selected or connected yet; the gateway source is not deployed

### v0.3 — mobile web app shell
- Installable PWA manifest and offline app-shell cache
- Local browser storage for notes and basic note search

### v0.2 — offline core
- Local JSON memory and a safe command parser
- Persian command aliases

## Architecture and independence

DAVID PRIME is being built in layers so its identity, interface, memory, and command language do not depend on one model company.

1. **DAVID PRIME Core:** app interface, local memory, conversation handling, and its own command language.
2. **Model Adapter:** a replaceable interface between the core and a language model.
3. **Model Runtime:** can be a hosted API, a self-hosted open-weight model, or a supported on-device model.

Changing the model provider should require changing server configuration, not rewriting the app. A compatible endpoint must implement the OpenAI-style `POST /chat/completions` request and return `choices[0].message.content`.

**Important:** provider-neutral does not mean unlimited or free. A hosted provider may impose quotas or fees. A self-hosted model avoids a third-party per-request quota, but still requires hardware, electricity, internet access, and maintenance. Running a capable always-on GPU server at zero cost cannot be guaranteed.

## Configure multi-provider AI (optional)

The gateway is source code only. GitHub Pages cannot run server-side JavaScript, so deploy `worker.js` to a server runtime such as Cloudflare Workers.

Add API keys as **Worker Secrets** (never plain variables, GitHub files, or browser settings):
- `OPENAI_API_KEY`
- `ANTHROPIC_API_KEY`
- `GEMINI_API_KEY`
- `MISTRAL_API_KEY`

Add the matching model IDs as Worker variables:
- `OPENAI_MODEL`
- `ANTHROPIC_MODEL`
- `GEMINI_MODEL`
- `MISTRAL_MODEL`

The gateway calls every provider that has both its key and model ID configured, in parallel. It returns separately labelled answers and reports providers that failed. You can start with one provider and add others later. Each provider requires its own account, API access, and may charge usage or impose quotas. This does not grant access to private data, hidden conversations, or another company's training corpus.

The app's **تنظیم اتصال هوش مصنوعی** setting expects only the deployed gateway URL, not a provider URL or API key.

The current gateway is a personal prototype. Its CORS origin check is not user authentication and does not protect a publicly exposed endpoint against non-browser clients. Before wider use, add an access token, rate limiting, and abuse protection.

## Publish the iPhone app

Enable GitHub Pages for branch `main` and folder `/(root)`. After deployment, open:

`https://khazaneh68-afk.github.io/DAVID-PRIME2/`

In Safari, use Share → Add to Home Screen. The interface shell is cached for offline opening after its first successful load.

## Offline and device limitations

The current web app can open its cached shell and manage local notes without a model connection. It does **not** currently run a generative language model offline. On-device inference needs a compatible iOS runtime and a model small enough for the device's available memory; this is a separate implementation task.

The app stores notes, conversation history, and gateway URL in Safari local storage. Clearing website data may remove them. Export/backup and a local-model adapter are not implemented yet.

## Project structure

```text
david.py             Python offline command core (verify before relying on it)
language.py          Safe parser for DAVID language (verify before relying on it)
index.html           Persian mobile web interface
manifest.webmanifest PWA install metadata
sw.js                Offline app-shell cache
icon.svg             App icon
worker.js            Provider-neutral model gateway
tests/               Automated tests (verify before relying on them)
data/                Runtime memory (not committed)
```

## Privacy and security

The repository is public. Never commit passwords, API keys, personal secrets, or runtime memory. Browser chat history stays in the device's local storage; messages are sent to the configured model server only when online AI is used. Do not send sensitive information to a model provider unless you have reviewed its data-handling terms.


## Central answer judge (optional)

The gateway can optionally synthesize the parallel model answers into one final answer. Set the Worker Variable `JUDGE_PROVIDER` to one of `openai`, `anthropic`, `gemini`, or `mistral`. The selected provider must already have its matching API secret and model variable configured. When more than one provider returns a successful answer, DAVID PRIME makes one additional request to the selected judge. The raw per-provider answers remain available in the JSON `results` field. If the judge is not configured or its request fails, the gateway falls back to the separate model answers.

This is an AI-generated synthesis, not a guarantee of correctness or genuine consensus. Every user message is sent to each configured provider, and the synthesis request also sends the successful model answers to the selected judge. Do not send sensitive information unless you are comfortable with those providers processing it. Provider API usage may incur charges.

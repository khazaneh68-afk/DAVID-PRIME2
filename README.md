# DAVID PRIME

**An offline-first personal assistant project with its own small programming language and iPhone-friendly web app.**

## Current status

### v0.4 — secure model gateway prepared
- Persian, right-to-left mobile chat interface
- Browser-local notes and chat history
- Configurable HTTPS gateway URL (no API key in browser code)
- `worker.js`: Cloudflare Worker gateway for Groq chat completions
- Server-side secret expected as `GROQ_API_KEY`
- The gateway uses `openai/gpt-oss-20b`; provider availability and free-tier limits depend on the account
- The gateway is source code only: it is **not deployed yet**

### v0.3 — mobile web app shell
- Installable PWA manifest and offline app-shell cache
- Local browser storage for notes and basic note search

### v0.2 — offline core
- Local JSON memory in `data/memory.json`
- Add, list, search, edit, and delete individual memories
- Persian command aliases and a safe allow-list parser

## Publish the iPhone app

GitHub Pages should be enabled for this repository using branch `main` and folder `/ (root)`. Once the Pages deployment completes, open:

`https://khazaneh68-afk.github.io/DAVID-PRIME2/`

In Safari, use Share → Add to Home Screen. The interface shell is cached for offline opening after its first successful load.

## Activate the online AI (optional)

The repository includes `worker.js`, but GitHub Pages cannot run server-side JavaScript. Deploy the worker separately so the Groq API key stays private.

1. Create a free Cloudflare account and open **Workers & Pages**.
2. Create a Worker, choose the option to write/deploy code, and paste the complete contents of `worker.js`.
3. In the Worker settings, open **Variables and Secrets** and add a secret named `GROQ_API_KEY`. Paste your key from the Groq Console. Never put this key in GitHub or in the app.
4. Deploy the Worker and copy its `https://....workers.dev` address.
5. Open DAVID PRIME on the iPhone, choose **تنظیم اتصال هوش مصنوعی**, and enter only the Worker URL (not the API key).

The Worker allows requests only from this project's GitHub Pages origin and forwards chat messages to Groq. It uses the model `openai/gpt-oss-20b`. Groq documents its chat-completions endpoint and model here:
- https://console.groq.com/docs/quickstart
- https://console.groq.com/docs/model/openai/gpt-oss-20b
- https://console.groq.com/docs/rate-limits

Groq offers a Free plan with limits; check the current limits in your own console. Free access is not guaranteed forever and may be restricted. Do not send sensitive or confidential information to a third-party model provider.

## Important limitations

This is not a model trained by this project. DAVID PRIME is our own interface, memory layer, command language, and integration gateway; the language model is supplied by the selected provider. The online model requires internet access. Offline use currently covers the app shell and local notes, not generative AI.

The current iPhone web app stores notes, the conversation history, and the gateway URL in that Safari origin's local storage. Clearing website data may remove them. A backup/export feature and local on-device model integration are not implemented yet.

## Project structure

```text
david.py             Python offline command core
language.py          Safe parser for DAVID language
index.html           Persian mobile web interface
manifest.webmanifest PWA install metadata
sw.js                Offline app-shell cache
icon.svg             App icon
worker.js            Secure server-side model gateway (deploy separately)
tests/               Automated tests
data/                Runtime memory (not committed)
```

## Privacy and security

The repository is public. Never commit passwords, API keys, personal secrets, or runtime memory. The Groq key belongs only in the Worker secret store. Browser chat history stays in the device's local storage; messages are sent to Groq only when online AI is used. This gateway is a personal prototype, not a hardened public multi-user service.

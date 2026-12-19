# DAVID PRIME

**An offline-first personal assistant project with its own small programming language and iPhone-friendly web app.**

## Current status

### v0.3 — mobile web app shell
- Persian, right-to-left chat interface
- Installable Progressive Web App (PWA) manifest
- Offline app-shell cache through a service worker
- Local browser storage for notes and basic note search
- No API key, paid service, or server required for the offline shell

### v0.2 — offline core
- Local JSON memory in `data/memory.json`
- Add, list, search, edit, and delete individual memories
- Persian command aliases and a safe allow-list parser

## Open on iPhone

After enabling GitHub Pages for this repository (Settings → Pages → Deploy from a branch → `main` → `/ (root)` → Save), open:

`https://khazaneh68-afk.github.io/DAVID-PRIME2/`

In Safari, use Share → Add to Home Screen. The app shell can then open from the Home Screen and its cached interface works offline after the first successful load.

## Important limitations

This is **not yet a generative AI model**. The v0.3 web app is an offline-capable interface and local memory prototype. It does not currently connect to an online or on-device language model, and it does not yet synchronize memory between devices. The Python command-line core in `david.py` is separate from the browser app; the iPhone browser does not run that Python file.

Advanced natural-language responses require either a secure backend connected to an online model or a compatible on-device model. API keys must never be embedded in public browser code or committed to this public repository.

## Development roadmap

1. v0.1 — first command shell and language statements
2. v0.2 — structured local memory and Persian command aliases
3. v0.3 — Persian mobile PWA shell and browser-local notes
4. v0.4 — secure optional online model connector
5. v0.5 — optional on-device model investigation and privacy controls
6. v0.6 — bridge the browser interface to a safe persistent memory layer

## Project structure

```text
david.py             Python offline command core
language.py          Safe parser for DAVID language
index.html           Persian mobile web interface
manifest.webmanifest PWA install metadata
sw.js                Offline app-shell cache
icon.svg             App icon
tests/               Automated tests
data/                Runtime memory (not committed)
```

## Privacy

The repository is public. Do not commit passwords, API keys, personal secrets, or runtime memory. Browser notes stay in that browser's local storage unless the user chooses to share or sync them. Clearing Safari website data may remove them. A backup/export feature is not implemented yet.

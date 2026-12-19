# DAVID PRIME

**An independent, offline-first AI assistant project with its own small programming language.**

DAVID PRIME is being built in stages. Version 0.1 is a small Python prototype: it runs locally, stores memories in a JSON file, and understands a tiny command language.

## Current capabilities

- Local memory saved in `data/memory.json`
- `remember <text>` and `recall` commands
- First language statements: `remember("...")` and `say("...")`
- No API key or paid service required for the offline core

## Run

Requires Python 3.10 or newer.

```bash
python david.py
```

Then try:

```text
remember My first note
recall
remember("DAVID PRIME is my own project")
say("Hello, Mohammad")
```

## Project structure

```text
david.py       Main interactive application
language.py    Tiny safe parser for DAVID language
data/          Created automatically for local memory
```

## Important limitation

This first version is **not yet a generative AI model**. It is the offline foundation: application shell, local memory, and the first version of the custom language. Advanced natural-language reasoning will require either a compatible local model or an online model provider. Online features will be optional; the core should remain usable offline.

## Roadmap

1. v0.1 — offline command shell, local memory, first language statements
2. v0.2 — structured memory, search, edit and delete commands
3. v0.3 — Persian language support and conversation interface
4. v0.4 — optional online model connector
5. v0.5 — optional local model integration and privacy controls

## Safety

Do not store passwords, API keys, or other secrets in this repository. The repository is public.

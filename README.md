# DAVID PRIME

**An offline-first personal assistant project with its own small programming language.**

DAVID PRIME is being built in stages. Version 0.2 provides a local command shell, structured memory, Persian command aliases, and a safe parser for the first DAVID language statements.

## Current capabilities (v0.2)

- Local JSON memory stored in `data/memory.json`
- Add, list, search, edit, and delete individual memories
- Numeric memory IDs
- Automatic migration of simple v0.1 memory records
- Persian aliases for common commands
- A strict allow-list parser; DAVID commands do not execute arbitrary Python
- No API key or paid service required for the offline core

## Run

Requires Python 3.10 or newer.

```bash
python david.py
```

## Command examples

```text
remember My first note
recall
search note
edit 1 My updated note
forget 1
```

Persian aliases:

```text
ذخیره یادداشت اول من
خاطرات
جستجو یادداشت
ویرایش 1 متن اصلاح‌شده
حذف 1
```

## DAVID language examples

```text
remember("DAVID PRIME is my project")
search("project")
edit(1, "Updated project note")
forget(1)
recall()
say("Hello")
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## Project structure

```text
david.py             Main application and local memory
language.py          Safe parser for DAVID language
tests/               Automated tests
data/                Created automatically; local memory is ignored by Git
```

## Limitations

This version is **not yet a generative AI model**. It is an offline foundation: command interface, local memory, and a small custom language. Advanced natural-language reasoning will require a compatible local model or an online model provider. Online features will remain optional.

## Roadmap

1. v0.1 — offline command shell and first language statements
2. v0.2 — structured memory, search/edit/delete, Persian aliases
3. v0.3 — Persian conversation interface and improved memory retrieval
4. v0.4 — optional online model connector
5. v0.5 — optional local model integration and privacy controls

## Safety and privacy

The repository is public. Do not commit passwords, API keys, personal secrets, or the runtime memory file. Local memories stay on the device unless the user chooses to share or sync them.

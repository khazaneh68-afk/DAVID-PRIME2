"""DAVID PRIME — offline-first assistant prototype (v0.2)."""
from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

from language import execute

ROOT = Path(__file__).resolve().parent
MEMORY_FILE = ROOT / "data" / "memory.json"


class DavidPrime:
    """A local command assistant with structured, searchable memory."""

    def __init__(self, memory_file: Path | None = None) -> None:
        self.memory_file = Path(memory_file) if memory_file else MEMORY_FILE
        self.memory_file.parent.mkdir(parents=True, exist_ok=True)
        if not self.memory_file.exists():
            self._write([])

    def _read(self) -> list[dict]:
        try:
            raw = json.loads(self.memory_file.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            raise RuntimeError(
                f"Cannot read memory file safely: {exc}. Keep a backup before editing it."
            ) from exc
        if not isinstance(raw, list):
            raise RuntimeError("Memory file format is invalid: expected a JSON list.")
        # Migrate records from v0.1, which did not have numeric IDs.
        records = []
        next_id = 1
        for item in raw:
            if isinstance(item, str):
                item = {"text": item}
            if not isinstance(item, dict) or not isinstance(item.get("text"), str):
                continue
            record = dict(item)
            if not isinstance(record.get("id"), int):
                record["id"] = next_id
            next_id = max(next_id, record["id"] + 1)
            record.setdefault("created_at", datetime.now().astimezone().isoformat())
            records.append(record)
        return records

    def _write(self, records: list[dict]) -> None:
        self.memory_file.write_text(
            json.dumps(records, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )

    def remember(self, value: str) -> str:
        value = value.strip()
        if not value:
            return "Please provide text to remember."
        records = self._read()
        new_id = max((item["id"] for item in records), default=0) + 1
        records.append({
            "id": new_id,
            "text": value,
            "created_at": datetime.now().astimezone().isoformat(),
            "updated_at": None,
        })
        self._write(records)
        return f"Saved memory #{new_id}."

    def recall(self) -> str:
        records = self._read()
        if not records:
            return "Memory is empty."
        return "\n".join(f"#{item['id']}  {item['text']}" for item in records)

    def search(self, query: str) -> str:
        query = query.strip().casefold()
        if not query:
            return "Please provide a search term."
        matches = [item for item in self._read() if query in item["text"].casefold()]
        if not matches:
            return "No matching memories."
        return "\n".join(f"#{item['id']}  {item['text']}" for item in matches)

    def edit(self, memory_id: int, value: str) -> str:
        value = value.strip()
        if memory_id < 1 or not value:
            return "Use: edit <id> <new text>"
        records = self._read()
        for item in records:
            if item["id"] == memory_id:
                item["text"] = value
                item["updated_at"] = datetime.now().astimezone().isoformat()
                self._write(records)
                return f"Updated memory #{memory_id}."
        return f"Memory #{memory_id} was not found."

    def forget(self, memory_id: int) -> str:
        records = self._read()
        remaining = [item for item in records if item["id"] != memory_id]
        if len(remaining) == len(records):
            return f"Memory #{memory_id} was not found."
        self._write(remaining)
        return f"Deleted memory #{memory_id}."

    def handle(self, command: str) -> str:
        command = command.strip()
        if not command:
            return ""
        lowered = command.casefold()

        if lowered in {"help", "راهنما", "کمک"}:
            return (
                "DAVID PRIME v0.2 commands:\n"
                "  remember <text>       Save a memory\n"
                "  recall                List all memories\n"
                "  search <word>         Search memories\n"
                "  edit <id> <text>      Edit a memory\n"
                "  forget <id>           Delete a memory\n"
                "  say <text>            Repeat text\n"
                "  exit                  Quit\n"
                "Persian aliases: ذخیره، خاطرات، جستجو، ویرایش، حذف، بگو\n"
                'Language: remember("text"), search("word"), edit(1, "text"), forget(1), recall(), say("text")'
            )

        aliases = {
            "ذخیره ": "remember ", "خاطرات": "recall",
            "جستجو ": "search ", "ویرایش ": "edit ",
            "حذف ": "forget ", "بگو ": "say ",
        }
        for prefix, replacement in aliases.items():
            if lowered.startswith(prefix):
                command = replacement + command[len(prefix):]
                lowered = command.casefold()
                break

        if lowered in {"recall", "recall()"}:
            return self.recall()
        for verb, method in (("remember ", self.remember), ("search ", self.search), ("say ", None)):
            if lowered.startswith(verb):
                value = command[len(verb):].strip()
                return method(value) if method else value
        if lowered.startswith("edit "):
            parts = command.split(maxsplit=2)
            if len(parts) != 3 or not parts[1].isdigit():
                return "Use: edit <id> <new text>"
            return self.edit(int(parts[1]), parts[2])
        if lowered.startswith("forget ") or lowered.startswith("حذف "):
            parts = command.split(maxsplit=1)
            if len(parts) != 2 or not parts[1].isdigit():
                return "Use: forget <id>"
            return self.forget(int(parts[1]))

        if "(" in command and command.endswith(")"):
            try:
                return execute(command, self)
            except (ValueError, SyntaxError) as exc:
                return f"Language error: {exc}"
        return "Unknown command. Type 'help' or 'راهنما'."

    def run(self) -> None:
        print("DAVID PRIME v0.2 — offline memory and language")
        print("Type 'help' or 'راهنما' for commands. Type 'exit' to quit.")
        while True:
            try:
                command = input("YOU > ")
            except (EOFError, KeyboardInterrupt):
                print("\nDAVID > Goodbye.")
                break
            if command.strip().casefold() in {"exit", "quit", "خروج"}:
                print("DAVID > Goodbye.")
                break
            try:
                answer = self.handle(command)
            except RuntimeError as exc:
                answer = str(exc)
            if answer:
                print("DAVID >", answer)


if __name__ == "__main__":
    DavidPrime().run()

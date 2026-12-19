"""DAVID PRIME — minimal offline-first assistant prototype (v0.1)."""
from __future__ import annotations

import json
from pathlib import Path
from datetime import datetime
from language import execute

ROOT = Path(__file__).resolve().parent
MEMORY_FILE = ROOT / "data" / "memory.json"


class DavidPrime:
    def __init__(self) -> None:
        MEMORY_FILE.parent.mkdir(parents=True, exist_ok=True)
        if not MEMORY_FILE.exists():
            MEMORY_FILE.write_text("[]", encoding="utf-8")

    def remember(self, value: str) -> str:
        items = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
        items.append({"text": value, "created_at": datetime.now().astimezone().isoformat()})
        MEMORY_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")
        return "Saved to local memory."

    def recall(self) -> str:
        items = json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
        if not items:
            return "Memory is empty."
        return "\n".join(f"{i + 1}. {item['text']}" for i, item in enumerate(items))

    def handle(self, command: str) -> str:
        command = command.strip()
        if not command:
            return ""
        if command in {"help", "راهنما"}:
            return (
                "Commands:\n"
                "  help                 Show this help\n"
                "  remember <text>      Save a memory locally\n"
                "  recall               Show saved memories\n"
                "  say <text>           Repeat text\n"
                "  exit                 Quit DAVID PRIME\n"
                "Language examples:\n"
                '  remember("My project is DAVID PRIME")\n'
                '  say("Hello")'
            )
        if command == "recall":
            return self.recall()
        if command.startswith("remember "):
            return self.remember(command[len("remember "):].strip())
        if command.startswith("say "):
            return command[len("say "):]
        if command.startswith(("remember(", "say(")):
            try:
                return execute(command, self)
            except (ValueError, SyntaxError) as exc:
                return f"Language error: {exc}"
        return "I don't know that command. Type 'help'."

    def run(self) -> None:
        print("DAVID PRIME v0.1 — offline core")
        print("Type 'help' for commands. Type 'exit' to quit.")
        while True:
            try:
                command = input("YOU > ")
            except (EOFError, KeyboardInterrupt):
                print("\nDAVID > Goodbye.")
                break
            if command.strip().lower() in {"exit", "quit"}:
                print("DAVID > Goodbye.")
                break
            answer = self.handle(command)
            if answer:
                print("DAVID >", answer)


if __name__ == "__main__":
    DavidPrime().run()

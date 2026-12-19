import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from language import execute


class FakeAssistant:
    def __init__(self):
        self.saved = []

    def remember(self, value):
        self.saved.append(value)
        return "Saved to local memory."


class LanguageTests(unittest.TestCase):
    def setUp(self):
        self.assistant = FakeAssistant()

    def test_say_returns_text(self):
        self.assertEqual(execute('say("Hello")', self.assistant), "Hello")

    def test_remember_saves_text(self):
        self.assertEqual(
            execute('remember("first note")', self.assistant),
            "Saved to local memory."
        )
        self.assertEqual(self.assistant.saved, ["first note"])

    def test_rejects_unknown_command(self):
        with self.assertRaises(ValueError):
            execute('delete("everything")', self.assistant)

    def test_rejects_non_string_argument(self):
        with self.assertRaises(ValueError):
            execute("say(123)", self.assistant)


if __name__ == "__main__":
    unittest.main()

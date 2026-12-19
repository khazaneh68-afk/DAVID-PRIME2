import tempfile
import unittest
from pathlib import Path

from david import DavidPrime
from language import execute


class LanguageTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.app = DavidPrime(Path(self.temp_dir.name) / "memory.json")

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_remember_and_recall(self):
        self.assertIn("Saved memory #1", self.app.remember("یادداشت اول"))
        self.assertIn("#1  یادداشت اول", self.app.recall())

    def test_search_is_case_insensitive(self):
        self.app.remember("Hello DAVID")
        self.assertIn("Hello DAVID", self.app.search("david"))

    def test_edit_memory(self):
        self.app.remember("old text")
        self.assertIn("Updated memory #1", self.app.edit(1, "new text"))
        self.assertIn("new text", self.app.recall())
        self.assertNotIn("old text", self.app.recall())

    def test_forget_memory(self):
        self.app.remember("temporary")
        self.assertIn("Deleted memory #1", self.app.forget(1))
        self.assertEqual(self.app.recall(), "Memory is empty.")

    def test_unknown_memory_id(self):
        self.assertIn("not found", self.app.forget(99))

    def test_persian_commands(self):
        self.assertIn("Saved memory #1", self.app.handle("ذخیره سلام"))
        self.assertIn("سلام", self.app.handle("جستجو سلام"))

    def test_language_commands(self):
        self.assertEqual(execute('say("Hi")', self.app), "Hi")
        self.app.remember("alpha")
        self.assertIn("alpha", execute('search("alp")', self.app))
        self.assertIn("Updated", execute('edit(1, "beta")', self.app))
        self.assertIn("Deleted", execute("forget(1)", self.app))
        self.assertEqual(execute("recall()", self.app), "Memory is empty.")

    def test_rejects_unknown_command_and_code(self):
        with self.assertRaises(ValueError):
            execute('delete("everything")', self.app)
        with self.assertRaises(ValueError):
            execute('__import__("os").system("echo unsafe")', self.app)

    def test_rejects_invalid_arguments(self):
        with self.assertRaises(ValueError):
            execute("say(123)", self.app)
        with self.assertRaises(ValueError):
            execute("forget(True)", self.app)


if __name__ == "__main__":
    unittest.main()

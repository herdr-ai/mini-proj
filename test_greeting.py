"""Tests for task #34: GREETING file."""
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent


class TestGreeting(unittest.TestCase):
    def test_greeting_file_exists_in_repo_root(self):
        path = REPO_ROOT / "GREETING"
        self.assertTrue(path.is_file(), "GREETING must exist in the repository root")

    def test_greeting_content_has_exact_text_with_trailing_newline(self):
        path = REPO_ROOT / "GREETING"
        content = path.read_text(encoding="utf-8")
        self.assertEqual(content, "Hello from Herdr\n")
        self.assertTrue(content.endswith("\n"))


if __name__ == "__main__":
    unittest.main()
"""Tests simples des fonctions d'analyse de opsh."""
import unittest
from opsh import MiniShell


class TestMiniShell(unittest.TestCase):
    def test_parse_without_redirection(self):
        result = MiniShell.parse_redirections(["echo", "bonjour"])
        self.assertEqual(result, (["echo", "bonjour"], None, None, False))

    def test_output_redirection(self):
        result = MiniShell.parse_redirections(["echo", "salut", ">", "sortie.txt"])
        self.assertEqual(result, (["echo", "salut"], None, "sortie.txt", False))

    def test_append_redirection(self):
        result = MiniShell.parse_redirections(["echo", "encore", ">>", "sortie.txt"])
        self.assertEqual(result, (["echo", "encore"], None, "sortie.txt", True))

    def test_missing_filename(self):
        with self.assertRaises(ValueError):
            MiniShell.parse_redirections(["cat", ">"])


if __name__ == "__main__":
    unittest.main()

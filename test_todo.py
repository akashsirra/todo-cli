import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name("todo.py")


class TodoCLI(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.work = Path(directory.name)
        self.data = self.work / "todos.json"

    def run_cli(self, inputs):
        result = subprocess.run(
            [sys.executable, str(SCRIPT)], cwd=self.work, input=inputs,
            capture_output=True, text=True, encoding="utf-8", timeout=5,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_toggle_done_persists_across_restarts_and_can_be_undone(self):
        self.run_cli("1\nShip the patch\n5\n1\n4\n")
        self.assertIn("[✓] Ship the patch", self.run_cli("2\n4\n"))
        self.run_cli("5\n1\n4\n")
        self.assertIn("[ ] Ship the patch", self.run_cli("2\n4\n"))

    def test_invalid_remove_preserves_data_and_lets_user_continue(self):
        self.run_cli("1\nKeep me\n4\n")
        result = self.run_cli("3\nletters\n3\n0\n3\n999\n2\n4\n")
        self.assertIn("Enter a task number.", result)
        self.assertIn("Task number out of range.", result)
        self.assertEqual(json.loads(self.data.read_text()), [{"task": "Keep me", "done": False}])
        self.run_cli("3\n1\n4\n")
        self.assertEqual(json.loads(self.data.read_text()), [])

    def test_empty_selection_does_not_prompt_or_create_file(self):
        result = self.run_cli("3\n5\n4\n")
        self.assertEqual(result.count("No tasks saved."), 2)
        self.assertFalse(self.data.exists())


if __name__ == "__main__":
    unittest.main()

import subprocess
import tempfile
import unittest
from pathlib import Path

from docs.tools.check_tracked import EXPORT_TOOLS, verify_tracked


class CheckTrackedTest(unittest.TestCase):
    def test_detects_missing_untracked_and_ignored_generated_files(self):
        with tempfile.TemporaryDirectory() as work:
            repo = Path(work)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            snapshot = "docs/schemas/example.json"
            for name in (*EXPORT_TOOLS, snapshot):
                path = repo / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text("{}\n", encoding="utf-8")
            subprocess.run(["git", "add", "--", *EXPORT_TOOLS, snapshot], cwd=repo, check=True)
            verify_tracked(repo, {snapshot})
            with self.assertRaisesRegex(ValueError, "Generated roots are not clean"):
                verify_tracked(repo, {snapshot}, clean=True)

            (repo / ".gitignore").write_text("*.tmp\n", encoding="utf-8")
            (repo / "docs/schemas/untracked.json").write_text("{}", encoding="utf-8")
            (repo / "docs/schemas/ignored.tmp").write_text("{}", encoding="utf-8")
            (repo / snapshot).unlink()
            with self.assertRaises(ValueError) as raised:
                verify_tracked(repo, {snapshot, "docs/schemas/not-generated.json"})
            message = str(raised.exception)
            self.assertIn(f"Missing or not a regular file: {snapshot}", message)
            self.assertIn("Not in the Git index: docs/schemas/not-generated.json", message)
            self.assertIn("Untracked or ignored generated file: docs/schemas/ignored.tmp", message)
            self.assertIn("Untracked or ignored generated file: docs/schemas/untracked.json", message)

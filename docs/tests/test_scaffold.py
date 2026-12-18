import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SOURCE = Path(__file__).resolve().parents[1] / "source"


class ScaffoldTest(unittest.TestCase):
    def test_strict_html_includes_fragments_without_showing_unavailable_controls(self):
        with tempfile.TemporaryDirectory() as work:
            source = Path(work) / "source"
            source.mkdir()
            shutil.copyfile(SOURCE / "conf.py", source / "conf.py")
            for name in ("_templates", "_static"):
                shutil.copytree(SOURCE / name, source / name)

            files = {
                "index.md": "# Test documentation\n\n```{toctree}\ntechnologies/index\n```\n",
                "technologies/index.md": (
                    "# Technologies\n\n"
                    "```{include} ../includes/snip_example.md\n```\n\n"
                    "```{include} ../_generated/defaults/example.md\n```\n"
                ),
                "includes/snip_example.md": "Reusable assumptions appear here.\n",
                "_generated/defaults/example.md": "Generated defaults appear here.\n",
            }
            for name, contents in files.items():
                path = source / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(contents, encoding="utf-8")

            output = Path(work) / "html"
            result = subprocess.run(
                [sys.executable, "-m", "sphinx", "-W", "--keep-going", "-b", "html", str(source), str(output)],
                capture_output=True,
                text=True,
            )
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

            nested = (output / "technologies" / "index.html").read_text(encoding="utf-8")
            self.assertIn('href="../index.html"', nested)
            self.assertIn("Reusable assumptions appear here.", nested)
            self.assertIn("Generated defaults appear here.", nested)
            self.assertIn("edit/master/docs/source/technologies/index.md", nested)
            self.assertNotIn("Documentation version", nested)
            self.assertNotIn("reopt-user-manual.pdf", nested)
            self.assertFalse((output / "includes" / "snip_example.html").exists())
            self.assertFalse((output / "_generated" / "defaults" / "example.html").exists())

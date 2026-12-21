import tempfile
import unittest
from pathlib import Path

from docs.tools.live_reference_preview import fingerprint, require_same


class LiveReferencePreviewTest(unittest.TestCase):
    def test_detects_new_missing_and_modified_files_but_does_not_count_narrative(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            (root / "evidence").mkdir()
            (root / "resolution").mkdir()
            generated = root / "source" / "_generated"
            generated.mkdir(parents=True)
            (root / "effective-default-examples.json").write_bytes(b"{}\n")
            (root / "evidence" / "values.json").write_bytes(b'{"cost":0}\n')
            (generated / "wind.md").write_bytes(b"wind\n")
            baseline = fingerprint(root)
            (root / "source" / "index.md").write_bytes(b"# Narrative\n")
            require_same(baseline, fingerprint(root))
            (root / "evidence" / "values.json").write_bytes(b'{"cost":1}\n')
            (generated / "wind.md").unlink()
            (generated / "pv.md").write_bytes(b"pv\n")
            with self.assertRaises(ValueError) as error:
                require_same(baseline, fingerprint(root))
            self.assertIn("Added: source/_generated/pv.md", str(error.exception))
            self.assertIn("Removed: source/_generated/wind.md", str(error.exception))
            self.assertIn("Changed: evidence/values.json", str(error.exception))

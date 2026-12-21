import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from docs.tools import sync_docs
from docs.tools.generate_doc_tables import write_json


MANIFEST = sync_docs.REFERENCE_MANIFEST
FIELD = "source/_generated/defaults/example.md"
STALE = "source/_generated/outputs/retired.md"


def make_candidate(root, files, mode="fresh"):
    for name, payload in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
    write_json(root / sync_docs.CANDIDATE_MANIFEST, {
        "scope": "full_reference_candidate", "evidence_mode": mode,
        "sha256": {name: sync_docs.digest(payload) for name, payload in files.items()},
    })
    return sync_docs.candidate_files(root, files.keys())


class SyncDocsTest(unittest.TestCase):
    def test_sync_updates_changed_rows_and_retires_only_owned_fragments(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            docs = root / "docs"
            docs.mkdir()
            initial = make_candidate(root / "initial", {FIELD: b"default: 1\n", STALE: b"old\n"})
            sync_docs.install_reference(docs, initial)
            narrative = docs / "source" / "example.md"
            narrative.write_bytes(b"human prose\n")
            unmanaged = docs / "source" / "_generated" / "local.md"
            unmanaged.write_bytes(b"unmanaged\n")
            changed = make_candidate(root / "changed", {FIELD: b"default: 2\n"})
            self.assertEqual(sync_docs.install_reference(docs, changed), 3)
            self.assertEqual((docs / FIELD).read_bytes(), b"default: 2\n")
            self.assertFalse((docs / STALE).exists())
            self.assertEqual(narrative.read_bytes(), b"human prose\n")
            self.assertEqual(unmanaged.read_bytes(), b"unmanaged\n")
            self.assertEqual(sync_docs.install_reference(docs, changed), 0)
            self.assertIn("source/_generated/local.md", sync_docs.installed_hashes(docs))

    def test_failed_install_restores_previous_output_and_manifest(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            docs = root / "docs"
            docs.mkdir()
            initial = make_candidate(root / "initial", {FIELD: b"old\n", STALE: b"old output\n"})
            sync_docs.install_reference(docs, initial)
            changed = make_candidate(root / "changed", {FIELD: b"new\n"})
            replace = sync_docs.replace_file

            def fail_manifest(path, content):
                if path == docs / MANIFEST:
                    raise OSError("manifest write failed")
                replace(path, content)

            with patch.object(sync_docs, "replace_file", side_effect=fail_manifest):
                with self.assertRaisesRegex(OSError, "manifest write failed"):
                    sync_docs.install_reference(docs, changed)
            self.assertEqual({name: (docs / name).read_bytes() for name in initial}, initial)

    def test_rejects_replayed_evidence_and_unmanaged_collisions(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            with self.assertRaisesRegex(ValueError, "fresh full exporters"):
                make_candidate(root / "replay", {FIELD: b"staged\n"}, mode="replayed")
            docs = root / "docs"
            managed = docs / FIELD
            managed.parent.mkdir(parents=True)
            managed.write_bytes(b"local copy\n")
            fresh = make_candidate(root / "fresh", {FIELD: b"new\n"})
            with self.assertRaisesRegex(ValueError, "unmanaged"):
                sync_docs.install_reference(docs, fresh)
            self.assertEqual(managed.read_bytes(), b"local copy\n")

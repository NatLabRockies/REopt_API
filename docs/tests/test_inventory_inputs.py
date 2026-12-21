import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from docs.tools.check_julia_mapping import field_candidates
from docs.tools.inventory_inputs import MAP, reviewed_field_diff, validate_topics
from docs.tools.run_pilot import copy_pilot_source
from docs.tools.scaffold_topics import scaffold


class InventoryTest(unittest.TestCase):
    def test_julia_candidates_distinguish_keywords_storage_and_unmatched_fields(self):
        api = {"fields": [{"id": f"Example.{name}"} for name in ("direct", "stored", "unmatched")]}
        julia = {
            "methods": [{"keywords": ["direct", "julia_only", "kwargs..."]}],
            "fields": {"direct": "Real", "stored": "Bool"},
        }
        self.assertEqual(field_candidates(api, julia), {
            "constructor_keyword_matches": ["direct"],
            "storage_field_matches_only": ["stored"],
            "unmatched_api_fields": ["unmatched"],
            "julia_keywords_not_listed_by_api": ["julia_only"],
        })

    def test_deferral_cannot_overlap_a_reconciled_field(self):
        mapping = json.loads(MAP.read_text(encoding="utf-8"))
        mapping["deferred_pending_verification"]["inputs"]["Generator.sells_energy_back_to_grid"] = "Conflicting deferral."
        with self.assertRaisesRegex(ValueError, "conflicting field dispositions"):
            validate_topics(mapping)

    def test_topic_mapping_rejects_traversal_and_anchor_collisions(self):
        baseline = json.loads(MAP.read_text(encoding="utf-8"))
        validate_topics(baseline)
        for field, value in (("page", "../pv.md"), ("anchor", baseline["inputs"]["Wind"]["anchor"])):
            with self.subTest(field=field), self.assertRaises(ValueError):
                mapping = deepcopy(baseline)
                mapping["inputs"]["PV"][field] = value
                validate_topics(mapping)

    def test_baseline_diff_names_changed_metadata_even_with_the_same_field_count(self):
        def inventory(fields):
            return {"groups": {"inputs": {"PV": {"metadata_fields": fields}}, "outputs": {}}}

        before = inventory({"removed": {}, "updated": {"default": 0}})
        after = inventory({"added": {}, "updated": {"default": 1}})
        self.assertEqual(reviewed_field_diff(after, before), {
            "inputs.PV": {"added": ["added"], "removed": ["removed"], "changed": ["updated"]},
        })

    def test_scaffold_preserves_prose_and_navigation_and_is_repeatable(self):
        baseline = json.loads(MAP.read_text(encoding="utf-8"))
        mapping = {direction: {group: baseline[direction][group] for group in ("PV", "Wind")}
                   for direction in ("inputs", "outputs")}
        mapping.update(unadvertised={"inputs": {}, "outputs": {}},
                       deferred_pending_verification={"inputs": {}, "outputs": {}})
        inventory = {"api_major": 3, "problems": [], "groups": {
            direction: {group: {"topic": topic, "reconciled_unadvertised": {}, "deferred_pending_verification": {}}
                        for group, topic in topics.items()}
            for direction, topics in mapping.items() if direction in ("inputs", "outputs")
        }}
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            source = root / "source"
            chapter = source / "technologies"
            chapter.mkdir(parents=True)
            index = chapter / "index.md"
            original = b"# Technologies\r\n\r\n```{toctree}\r\n\r\nReviewed PV <pv>\r\n```\r\n"
            index.write_bytes(original)
            (chapter / "pv.md").write_bytes(b"# PV\r\n\r\nReviewed prose.\r\n")
            self.assertEqual(scaffold(source, mapping, inventory), (1, 1))
            self.assertEqual(scaffold(source, mapping, inventory), (0, 0))
            self.assertTrue(index.read_bytes().startswith(original))
            self.assertEqual((chapter / "pv.md").read_bytes(), b"# PV\r\n\r\nReviewed prose.\r\n")
            wind = (chapter / "wind.md").read_text(encoding="utf-8")
            self.assertIn("(tech-wind-defaults)=\n## Inputs and default values", wind)
            self.assertIn("```{include} ../_generated/outputs/wind.md", wind)
            self.assertEqual(index.read_text(encoding="utf-8").count("Reviewed PV <pv>"), 1)
            self.assertIn("\nwind\n", index.read_text(encoding="utf-8"))
            destination = root / "pilot"
            copy_pilot_source(source, destination, mapping)
            self.assertFalse((destination / "technologies" / "wind.md").exists())
            self.assertTrue((destination / "technologies" / "pv.md").is_file())
            self.assertNotIn("\nwind\n", (destination / "technologies" / "index.md").read_text(encoding="utf-8"))

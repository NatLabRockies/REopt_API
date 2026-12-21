import unittest

from docs.tools.check_julia_constructor_export import runtime_review_report
from docs.tools.resolve_verified_defaults import require_complete, review_disagreement


class ResolutionCoverageTest(unittest.TestCase):
    def test_static_review_requires_the_observed_api_value_and_exact_probe_reference(self):
        field = "Example.capacity"
        api_source = {"layer": "api", "file": "models.py", "symbol": "Example.capacity"}
        julia_source = {"layer": "julia", "file": "src/example.jl", "symbol": "REopt.Example"}
        row = {
            "id": field,
            "effective_api": {"default": {"kind": "static", "value": 0, "source": api_source},
                              "rules": [{"probe_ids": ["omitted", "explicit"]}]},
            "standalone_julia": {"kind": "static", "value": 1, "source": julia_source},
            "standalone_evidence": {"probe_ids": ["julia-omitted"]},
        }
        resolved = {"reopt_jl": {"tree_hash": "first"}, "groups": {"Example": {"fields": [row]}}}
        summary = {"different_static_stage_values": [
            {"field": field, "api": 0, "standalone_julia": 1, "julia_probe": "julia-omitted"},
        ]}
        handoff = {"omitted": {"values": {field: 0}}, "explicit": {"values": {field: 2}}}
        report = runtime_review_report(resolved, summary, handoff, [], [])
        self.assertEqual(report["pending_count"], 1)
        comparison, = report["disagreements"]
        self.assertEqual(comparison["api_probe_ids"], ["omitted"])
        with self.assertRaisesRegex(ValueError, "no matching API handoff observation"):
            runtime_review_report(resolved, summary, {"omitted": {"values": {field: False}}}, [], [])

    def test_missing_fields_or_partial_scope_cannot_pass_full_coverage(self):
        complete = {"declared_count": 620, "missing_count": 0, "disagreements": []}
        with self.assertRaisesRegex(ValueError, "schema is scoped as partial"):
            require_complete(complete, "partial")
        with self.assertRaisesRegex(ValueError, "617 of 620"):
            require_complete({**complete, "missing_count": 617}, "full")

    def test_open_disagreement_blocks_even_a_complete_field_set(self):
        report = {"declared_count": 620, "missing_count": 0, "disagreements": [{"field": "Wind.installed_cost_per_kw"}]}
        with self.assertRaisesRegex(ValueError, "awaiting review"):
            require_complete(report, "full")
        require_complete({**report, "disagreements": []}, "full")

    def test_exact_review_preserves_both_values_and_does_not_transfer_to_new_evidence(self):
        evidence = {"field": "Wind.installed_cost_per_kw", "api": 1.0, "standalone_julia": 2.0,
                    "reopt_jl": {"tree_hash": "first"}}
        decisions = [{"evidence": evidence, "decision": "document_both", "reference": "Document both for this pin"}]
        reviewed = review_disagreement(evidence, decisions)
        self.assertEqual((reviewed["api"], reviewed["standalone_julia"]), (1, 2))
        require_complete({"declared_count": 1, "missing_count": 0, "disagreements": [reviewed]}, "full")
        for changed in ({**evidence, "api": 3.0}, {**evidence, "reopt_jl": {"tree_hash": "second"}}):
            with self.subTest(changed=changed):
                self.assertEqual(review_disagreement(changed, decisions)["status"], "pending_review")

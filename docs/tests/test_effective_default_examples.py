import unittest

from docs.tools.effective_default_examples import outcome_text, resolve_examples


FIELD = "Example.amount"
SOURCE = {"file": "example.py", "symbol": "validate"}


class EffectiveDefaultExamplesTest(unittest.TestCase):
    def definition(self, *, omitted=False):
        return {"sources": {"validator": SOURCE}, "fields": {FIELD: {
            "format": "value", "examples": [{
                "scenario": "Test input", "stage": "api", "probe": "probe", "source": "validator", "omitted": omitted,
            }],
        }}}

    def test_omission_is_distinct_from_zero_false_and_null(self):
        for value, expected in ((0, "0"), (False, "false"), (None, "null")):
            with self.subTest(value=value):
                observations = {"api": {"probe": {"stage": "accepted", "values": {FIELD: value}, "absent": []}}}
                resolved = resolve_examples(self.definition(), observations, {FIELD})
                self.assertEqual(outcome_text(resolved[FIELD][0]), expected)
        observations = {"api": {"probe": {"stage": "accepted", "values": {}, "absent": [FIELD]}}}
        resolved = resolve_examples(self.definition(omitted=True), observations, {FIELD})
        self.assertEqual(outcome_text(resolved[FIELD][0]), "Omitted at this stage")

    def test_missing_values_do_not_become_defaults_or_omissions(self):
        with self.assertRaisesRegex(ValueError, "missing accepted api evidence"):
            resolve_examples(self.definition(), {}, {FIELD})
        observations = {"api": {"probe": {"stage": "accepted", "values": {}, "absent": []}}}
        with self.assertRaisesRegex(ValueError, "omission was not observed"):
            resolve_examples(self.definition(omitted=True), observations, {FIELD})

import unittest

from bs4 import BeautifulSoup

from docs.tools.generate_doc_tables import DOCS, TOPICS, cell, compare_cases, load_json, verify_rendered
from docs.tools.validate_contracts import validate_snapshot


PILOT = DOCS / "build" / "pilot"


class PilotTest(unittest.TestCase):
    def test_comparison_rejects_missing_cases_and_changed_meaning(self):
        fixture = [{"id": "p-zero", "expected": {"cost": 0}}]
        observation = {"id": "p-zero", "stage": "accepted", "values": {"cost": False}, "absent": []}
        with self.assertRaisesRegex(ValueError, "expected accepted"):
            compare_cases(fixture, [observation])
        with self.assertRaisesRegex(ValueError, "IDs do not match"):
            compare_cases(fixture, [])

    def test_cell_text_does_not_inject_markup_or_directives(self):
        value = "[$x$](url)|`name`\n```{include} <tag>"
        escaped = cell(value)
        self.assertNotRegex(escaped, r"[$|`\[\]{}<>]")
        self.assertEqual(BeautifulSoup(escaped, "html.parser").get_text(), value.replace("\n", " "))

    def test_pilot_report_and_html_include_the_verified_cases(self):
        schemas = PILOT / "schemas"
        resolved = load_json(schemas / "resolved_inputs.json")
        validate_snapshot("resolved_inputs.json", resolved)
        verify_rendered(PILOT)
        report = (PILOT / "report.md").read_text(encoding="utf-8")
        for slug in TOPICS.values():
            self.assertIn(f"html/technologies/{slug}.html", report)

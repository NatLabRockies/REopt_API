import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from bs4 import BeautifulSoup

from docs.tools.bootstrap_export import ComposeRun, validate_config
from docs.tools.check_api_handoff import expand_repeated_values
from docs.tools.check_julia_constructor_export import transformed_input_evidence
from docs.tools.generate_doc_tables import DOCS, TOPICS, cell, compare_cases, load_json, verify_rendered
from docs.tools.run_pilot import run_compose_exports
from docs.tools.validate_contracts import validate_snapshot


PILOT = DOCS / "build" / "pilot"


class PilotTest(unittest.TestCase):
    def test_calendar_series_comparison_accepts_roundoff_but_not_shifted_hours(self):
        fixture = {"id": "calendar", "expected": {"load": {"concat": [{"repeat": [1], "count": 2}, [0]]}},
                   "series_abs_tolerance": {"load": 1e-10}}
        fixture = expand_repeated_values(fixture)
        observation = {"id": "calendar", "stage": "accepted", "absent": [], "values": {"load": [1 + 1e-12, 1, 0]}}
        compare_cases([fixture], [observation])
        for shifted in ([0, 1, 1], [1 + 1e-8, 1, 0], [1, 0], [True, 1, 0]):
            with self.subTest(shifted=shifted), self.assertRaisesRegex(ValueError, "expected accepted"):
                compare_cases([fixture], [{**observation, "values": {"load": shifted}}])

    def test_transformed_input_requires_a_supplied_field_and_verified_output(self):
        field = "CoolingLoad.thermal_loads_ton"
        case = {"id": "tons", "inputs": {"thermal_loads_ton": [1]},
                "transformed": {"thermal_loads_ton": ["loads_kw_thermal"]}}
        fixtures = {"CoolingLoad": {"cases": [case]}}
        verified = {"tons": {"values": {"loads_kw_thermal": [3.51685]}}}
        self.assertEqual(transformed_input_evidence(fixtures, verified, {field}), {
            field: [{"probe_id": "tons", "observed_fields": ["loads_kw_thermal"]}],
        })
        with self.assertRaisesRegex(ValueError, "unmatched, supplied API input"):
            transformed_input_evidence(fixtures, verified, set())
        with self.assertRaisesRegex(ValueError, "verified outputs"):
            transformed_input_evidence(fixtures, {"tons": {"values": {}}}, {field})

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


class ComposePilotTest(unittest.TestCase):
    def test_api_and_julia_use_the_same_isolated_project_and_teardown(self):
        events = []

        def capture(command, **_kwargs):
            if command[:2] == ["docker", "info"]:
                return subprocess.CompletedProcess(command, 0, stdout="linux\n")
            events.append(command[command.index("-f") + 2:])
            return subprocess.CompletedProcess(command, 0)

        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            api, julia = root / "api", root / "julia"
            api.mkdir()
            julia.mkdir()
            with patch.object(ComposeRun, "check_config"), patch(
                "docs.tools.bootstrap_export.subprocess.run", side_effect=capture,
            ) as run:
                run_compose_exports(root, api, julia)

        self.assertEqual(events[0], ["up", "-d", "--wait", "--wait-timeout", "60", "database"])
        self.assertEqual([event[5] for event in events[1:3]], ["api", "julia"])
        self.assertEqual(events[1][-4:], ["--out", "/out", "--database", "compose"])
        self.assertEqual(events[2][-2:], ["--out", "/out"])
        self.assertEqual(events[-1], ["down", "--volumes"])
        compose_calls = [call.args[0] for call in run.call_args_list if call.args[0][:2] == ["docker", "compose"]]
        self.assertEqual(len({command[command.index("-p") + 1] for command in compose_calls}), 1)

    def test_teardown_runs_when_api_export_fails(self):
        events = []

        def fail_api(command, **_kwargs):
            if command[:2] == ["docker", "info"]:
                return subprocess.CompletedProcess(command, 0, stdout="linux\n")
            action = command[command.index("-f") + 2]
            events.append(action)
            if action == "run":
                raise subprocess.CalledProcessError(1, command)
            return subprocess.CompletedProcess(command, 0)

        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            api, julia = root / "api", root / "julia"
            api.mkdir()
            julia.mkdir()
            with patch.object(ComposeRun, "check_config"), patch(
                "docs.tools.bootstrap_export.subprocess.run", side_effect=fail_api,
            ), self.assertRaises(subprocess.CalledProcessError):
                run_compose_exports(root, api, julia)
        self.assertEqual(events, ["up", "run", "down"])

    def test_config_rejects_an_exporter_using_another_exporters_output(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            outputs = {name: (root / name).resolve() for name in ("api", "julia")}
            services = {"database": {"networks": {"pilot": {}}}}
            for name in outputs:
                services[name] = {
                    "networks": {"pilot": {}},
                    "volumes": [{"type": "bind", "source": str(outputs[name]), "target": "/out",
                                 "bind": {"create_host_path": False}}],
                }
            config = {"services": services, "networks": {"pilot": {"internal": True}}}
            validate_config(config, outputs)
            services["api"]["volumes"][0]["source"] = str(outputs["julia"])
            with self.assertRaisesRegex(ValueError, "api: expected this run's writable output"):
                validate_config(config, outputs)

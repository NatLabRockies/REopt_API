import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from jsonschema.exceptions import SchemaError, ValidationError

from tools.validate_contracts import load_contracts, validate_snapshot


API = {"layer": "api", "file": "validators.py", "symbol": "validate"}
JULIA = {"layer": "julia", "file": "src/technology.jl", "symbol": "Example"}
WEB = {"layer": "web_tool", "file": "form.js", "symbol": "setPrefill"}
PACKAGE = {"version": "1.2.3", "tree_hash": "a" * 40}
INPUTS = "reopt_api_inputs.json"
OUTPUTS = "reopt_api_outputs.json"
JULIA_INPUTS = "reopt_jl_schema.json"
RESOLVED = "resolved_inputs.json"


def field(field_id, *, value_type="number", source=API):
    return {
        "id": field_id, "native_type": value_type, "shape": {"type": value_type},
        "description": "Synthetic example field.", "units": {"status": "unitless"}, "source": source,
    }


def input_field(field_id, default, *, value_type="number", source=API, role="declaration"):
    return {
        **field(field_id, value_type=value_type, source=source),
        "accepts_null": False, "omission": "allowed", "required_when": [], "bounds": {}, "choices": [],
        role: default,
    }


def snapshot(*fields, package=None, constraints=True):
    group = {"fields": list(fields)}
    if constraints:
        group["constraints"] = {"possible_sets": [], "rules": []}
    document = {"schema_version": 1, "api_major": 3, "scope": "pilot", "groups": {"Example": group}}
    if package is not None:
        document["reopt_jl"] = package
    return document


def conditional():
    return {
        "kind": "conditional",
        "source": API,
        "cases": [
            {"when": {"Example.mode": False}, "value": 2, "probe_id": "mode-false"},
            {"when": {"Example.mode": 0}, "value": 3, "probe_id": "mode-zero"},
        ],
        "domains": {"Example.mode": [False, 0]},
    }


class ContractTest(unittest.TestCase):
    def test_six_default_kinds(self):
        examples = {
            "static": {"value": 0},
            "conditional": {key: value for key, value in conditional().items() if key not in {"kind", "source"}},
            "lookup": {"reference": API, "keys": ["Example.mode"]},
            "calculated": {"implementation": API, "dependencies": ["Example.mode"]},
            "required": {},
            "none": {},
        }
        for kind, properties in examples.items():
            with self.subTest(kind=kind):
                row = input_field("Example.amount", {"kind": kind, "source": API, **properties})
                if kind == "required":
                    row["omission"] = "invalid"
                validate_snapshot(INPUTS, snapshot(row))

    def test_conditional_requires_coverage_or_tested_fallback(self):
        behavior = conditional()
        behavior["cases"].pop()
        document = snapshot(input_field("Example.amount", behavior))
        with self.assertRaisesRegex(ValidationError, "uncovered conditional assignment"):
            validate_snapshot(INPUTS, document)

        del behavior["domains"]
        with self.assertRaises(ValidationError):
            validate_snapshot(INPUTS, document)
        behavior["fallback"] = {"value": 4, "probe_id": "fallback"}
        validate_snapshot(INPUTS, document)

        behavior["cases"].append(deepcopy(behavior["cases"][0]))
        with self.assertRaisesRegex(ValidationError, "shadowed by an earlier case"):
            validate_snapshot(INPUTS, document)

    def test_zero_false_empty_null_and_omitted_remain_distinct(self):
        cost = input_field("Example.amount", {"kind": "static", "value": 0, "source": API})
        flag = input_field("Example.flag", {"kind": "static", "value": False, "source": API}, value_type="boolean")
        series = input_field("Example.series", {"kind": "static", "value": [], "source": API}, value_type="array")
        nullable = input_field("Example.nullable", {"kind": "static", "value": None, "source": API})
        nullable.update(shape={"type": ["number", "null"]}, accepts_null=True)
        unset = input_field("Example.other", {"kind": "none", "source": API})
        validate_snapshot(INPUTS, snapshot(cost, flag, series, nullable, unset))
        cost["declaration"]["value"] = False
        with self.assertRaisesRegex(ValidationError, "does not match the field shape"):
            validate_snapshot(INPUTS, snapshot(cost))
        del cost["declaration"]["value"]
        with self.assertRaises(ValidationError):
            validate_snapshot(INPUTS, snapshot(cost))

    def test_bad_field_identity_and_missing_evidence(self):
        row = input_field("Example.amount", {"kind": "none", "source": API})
        with self.assertRaisesRegex(ValidationError, "duplicate field ID"):
            validate_snapshot(INPUTS, snapshot(row, {**row, "description": "A different row."}))
        with self.assertRaisesRegex(ValidationError, "wrong group"):
            validate_snapshot(INPUTS, snapshot({**row, "id": "Other.amount"}))
        with self.assertRaises(ValidationError):
            validate_snapshot(INPUTS, snapshot({**row, "declaration": {"kind": "none"}}))
        with self.assertRaises(ValidationError):
            validate_snapshot(INPUTS, snapshot({**row, "declaration": {"kind": "unknown", "source": API}}))
        with self.assertRaises(ValidationError):
            validate_snapshot(INPUTS, snapshot({**row, "source": {**API, "file": "../validators.py"}}))

    def test_alternative_input_sets_are_group_constraints(self):
        row = input_field("Example.amount", {"kind": "none", "source": API})
        document = snapshot(row)
        document["groups"]["Example"]["constraints"] = {
            "possible_sets": [["amount"]],
            "rules": [{"description": "Submit one complete set.", "source": API, "probe_ids": ["one-set"]}],
        }
        validate_snapshot(INPUTS, document)
        document["groups"]["Example"]["constraints"]["possible_sets"] = [["missing"]]
        with self.assertRaisesRegex(ValidationError, "possible_sets references unknown fields"):
            validate_snapshot(INPUTS, document)

    def test_declared_alternatives_preserve_empty_entry_without_claiming_runtime_evidence(self):
        row = input_field("Example.amount", {"kind": "none", "source": API})
        document = snapshot(row)
        constraints = {"possible_sets": [["amount"], []], "rules": []}
        document["groups"]["Example"]["constraints"] = constraints
        with self.assertRaises(ValidationError):
            validate_snapshot(INPUTS, document)
        constraints["declaration_source"] = API
        validate_snapshot(INPUTS, document)

    def test_output_record_does_not_allow_input_defaults(self):
        row = field("Example.production")
        validate_snapshot(OUTPUTS, snapshot(row, constraints=False))
        with self.assertRaises(ValidationError):
            validate_snapshot(OUTPUTS, snapshot({**row, "default": 0}, constraints=False))

    def test_full_resolution_requires_standalone_classification_without_invented_defaults(self):
        row = input_field("Example.amount", {"kind": "none", "source": API})
        row["effective_api"] = {"default": row["declaration"], "explicit_values": "preserved", "rules": []}
        document = {**snapshot(row, package=PACKAGE), "scope": "full"}
        with self.assertRaises(ValidationError):
            validate_snapshot(RESOLVED, document)

        row["standalone_evidence"] = {"kind": "transformed", "probes": [
            {"probe_id": "converted", "observed_fields": ["converted_amount"], "transport": "synthetic_http"},
        ]}
        validate_snapshot(RESOLVED, document)
        row["standalone_julia"] = {"kind": "static", "value": 0, "source": JULIA}
        with self.assertRaises(ValidationError):
            validate_snapshot(RESOLVED, document)

        row["standalone_evidence"] = {"kind": "default_rule", "probe_ids": ["omitted"]}
        validate_snapshot(RESOLVED, document)
        del row["standalone_julia"]
        with self.assertRaises(ValidationError):
            validate_snapshot(RESOLVED, document)
        row["standalone_evidence"] = {"kind": "api_only", "reason": "Consumed by the API wrapper."}
        validate_snapshot(RESOLVED, document)

    def test_full_julia_snapshot_requires_an_explicit_input_coverage_partition(self):
        row = input_field("Example.amount", {"kind": "static", "value": 0, "source": JULIA},
                          source=JULIA, role="standalone_julia")
        document = {**snapshot(row, package=PACKAGE), "scope": "full"}
        with self.assertRaises(ValidationError):
            validate_snapshot(JULIA_INPUTS, document)
        document["input_coverage"] = {"transformed_fields": ["Example.adjusted"],
                                      "api_wrapper_fields": ["Example.timeout"], "api_only_groups": ["Meta"]}
        validate_snapshot(JULIA_INPUTS, document)
        document["scope"] = "partial"
        with self.assertRaises(ValidationError):
            validate_snapshot(JULIA_INPUTS, document)

    def test_resolved_layers_are_distinct_and_override_needs_evidence(self):
        row = input_field("Example.amount", {"kind": "none", "source": API})
        row["effective_api"] = {
            "default": conditional(),
            "explicit_values": "preserved",
            "rules": [],
        }
        row["standalone_julia"] = {"kind": "static", "value": 5, "source": JULIA}
        row["julia_for_api"] = {"kind": "static", "value": 6, "source": JULIA}
        row["web_tool_prefill"] = {"default": {"kind": "static", "value": 7, "source": WEB}, "probe_ids": ["prefill"]}
        validate_snapshot(RESOLVED, snapshot(row, package=PACKAGE))
        row["web_tool_prefill"]["probe_ids"].clear()
        with self.assertRaises(ValidationError):
            validate_snapshot(RESOLVED, snapshot(row, package=PACKAGE))
        row["web_tool_prefill"]["probe_ids"].append("prefill")
        row["effective_api"]["default"]["source"] = JULIA
        with self.assertRaisesRegex(ValidationError, "expected api provenance, got julia"):
            validate_snapshot(RESOLVED, snapshot(row, package=PACKAGE))
        row["effective_api"]["default"]["source"] = API
        row["effective_api"]["explicit_values"] = "overridden"
        with self.assertRaises(ValidationError):
            validate_snapshot(RESOLVED, snapshot(row, package=PACKAGE))

    def test_julia_snapshot_requires_identity_and_julia_provenance(self):
        row = input_field(
            "Example.amount", {"kind": "calculated", "source": JULIA, "implementation": JULIA,
                               "dependencies": ["Example.mode"]}, source=JULIA, role="standalone_julia",
        )
        validate_snapshot(JULIA_INPUTS, snapshot(row, package=PACKAGE))
        with self.assertRaises(ValidationError):
            validate_snapshot(JULIA_INPUTS, snapshot(row))
        row["standalone_julia"]["implementation"] = API
        with self.assertRaisesRegex(ValidationError, "expected julia provenance, got api"):
            validate_snapshot(JULIA_INPUTS, snapshot(row, package=PACKAGE))

    def test_empty_or_malformed_snapshots_and_schemas_fail(self):
        for document in ({}, [], {**snapshot(), "groups": {}}, snapshot()):
            with self.subTest(document=document), self.assertRaises(ValidationError):
                validate_snapshot(INPUTS, document)
        invalid_shape = {
            **input_field("Example.amount", {"kind": "none", "source": API}),
            "shape": {"type": "nonexistent"},
        }
        with self.assertRaises(SchemaError):
            validate_snapshot(INPUTS, snapshot(invalid_shape))
        with tempfile.TemporaryDirectory() as work:
            path = Path(work) / "common.v1.schema.json"
            for content, error in (("", json.JSONDecodeError), ("{}", ValueError), ('{"type":"bad"}', SchemaError)):
                with self.subTest(content=content), self.assertRaises(error):
                    path.write_text(content, encoding="utf-8")
                    load_contracts(Path(work))

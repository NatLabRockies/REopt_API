import argparse
import json
import os
import re
from pathlib import Path

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import connections, models
from django.db.models.fields import NOT_PROVIDED
from django.contrib.postgres.fields import ArrayField
from picklefield.fields import PickledObjectField

from .api_pilot import configure_api_probe, create_probe_tables, observe_api_case, read_metadata, scenario
from .inventory_inputs import DIRECTIONS, MAP, collect_metadata, validate_topics
from .pilot_postgres import temporary_postgres


FIXTURE = Path(__file__).resolve().parents[1] / "data" / "pilot" / "api.json"
UNADVERTISED = {"Generator.sells_energy_back_to_grid"}


def source(symbol):
    return {"layer": "api", "file": "reoptjl/models.py", "symbol": symbol}


def field_shape(field, *, accepts_scalar=True):
    if isinstance(field, ArrayField):
        item = field_shape(field.base_field, accepts_scalar=False)
        array = {"type": ["array", "null"] if field.null else "array", "items": item}
        # v3 accepts a scalar and the validator normalizes it to an array.
        return {"anyOf": [item, array]} if accepts_scalar else array
    if isinstance(field, models.JSONField):
        types = ["object", "array", "string", "number", "boolean"]
        return {"type": types + ["null"] if field.null else types}
    if isinstance(field, PickledObjectField) and field.name == "unavailability_periods":
        return {"type": ["object", "null"] if field.null else "object"}
    for model_type, json_type in (
        (models.BooleanField, "boolean"), (models.FloatField, "number"),
        (models.IntegerField, "integer"), (models.TextField, "string"),
    ):
        if isinstance(field, model_type):
            return {"type": [json_type, "null"] if field.null else json_type}
    raise ValueError(f"No metadata shape mapping for {field}")


def field_record(group, model, name, unit, metadata, *, is_input, full=False):
    field_id = f"{group}.{name}"
    field = model._meta.get_field(name)
    if name not in metadata and (not is_input or field_id not in UNADVERTISED):
        raise ValueError(f"{field_id} is missing from v3 metadata")
    origin = source(f"{model.__name__}.{name}")
    info = metadata.get(name, {})
    record = {
        "id": field_id, "native_type": field.get_internal_type(),
        "shape": field_shape(field, accepts_scalar=is_input or not full),
        "description": str(field.help_text) or f"Optimized {group} capacity.",
        "units": {"status": "known", "label": unit} if unit else {"status": "unitless"},
        "source": origin,
    }
    if full:
        record["description"] = str(field.help_text) or "No description is declared in v3 metadata."
        if unit is None and not isinstance(field, models.BooleanField):
            record["units"] = {"status": "unknown", "reason": "Units have not been verified for this field."}
    if not is_input:
        return record

    declaration = {"source": origin}
    if field.default is NOT_PROVIDED:
        declaration["kind"] = "required" if info.get("required", False) else "none"
        if "default" in info:
            raise ValueError(f"Declared default and help disagree for {field_id}")
    else:
        value = [] if field.default is list else getattr(field.default, "value", field.default)
        if full and field.default is dict:
            value = {}
        if callable(value) or ("default" in info and info["default"] != value):
            raise ValueError(f"Unresolved model/default metadata for {field_id}")
        declaration.update(kind="static", value=value)
    bounds = {}
    bounded = field.base_field if isinstance(field, ArrayField) else field
    for validator in bounded.validators:
        if isinstance(validator, MinValueValidator):
            bounds["minimum"] = validator.limit_value
        elif isinstance(validator, MaxValueValidator):
            bounds["maximum"] = validator.limit_value
    required_when = []
    omission = "invalid" if declaration["kind"] == "required" else "allowed"
    if field_id == "CHP.fuel2_cost_per_mmbtu":
        omission = "conditional"
        required_when = [{
            "description": "Supply a fuel 2 price when any input enables dual-fuel operation.",
            "dependencies": ["CHP.fuel2_type", "CHP.fuel2_switch_start_year"],
            "source": source("CHPInputs.clean"), "probe_ids": ["chp-missing-price", "chp-dual"],
        }]
    record.update(accepts_null=field.null, omission=omission, required_when=required_when, bounds=bounds,
                  choices=[value for value, _ in field.choices or []], declaration=declaration)
    return record


def lookup(record, path):
    current = record
    for segment in path.split("."):
        if isinstance(current, list):
            current = current[int(segment)]
        else:
            current = current[segment]
    return current


def observe(case):
    stage, result = observe_api_case(scenario(**case["inputs"]))
    expected_stage = case.get("stage", "accepted")
    if expected_stage != stage:
        detail = result if stage != "accepted" else "unexpected acceptance"
        raise ValueError(f"{case['id']}: expected {expected_stage}, got {stage}: {detail}")
    values = {}
    missing = []
    if stage == "accepted":
        values = {path: lookup(result, path) for path in case["expected"]}
        for path in case.get("absent", []):
            try:
                lookup(result, path)
            except KeyError:
                missing.append(path)
    else:
        group, error = case["error"]
        if error not in result[group]:
            raise ValueError(f"{case['id']}: expected {error!r} in the {group} error: {result[group]}")
        values = {"rejected": error}
    return {"id": case["id"], "stage": stage, "values": values, "absent": missing}


def collect(fixture):
    from reoptjl import models as api_models, views

    inputs = read_metadata(views.inputs)
    if inputs != read_metadata(views.help):
        raise ValueError("The v3 inputs and help builders disagree")
    outputs = read_metadata(views.outputs)
    in_groups, out_groups, coverage = {}, {}, {}
    for group, entry in sorted(fixture["fields"].items()):
        group_coverage = {}
        for is_input, label, suffix, document, target in (
            (True, "inputs", "Inputs", inputs, in_groups),
            (False, "outputs", "Outputs", outputs, out_groups),
        ):
            model = getattr(api_models, group + suffix)
            metadata = document[group]
            if not metadata or metadata != model.info_dict(model):
                raise ValueError(f"{group}{suffix}: view metadata does not match the model")
            fields = [
                field_record(group, model, name, unit, metadata, is_input=is_input)
                for name, unit in sorted(entry[label].items())
            ]
            target[group] = {"fields": fields}
            if is_input:
                target[group]["constraints"] = {"possible_sets": [], "rules": []}
                if "possible_sets" in metadata:
                    raise ValueError(f"{group}: pilot mapping must reconcile alternative input sets")
            group_coverage[label] = {
                "selected": sorted(entry[label]),
                "other_advertised": sorted(metadata.keys() - entry[label].keys() - {"possible_sets"}),
                "selected_unadvertised": sorted(entry[label].keys() - metadata.keys()),
                "other_unadvertised_model_fields": sorted(
                    {field.attname for field in model._meta.fields}
                    - metadata.keys() - entry[label].keys() - {"id", "meta_id"}
                ),
            }
        coverage[group] = group_coverage
    envelope = {"schema_version": 1, "api_major": 3, "scope": "pilot"}
    return {
        "reopt_api_inputs.json": {**envelope, "groups": in_groups},
        "reopt_api_outputs.json": {**envelope, "groups": out_groups},
        "api_pilot_evidence.json": {"coverage": coverage, "observations": [observe(case) for case in fixture["cases"]]},
    }


def collect_full(fixture):
    from reoptjl import models as api_models

    mapping = json.loads(MAP.read_text(encoding="utf-8"))
    validate_topics(mapping)
    inventory = collect_metadata(mapping, configure=False)
    if inventory["problems"]:
        raise ValueError("Full export has unreconciled v3 coverage:\n" + "\n".join(inventory["problems"]))
    envelope = {"schema_version": 1, "api_major": 3, "scope": "full"}
    documents = {}
    for direction in DIRECTIONS:
        groups = {}
        for group, entry in inventory["groups"][direction].items():
            model = getattr(api_models, entry["topic"]["model"])
            metadata = entry["metadata_fields"]
            units = fixture["fields"].get(group, {}).get(direction, {})
            fields = [
                field_record(group, model, name, units.get(name), metadata, is_input=direction == "inputs", full=True)
                for name in sorted(metadata.keys() | entry["reconciled_unadvertised"].keys())
            ]
            groups[group] = {"fields": fields}
            if direction == "inputs":
                constraints = {"possible_sets": entry["possible_sets"], "rules": []}
                if entry["possible_sets"]:
                    constraints["declaration_source"] = source(f"{model.__name__}.possible_sets")
                groups[group]["constraints"] = constraints
        documents[f"reopt_api_{direction}.json"] = {**envelope, "groups": groups}
    full_probes = json.loads((MAP.parent / "full_api_probes.json").read_text(encoding="utf-8"))
    documents["api_full_evidence.json"] = {
        "deferrals": mapping["deferred_pending_verification"],
        "observations": [observe(case) for case in [*fixture["cases"], *full_probes]],
    }
    return documents


def export_from(database, data, fixture, scope):
    configure_api_probe(database)
    try:
        create_probe_tables(data)
        return collect_full(fixture) if scope == "full" else collect(fixture)
    finally:
        connections.close_all()


def compose_database():
    password = Path("/run/secrets/pilot_db_password").read_text(encoding="ascii").strip()
    if not re.fullmatch(r"[a-f0-9]{48}", password):
        raise ValueError("Missing or invalid per-run Compose pilot credential")
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "docs_pilot",
        "HOST": "database",
        "PORT": 5432,
        "USER": "docs_pilot",
        "PASSWORD": password,
        "OPTIONS": {"sslmode": "disable", "connect_timeout": 5},
    }, Path("/var/lib/postgresql/18/docker")


def main():
    parser = argparse.ArgumentParser(description="Export v3 metadata from a disposable cluster")
    parser.add_argument("--scope", choices=("pilot", "full"), required=True)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--database", choices=("native", "compose"), default="native")
    args = parser.parse_args()
    if not args.out.is_dir() or any(args.out.iterdir()):
        parser.error("--out must be an existing empty staging directory")
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    if args.database == "compose":
        database, data = compose_database()
        documents = export_from(database, data, fixture, args.scope)
    else:
        bin_dir = os.environ.get("REOPT_PILOT_PG_BIN")
        if not bin_dir:
            parser.error("set REOPT_PILOT_PG_BIN to a PostgreSQL 18 binary directory")
        with temporary_postgres(Path(bin_dir)) as (database, data):
            documents = export_from(database, data, fixture, args.scope)
    for name, document in documents.items():
        (args.out / name).write_text(
            json.dumps(document, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8", newline="\n",
        )


if __name__ == "__main__":
    main()

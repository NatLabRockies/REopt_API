import json
from functools import cache
from itertools import product
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import ValidationError
from referencing import Registry, Resource


CONTRACT_DIR = Path(__file__).resolve().parents[1] / "data" / "contracts"
SNAPSHOTS = ("reopt_api_inputs", "reopt_api_outputs", "reopt_jl_schema", "resolved_inputs")


@cache
def load_contracts(directory: Path = CONTRACT_DIR) -> dict[str, Draft202012Validator]:
    schemas = {}
    for name in ("common", *SNAPSHOTS):
        path = directory / f"{name}.v1.schema.json"
        schema = json.loads(path.read_text(encoding="utf-8"))
        Draft202012Validator.check_schema(schema)
        if not isinstance(schema, dict) or "$id" not in schema:
            raise ValueError(f"{path.name}: expected a versioned schema object with an $id")
        schemas[name] = schema
    registry = Registry().with_resources(
        (schema["$id"], Resource.from_contents(schema)) for schema in schemas.values()
    )
    return {
        f"{name}.json": Draft202012Validator(schemas[name], registry=registry)
        for name in SNAPSHOTS
    }


def require_layer(source: dict, expected: str, location: str) -> None:
    if source["layer"] != expected:
        raise ValidationError(f"{location}: expected {expected} provenance, got {source['layer']}")


def same_literal(left: object, right: object) -> bool:
    # Python equates booleans and numbers; JSON does not.
    return isinstance(left, bool) == isinstance(right, bool) and left == right


def matches(when: dict, assignment: dict) -> bool:
    return all(key in assignment and same_literal(value, assignment[key]) for key, value in when.items())


def validate_conditions(default: dict, location: str) -> None:
    cases = [case["when"] for case in default["cases"]]
    for index, when in enumerate(cases):
        if any(matches(earlier, when) for earlier in cases[:index]):
            raise ValidationError(f"{location}: conditional case {index + 1} is shadowed by an earlier case")

    if "domains" not in default:
        return
    domains = default["domains"]
    dependencies = set().union(*(when.keys() for when in cases))
    if set(domains) != dependencies or any(
        not any(same_literal(value, allowed) for allowed in domains[key])
        for when in cases
        for key, value in when.items()
    ):
        raise ValidationError(f"{location}: conditional cases must match the declared domains")

    for values in product(*domains.values()):
        assignment = dict(zip(domains, values, strict=True))
        if not any(matches(when, assignment) for when in cases):
            raise ValidationError(f"{location}: uncovered conditional assignment {assignment!r}")


def validate_default(
    default: dict, layer: str, location: str, shape: Draft202012Validator | None,
) -> None:
    require_layer(default["source"], layer, location)
    kind = default["kind"]
    values = []
    if kind == "static":
        values.append(default["value"])
    elif kind == "conditional":
        validate_conditions(default, location)
        values.extend(case["value"] for case in default["cases"])
        if "fallback" in default:
            values.append(default["fallback"]["value"])
    elif kind == "lookup":
        require_layer(default["reference"], layer, f"{location}.reference")
    elif kind == "calculated":
        require_layer(default["implementation"], layer, f"{location}.implementation")

    if shape is not None:
        for value in values:
            if not shape.is_valid(value):
                raise ValidationError(f"{location}: default value {value!r} does not match the field shape")


def validate_snapshot(filename: str, document: object) -> None:
    contracts = load_contracts()
    if filename not in contracts:
        raise ValueError(f"No documentation contract for {filename!r}")
    contracts[filename].validate(document)
    if not isinstance(document, dict):
        raise ValidationError("Snapshot must be an object")

    layer = "julia" if filename == "reopt_jl_schema.json" else "api"
    for group, data in document["groups"].items():
        ids = set()
        for field in data["fields"]:
            field_id = field["id"]
            if not field_id.startswith(f"{group}."):
                raise ValidationError(f"{group}: field ID {field_id!r} is in the wrong group")
            if field_id in ids:
                raise ValidationError(f"{group}: duplicate field ID {field_id!r}")
            ids.add(field_id)
            require_layer(field["source"], layer, field_id)
            Draft202012Validator.check_schema(field["shape"])
            shape = Draft202012Validator(field["shape"], registry=Registry())
            for rule in field.get("required_when", []):
                require_layer(rule["source"], layer, f"{field_id}.required_when")
            for role, expected in (
                ("declaration", "api"),
                ("standalone_julia", "julia"),
                ("julia_for_api", "julia"),
            ):
                if role in field:
                    validate_default(field[role], expected, f"{field_id}.{role}", shape if layer == expected else None)
            if "web_tool_prefill" in field:
                validate_default(field["web_tool_prefill"]["default"], "web_tool", f"{field_id}.web_tool_prefill", None)
            if "effective_api" in field:
                effective = field["effective_api"]
                validate_default(effective["default"], "api", f"{field_id}.effective_api", shape)
                for rule in effective["rules"]:
                    require_layer(rule["source"], "api", f"{field_id}.effective_api.rules")

        if "constraints" in data:
            if "declaration_source" in data["constraints"]:
                require_layer(data["constraints"]["declaration_source"], layer, f"{group}.constraints.declaration_source")
            for alternative in data["constraints"]["possible_sets"]:
                missing = sorted(f"{group}.{name}" for name in alternative if f"{group}.{name}" not in ids)
                if missing:
                    raise ValidationError(f"{group}: possible_sets references unknown fields {missing}")
            for rule in data["constraints"]["rules"]:
                require_layer(rule["source"], layer, f"{group}.constraints")

import argparse
import json
import math
from pathlib import Path

from bs4 import BeautifulSoup

from .validate_contracts import validate_snapshot


DOCS = Path(__file__).resolve().parents[1]
TOPICS = {"PV": "pv", "ElectricStorage": "electric_storage", "Generator": "generator", "CHP": "chp"}
API_SOURCE = {"layer": "api", "file": "reoptjl/validators.py", "symbol": "InputValidator.cross_clean"}
CHP_SOURCE = {"layer": "api", "file": "reoptjl/models.py", "symbol": "CHPInputs.clean"}
MARKUP = str.maketrans({char: f"&#{ord(char)};" for char in "\\`$|&<>[](){}*_!#:+-~"})


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, document):
    path.write_text(json.dumps(document, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8", newline="\n")


def same_value(left, right):
    if isinstance(left, dict) and isinstance(right, dict):
        return left.keys() == right.keys() and all(same_value(left[key], right[key]) for key in left)
    if isinstance(left, list) and isinstance(right, list):
        return len(left) == len(right) and all(same_value(a, b) for a, b in zip(left, right))
    return isinstance(left, bool) == isinstance(right, bool) and left == right


def same_case_values(expected, observed, tolerances):
    if not tolerances:
        return same_value(expected, observed)
    if not isinstance(observed, dict) or expected.keys() != observed.keys() or not tolerances.keys() <= expected.keys():
        return False
    for field, value in expected.items():
        actual = observed[field]
        if field not in tolerances:
            if not same_value(value, actual):
                return False
            continue
        tolerance = tolerances[field]
        if (type(tolerance) not in (int, float) or not math.isfinite(tolerance) or tolerance <= 0
                or not isinstance(value, list) or not isinstance(actual, list) or len(value) != len(actual)
                or not all(type(a) in (int, float) and type(b) in (int, float)
                           and math.isfinite(a) and math.isfinite(b) and abs(a - b) <= tolerance
                           for a, b in zip(value, actual))):
            return False
    return True


def compare_cases(fixtures, observations):
    expected_ids = [case["id"] for case in fixtures]
    observed_ids = [case["id"] for case in observations]
    if (len(set(expected_ids)) != len(expected_ids) or len(set(observed_ids)) != len(observed_ids)
            or set(expected_ids) != set(observed_ids)):
        raise ValueError("Pilot observation IDs do not match the independent fixtures")
    by_id = {case["id"]: case for case in observations}
    for fixture in fixtures:
        case = by_id[fixture["id"]]
        stage = fixture.get("stage", "accepted")
        expected = fixture["expected"] if stage == "accepted" else {"rejected": fixture["error"][1]}
        if (case["stage"] != stage or not same_case_values(expected, case["values"], fixture.get("series_abs_tolerance", {}))
                or sorted(fixture.get("absent", [])) != sorted(case["absent"])):
            raise ValueError(f"{case['id']}: expected {stage} {expected} and omissions {fixture.get('absent', [])}, got {case}")
    return by_id


def calculated(dependencies, source=API_SOURCE):
    return {"kind": "calculated", "source": source, "implementation": source, "dependencies": dependencies}


def classified_default(field, observations):
    field_id = field["id"]
    no_api_cost = {
        "PV.installed_cost_per_kw": "pv-grid",
        "ElectricStorage.installed_cost_per_kw": "storage-omitted",
        "ElectricStorage.installed_cost_per_kwh": "storage-omitted",
        "CHP.prime_mover": "chp-single",
        "CHP.fuel2_cost_per_mmbtu": "chp-single",
    }
    rules = []
    explicit = "preserved"
    if field_id in no_api_cost:
        probe = no_api_cost[field_id]
        if field_id not in observations[probe]["absent"]:
            raise ValueError(f"{field_id} is not omitted in {probe}")
        source = CHP_SOURCE if field_id.startswith("CHP.") else API_SOURCE
        default = {"kind": "none", "source": source}
    elif field_id == "PV.tilt":
        default = calculated(["PV.array_type"])
    elif field_id == "PV.operating_reserve_required_fraction":
        default = calculated(["Settings.off_grid_flag", field_id])
        explicit = "conditional"
        rules.append({
            "description": "Grid-connected validation forces zero even for submitted values. Off-grid validation preserves explicit values.",
            "source": API_SOURCE, "probe_ids": ["pv-grid", "pv-off-grid"],
        })
    elif field_id == "Generator.installed_cost_per_kw":
        off_grid, outage = "Settings.off_grid_flag", "Generator.only_runs_during_grid_outage"
        default = {
            "kind": "conditional", "source": API_SOURCE, "domains": {off_grid: [False, True], outage: [False, True]},
            "cases": [
                {"when": when, "probe_id": probe, "value": observations[probe]["values"][field_id]}
                for when, probe in (
                    ({off_grid: True}, "generator-off-grid"),
                    ({off_grid: False, outage: True}, "generator-grid-outage"),
                    ({off_grid: False, outage: False}, "generator-grid-continuous"),
                )
            ],
        }
    elif field_id == "Generator.replace_cost_per_kw":
        default = calculated(["Settings.off_grid_flag", "Generator.installed_cost_per_kw"])
    elif field_id == "Generator.sells_energy_back_to_grid":
        default = field["declaration"]
        if not same_value(default["value"], observations["generator-grid-outage"]["values"][field_id]):
            raise ValueError(f"{field_id} declaration and observed default disagree")
        rules.append({
            "description": "Accepted and forwarded in the grid-connected probe but not advertised by v3 help.",
            "source": field["source"], "probe_ids": ["generator-explicit-zero"],
        })
    elif field_id == "CHP.fuel2_type":
        default = calculated(["CHP.fuel2_cost_per_mmbtu", "CHP.fuel2_switch_start_year"], CHP_SOURCE)
    else:
        raise ValueError(f"No effective API mapping for {field_id}")
    return {"default": default, "explicit_values": explicit, "rules": rules}


def resolve(api, julia, observations):
    julia_fields = {row["id"]: row for group in julia["groups"].values() for row in group["fields"]}
    groups = {}
    for name, group in api["groups"].items():
        rows = []
        for field in sorted(group["fields"], key=lambda row: row["id"]):
            field_id = field["id"]
            row = {**field, "effective_api": classified_default(field, observations)}
            if field_id in julia_fields:
                standalone = julia_fields.pop(field_id)
                if field["units"] != standalone["units"]:
                    raise ValueError(f"Inconsistent API and Julia units for {field_id}")
                row["standalone_julia"] = standalone["standalone_julia"]
            rows.append(row)
        groups[name] = {**group, "fields": rows}
    if julia_fields:
        raise ValueError(f"Unmapped Julia pilot fields: {sorted(julia_fields)}")
    return {**api, "groups": groups, "reopt_jl": julia["reopt_jl"]}


def cell(value):
    return " ".join(str(value).split()).translate(MARKUP)


def as_json(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False)


def table(headers, rows):
    lines = ["```{list-table}", ":header-rows: 1", ""]
    for row in (headers, *rows):
        rendered = [cell(item) for item in row]
        lines.extend([f"* - {rendered[0]}", *(f"  - {item}" for item in rendered[1:])])
    return "\n".join([*lines, "```", ""])


def summary(default):
    kind = default["kind"]
    if kind == "static":
        return as_json(default["value"])
    if kind == "conditional":
        return "; ".join(
            " and ".join(f"{key} = {as_json(value)}" for key, value in case["when"].items())
            + f": {as_json(case['value'])}" for case in default["cases"]
        )
    if kind == "calculated":
        return f"Computed by {default['implementation']['symbol']}; see the verified scenarios below."
    if kind == "none":
        return "No value assigned at this stage."
    raise ValueError(f"Unsupported pilot table default {kind!r}")


def units(field):
    return field["units"].get("label", field["units"]["status"])


def render_topic(name, resolved, outputs, cases):
    fields = resolved["groups"][name]["fields"]
    notes = []
    for field in fields:
        note = f"{field['id']} — API source: {field['source']['file']}:{field['source']['symbol']}."
        if field["bounds"]:
            note += " Bounds: " + ", ".join(f"{key} {value}" for key, value in field["bounds"].items()) + "."
        if field["choices"]:
            note += f" Allowed values: {', '.join(map(str, field['choices']))}."
        if "standalone_julia" in field:
            julia_source = field["standalone_julia"]["source"]
            note += f" Julia source: {julia_source['file']}:{julia_source['symbol']}."
        notes.append(f"- {cell(note)}")
        notes.extend(
            f"  - {cell(rule['description'])} ({cell(rule['source']['symbol'])})"
            for rule in [*field["effective_api"]["rules"], *field["required_when"]]
        )
    return "\n".join([
        "<!-- AUTO-GENERATED PILOT FRAGMENT; DO NOT EDIT -->",
        "", "## Selected inputs", "",
        table(("Input", "Units", "Django declaration", "When omitted from v3 API input", "Standalone Julia"), [
            (field["id"], units(field), summary(field["declaration"]), summary(field["effective_api"]["default"]),
             summary(field["standalone_julia"]) if "standalone_julia" in field else "Not mapped in this pilot")
            for field in fields
        ]),
        "## Sources and validation notes", "", *notes,
        "", "## Selected outputs", "",
        table(("Output", "Units", "Description"), [
            (field["id"], units(field), field["description"]) for field in outputs["groups"][name]["fields"]
        ]),
        "## Runtime observations", "",
        "Observed values are shown separately for API validation and standalone Julia. The API does not run the optimizer in these probes.",
        "",
        table(("Runtime and probe", "Submitted values", "Observed values", "Omitted or validation stage"), [
            (f"{layer}: {case['id']}", as_json(case["inputs"]), as_json(observation["values"]),
             ", ".join(observation["absent"]) or observation["stage"])
            for layer, case, observation in cases if case["topic"] == name
        ]),
    ])


def generate(api_root, julia_root, out, *, runtime="native"):
    if not out.is_dir() or any(out.iterdir()):
        raise ValueError("Renderer requires an existing empty staging output directory")
    documents = {}
    for root, name in (
        (api_root, "reopt_api_inputs.json"), (api_root, "reopt_api_outputs.json"), (julia_root, "reopt_jl_schema.json"),
    ):
        document = load_json(root / name)
        validate_snapshot(name, document)
        if document["scope"] != "pilot" or set(document["groups"]) != TOPICS.keys():
            raise ValueError(f"{name} must cover just the four pilot groups")
        documents[name] = document

    api_fixture = load_json(DOCS / "data" / "pilot" / "api.json")
    julia_fixture = load_json(DOCS / "data" / "pilot" / "julia.json")
    api_evidence = load_json(api_root / "api_pilot_evidence.json")
    julia_evidence = load_json(julia_root / "julia_pilot_evidence.json")
    api_observed = compare_cases(api_fixture["cases"], api_evidence["observations"])
    julia_observed = compare_cases(julia_fixture, julia_evidence)
    cases = [
        (layer, case, observed[case["id"]])
        for layer, fixtures, observed in (
            ("API", api_fixture["cases"], api_observed), ("Julia", julia_fixture, julia_observed),
        )
        for case in fixtures
    ]
    resolved = resolve(documents["reopt_api_inputs.json"], documents["reopt_jl_schema.json"], api_observed)
    validate_snapshot("resolved_inputs.json", resolved)
    documents["resolved_inputs.json"] = resolved
    fragments = {
        slug: render_topic(name, resolved, documents["reopt_api_outputs.json"], cases)
        for name, slug in TOPICS.items()
    }

    scope_note = (
        "Draft for technical review. Scoped field selection only; not a full API reference or a Compose gate result."
        if runtime == "native" else
        "Draft for technical review. Scoped field selection only; generated using the isolated Compose pilot."
    )
    sections = [
        "# Four-technology pilot comparison", "",
        scope_note,
        "", f"REopt version: `{resolved['reopt_jl']['version']}`; tree: `{resolved['reopt_jl']['tree_hash']}`.",
        "", f"Matched {len(api_observed)} API and {len(julia_observed)} Julia observations to independent fixtures.",
        "Numeric observations are compared exactly for these discrete defaults and selected outcomes.", "",
    ]
    for name, slug in TOPICS.items():
        sections.extend([f"## {name}", "", f"[Rendered page](html/technologies/{slug}.html)", ""])
        for direction, details in api_evidence["coverage"][name].items():
            sections.extend([
                f"- {direction}: selected {', '.join(details['selected'])}.",
                f"- {direction}: {len(details['other_advertised'])} other advertised fields were outside the pilot; "
                "see `schemas/api_pilot_evidence.json` for names.",
            ])
            for category in ("selected_unadvertised", "other_unadvertised_model_fields"):
                if details[category]:
                    sections.append(f"- {category.replace('_', ' ')}: {', '.join(details[category])}.")
        sections.append("")
        for layer, case, observed in cases:
            if case["topic"] == name:
                expected = case.get("expected", {"rejected": case.get("error", [None, None])[1]})
                sections.extend([
                    f"- **{layer}: {case['id']}** ({observed['stage']})",
                    f"  - Inputs: `{as_json(case['inputs'])}`",
                    f"  - Expected: `{as_json(expected)}`; observed: `{as_json(observed['values'])}`",
                    f"  - Expected omissions: `{as_json(case.get('absent', []))}`; observed: `{as_json(observed['absent'])}`",
                ])
        sections.append("")
    sections.extend([
        "## Open review items", "",
        "- Reconcile the Generator export flag omitted from v3 help with the field accepted by the validator.",
        "- Check API-to-Julia mappings independently; no Web Tool defaults or equivalent post-forwarding behavior are inferred.",
        ("- Complete the Compose run and technical review before Phase 2C." if runtime == "native"
         else "- Compare with the native pilot and record technical review before Phase 2C."), "",
    ])

    (out / "schemas").mkdir()
    for name, document in {**documents, "api_pilot_evidence.json": api_evidence,
                           "julia_pilot_evidence.json": julia_evidence}.items():
        write_json(out / "schemas" / name, document)
    (out / "fragments").mkdir()
    for slug, fragment in fragments.items():
        (out / "fragments" / f"{slug}.md").write_text(fragment, encoding="utf-8", newline="\n")
    (out / "report.md").write_text("\n".join(sections), encoding="utf-8", newline="\n")


def verify_rendered(out):
    chapter_dir = out / "html" / "technologies"
    chapter = BeautifulSoup((chapter_dir / "index.html").read_text(encoding="utf-8"), "html.parser")
    navigation = {link.get("href") for link in chapter.select("main a[href]")}
    layers = [
        ("API", load_json(DOCS / "data" / "pilot" / "api.json")["cases"],
         load_json(out / "schemas" / "api_pilot_evidence.json")["observations"]),
        ("Julia", load_json(DOCS / "data" / "pilot" / "julia.json"),
         load_json(out / "schemas" / "julia_pilot_evidence.json")),
    ]
    checked = [(layer, cases, compare_cases(cases, observed)) for layer, cases, observed in layers]
    for topic, slug in TOPICS.items():
        page = f"{slug}.html"
        if page not in navigation:
            raise ValueError(f"{page} is missing from the rendered pilot navigation")
        html = BeautifulSoup((chapter_dir / page).read_text(encoding="utf-8"), "html.parser")
        rows = [[td.get_text(" ", strip=True) for td in tr.find_all("td")] for tr in html.select("main tr")]
        for layer, cases, observations in checked:
            for case in (case for case in cases if case["topic"] == topic):
                observation = observations[case["id"]]
                expected_row = [
                    f"{layer}: {case['id']}", as_json(case["inputs"]), as_json(observation["values"]),
                    ", ".join(observation["absent"]) or observation["stage"],
                ]
                if expected_row not in rows:
                    raise ValueError(f"{page} is missing the exact rendered values for {layer} probe {case['id']}")


def main():
    parser = argparse.ArgumentParser(description="Resolve and render only the four-technology pilot")
    for option in ("api", "julia", "out"):
        parser.add_argument(f"--{option}", type=Path, required=True)
    args = parser.parse_args()
    generate(args.api, args.julia, args.out)


if __name__ == "__main__":
    main()

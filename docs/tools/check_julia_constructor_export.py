import argparse
import tempfile
import tomllib
from pathlib import Path

from .bootstrap_export import ComposeRun, REPO
from .check_api_handoff import expand_repeated_values, load_handoff_cases
from .generate_doc_tables import compare_cases, load_json, same_value, write_json
from .inventory_inputs import BUILD, MAP
from .resolve_verified_defaults import coverage, require_complete, review_disagreement
from .run_pilot import publish
from .validate_contracts import validate_snapshot


CONSTRUCTOR_FIXTURES = ("julia_constructor_probes.json", "julia_thermal_constructor_probes.json",
                        "julia_storage_constructor_probes.json", "julia_thermal_context_constructor_probes.json",
                        "julia_financial_constructor_probes.json", "julia_load_constructor_probes.json",
                        "julia_grid_constructor_probes.json", "julia_chp_constructor_probes.json",
                        "julia_ghp_constructor_probes.json")


def load_fixtures():
    fixtures = {}
    for filename in CONSTRUCTOR_FIXTURES:
        batch = load_json(MAP.parent / filename)
        if fixtures.keys() & batch.keys():
            raise ValueError(f"{filename}: duplicate Julia constructor groups")
        fixtures.update(batch)
    return fixtures


def transformed_input_evidence(fixtures, verified, unmatched_ids):
    evidence = {}
    for group, spec in fixtures.items():
        for case in spec["cases"]:
            for name, outputs in case.get("transformed", {}).items():
                field = f"{group}.{name}"
                if field not in unmatched_ids or name not in case["inputs"]:
                    raise ValueError(f"{case['id']}: transformed evidence must name an unmatched, supplied API input: {field}")
                if (not isinstance(outputs, list) or not outputs or not all(isinstance(output, str) for output in outputs)
                        or len(set(outputs)) != len(outputs)
                        or not set(outputs) <= verified[case["id"]]["values"].keys()):
                    raise ValueError(f"{case['id']}: {field} must reference distinct verified outputs")
                link = {"probe_id": case["id"], "observed_fields": sorted(outputs)}
                if "http" in case:
                    link["transport"] = "synthetic_http"
                evidence.setdefault(field, []).append(link)
    return {field: sorted(rows, key=lambda row: row["probe_id"]) for field, rows in sorted(evidence.items())}


def verify_export(snapshot, observations, fixtures, api, resolved, *, scope="partial"):
    validate_snapshot("reopt_jl_schema.json", snapshot)
    export_groups = {group for group, spec in fixtures.items() if spec.get("fields") != []}
    if scope not in {"partial", "full"} or snapshot["scope"] != scope or snapshot["groups"].keys() != export_groups:
        raise ValueError("Constructor export does not match the requested scope and verified fixture groups")
    manifest = tomllib.loads((REPO / "julia_src" / "Manifest.toml").read_text(encoding="utf-8"))
    pin, = manifest["deps"]["REopt"]
    if snapshot["reopt_jl"] != {"version": pin["version"], "tree_hash": pin["git-tree-sha1"]}:
        raise ValueError("Constructor export is from a different REopt pin")
    validate_snapshot("resolved_inputs.json", resolved)
    if resolved["reopt_jl"] != snapshot["reopt_jl"]:
        raise ValueError("The live API evidence and Julia constructor export do not use the same REopt pin")

    cases = [expand_repeated_values(case) for group in fixtures.values() for case in group["cases"]]
    verified = compare_cases(cases, observations)
    api_ids = {row["id"] for group in api["groups"].values() for row in group["fields"]}
    mappings = load_json(MAP.with_name("julia_topics.json"))
    if mappings.keys() != api["groups"].keys():
        raise ValueError("Julia topic mappings must classify every live API input group")
    effective_api = {row["id"]: row["effective_api"]["default"]
                     for group in resolved["groups"].values() for row in group["fields"]}
    counts = {}
    exported_ids = set()
    examples = []
    for group, spec in fixtures.items():
        if group not in export_groups:
            continue
        rows = snapshot["groups"][group]["fields"]
        baseline = verified[spec["cases"][0]["id"]]["values"]
        expected = {f"{group}.{name}" for name in spec.get("fields", baseline)}
        if {row["id"] for row in rows} != expected or not expected <= api_ids:
            raise ValueError(f"{group}: constructor field set differs from verified API-mapped fixture fields")
        exported_ids.update(expected)
        for row in rows:
            name = row["id"].partition(".")[2]
            default = row["standalone_julia"]
            if name in spec.get("conditional", {}):
                rule = spec["conditional"][name]
                expected_rule = {"kind": "conditional", "domains": rule["domains"], "cases": [
                    {**{"when": case["when"], "probe_id": case["probe"]}, "value": verified[case["probe"]]["values"][name]}
                    for case in rule["cases"]
                ]}
            elif name in spec.get("calculated", {}):
                expected_rule = {"kind": "calculated", "dependencies": spec["calculated"][name]}
            else:
                expected_rule = {"kind": "static", "value": baseline[name]}
            if any(not same_value(default.get(key), value) for key, value in expected_rule.items()):
                raise ValueError(f"{row['id']}: exported default rule differs from verified evidence")
            api_rule = effective_api[row["id"]]
            if api_rule["kind"] == default["kind"] == "static" and not same_value(api_rule["value"], default["value"]):
                examples.append({"field": row["id"], "api": api_rule["value"], "standalone_julia": default["value"],
                                 "julia_probe": spec["cases"][0]["id"]})
        counts[group] = len(rows)
    api_only = {row["id"] for group, spec in api["groups"].items() if mappings[group]["status"] == "api_only"
                for row in spec["fields"]}
    api_wrapper = {f"{group}.{name}": reason for group, spec in mappings.items()
                   for name, reason in spec.get("api_wrapper_fields", {}).items()}
    if not api_wrapper.keys() <= api_ids - api_only or not all(reason.strip() for reason in api_wrapper.values()):
        raise ValueError("API wrapper mappings must name live fields in mixed groups and include a rationale")
    api_only.update(api_wrapper)
    if api_only & exported_ids:
        raise ValueError("API-only fields cannot have standalone Julia exports")
    unmatched_ids = api_ids - exported_ids - api_only
    transformed = transformed_input_evidence(fixtures, verified, unmatched_ids)
    unmatched, unprobed = {}, {}
    for field in sorted(unmatched_ids):
        group = field.partition(".")[0]
        unmatched.setdefault(group, []).append(field)
        if field not in transformed:
            unprobed.setdefault(group, []).append(field)
    if scope == "full":
        expected = {"transformed_fields": sorted(transformed), "api_wrapper_fields": sorted(api_wrapper),
                    "api_only_groups": sorted(group for group in mappings if mappings[group]["status"] == "api_only")}
        if snapshot["input_coverage"] != expected or unprobed or fixtures.keys() != api["groups"].keys() - set(expected["api_only_groups"]):
            raise ValueError("Full standalone coverage must match the verified evidence and live API inventory")
    return {"scope": f"{scope}_standalone_constructor_defaults", "reopt_jl": snapshot["reopt_jl"],
            "group_field_counts": counts, "field_count": sum(counts.values()), "probe_count": len(verified),
            "probed_groups_without_exported_defaults": sorted(fixtures.keys() - export_groups),
            "api_groups_without_constructor_probes": sorted(api["groups"].keys() - fixtures.keys()),
            "api_only_fields": sorted(api_only),
            "api_wrapper_field_reasons": api_wrapper,
            "mapped_api_fields_without_same_id_export": unmatched,
            "transformed_input_evidence": transformed,
            "mapped_api_fields_without_export_or_transformed_evidence": unprobed,
            "different_static_stage_values": sorted(examples, key=lambda row: row["field"])}


def integrate_standalone_evidence(api, resolved, snapshot, summary, fixtures, mappings):
    baseline = coverage(api, resolved)
    if baseline["missing_count"]:
        raise ValueError(f"Cannot integrate standalone evidence with {baseline['missing_count']} unresolved API fields")
    if resolved["scope"] != "partial" or snapshot["scope"] not in {"partial", "full"} or resolved["reopt_jl"] != snapshot["reopt_jl"]:
        raise ValueError("Integration requires a partial API resolution and a matching standalone Julia pin")
    ids = {row["id"] for group in resolved["groups"].values() for row in group["fields"]}
    defaults = {row["id"]: row["standalone_julia"] for group in snapshot["groups"].values() for row in group["fields"]}
    transformed = summary["transformed_input_evidence"]
    api_only = set(summary["api_only_fields"])
    if defaults.keys() | transformed.keys() | api_only != ids or len(defaults) + len(transformed) + len(api_only) != len(ids):
        raise ValueError("Standalone evidence must classify each resolved API field exactly once")

    def enrich(group, row):
        field_id = row["id"]
        row = dict(row)
        if field_id in defaults:
            default = defaults[field_id]
            probes = {fixtures[group]["cases"][0]["id"]}
            if default["kind"] == "conditional":
                probes.update(case["probe_id"] for case in default["cases"])
            row["standalone_julia"] = default
            row["standalone_evidence"] = {"kind": "default_rule", "probe_ids": sorted(probes)}
        elif "standalone_julia" in row:
            raise ValueError(f"{field_id}: existing standalone rule lacks verified default-rule evidence")
        elif field_id in transformed:
            row["standalone_evidence"] = {"kind": "transformed", "probes": transformed[field_id]}
        else:
            reason = summary["api_wrapper_field_reasons"].get(field_id) or mappings[group]["reason"]
            row["standalone_evidence"] = {"kind": "api_only", "reason": reason}
        return row

    integrated = {**resolved, "groups": {
        name: {**group, "fields": [enrich(name, row) for row in group["fields"]]}
        for name, group in resolved["groups"].items()
    }}
    validate_snapshot("resolved_inputs.json", integrated)
    return integrated


def runtime_review_report(resolved, summary, api_handoff, prior_disagreements, decisions):
    rows = {row["id"]: row for group in resolved["groups"].values() for row in group["fields"]}
    pin = resolved["reopt_jl"]
    disagreements = []
    for prior in prior_disagreements:
        if prior["reopt_jl"] != pin or prior["field"] not in rows:
            raise ValueError("Earlier runtime comparison does not match the integrated draft")
        evidence = {key: value for key, value in prior.items() if key not in {"status", "review_reference"}}
        disagreements.append(review_disagreement(evidence, decisions))
    for comparison in summary["different_static_stage_values"]:
        field_id = comparison["field"]
        row = rows[field_id]
        api = row["effective_api"]
        standalone = row["standalone_julia"]
        if (api["default"]["kind"] != "static" or standalone["kind"] != "static"
                or not same_value(api["default"]["value"], comparison["api"])
                or not same_value(standalone["value"], comparison["standalone_julia"])
                or comparison["julia_probe"] not in row["standalone_evidence"]["probe_ids"]):
            raise ValueError(f"{field_id}: review evidence does not match the integrated default rules")
        references = {probe for rule in api["rules"] for probe in rule["probe_ids"]}
        probes = sorted(probe for probe in references if probe in api_handoff
                        and field_id in api_handoff[probe]["values"]
                        and same_value(api_handoff[probe]["values"][field_id], comparison["api"]))
        if not probes:
            raise ValueError(f"{field_id}: no matching API handoff observation for static default review")
        disagreements.append(review_disagreement({
            **comparison, "api_probe_ids": probes, "api_source": api["default"]["source"],
            "julia_source": standalone["source"], "reopt_jl": pin,
        }, decisions))
    return {
        "scope": "static_stage_differences_and_wind_lookup",
        "reopt_jl": pin,
        "pending_count": sum(row["status"] == "pending_review" for row in disagreements),
        "disagreements": sorted(disagreements, key=lambda row: row["field"]),
    }


def resolve_full(api, resolved, snapshot, observations, handoff, prior_reviews):
    fixtures = load_fixtures()
    summary = verify_export(snapshot, observations, fixtures, api, resolved, scope="full")
    integrated = integrate_standalone_evidence(api, resolved, snapshot, summary, fixtures,
                                                load_json(MAP.with_name("julia_topics.json")))
    reviews = runtime_review_report(integrated, summary, handoff, prior_reviews,
                                    load_json(MAP.with_name("runtime_disagreement_reviews.json")))
    full = {**integrated, "scope": "full"}
    require_complete({**coverage(api, full), "disagreements": reviews["disagreements"]}, full["scope"])
    return full


def stage_reference_schemas(staged, api, outputs, resolved, snapshot, observations, handoff, prior_reviews):
    validate_snapshot("reopt_api_outputs.json", outputs)
    if outputs["scope"] != "full" or outputs["groups"].keys() != load_json(MAP)["outputs"].keys():
        raise ValueError("Refresh the full live API output declarations before staging full schemas")
    integrated = resolve_full(api, resolved, snapshot, observations, handoff, prior_reviews)
    staged.mkdir()
    for name, payload in (("reopt_api_inputs.json", api), ("reopt_api_outputs.json", outputs),
                          ("reopt_jl_schema.json", snapshot), ("resolved_inputs.json", integrated)):
        write_json(staged / name, payload)


def main():
    parser = argparse.ArgumentParser(description="Verify pinned Julia reference schemas and stage them locally")
    parser.add_argument("--scope", choices=("partial", "full"), default="partial")
    args = parser.parse_args()
    live = BUILD / "api-reference-live"
    api = load_json(live / "evidence" / "reopt_api_inputs.json")
    validate_snapshot("reopt_api_inputs.json", api)
    if api["scope"] != "full" or api["groups"].keys() != load_json(MAP)["inputs"].keys():
        raise ValueError("Refresh the full live API declarations before checking the Julia constructor export")
    fixtures = load_fixtures()
    handoff = compare_cases(load_handoff_cases(), load_json(live / "evidence" / "api_handoff_evidence.json"))
    prior_reviews = load_json(live / "resolution" / "coverage.json")["disagreements"]
    decisions = load_json(MAP.with_name("runtime_disagreement_reviews.json"))
    with tempfile.TemporaryDirectory(prefix="julia-constructor-export-", dir=BUILD) as work:
        root = Path(work)
        api_out, julia = root / "api", root / "julia"
        api_out.mkdir()
        julia.mkdir()
        with ComposeRun(root, api_out, julia) as compose:
            compose.run("run", "-T", "--rm", "--no-deps", "--pull", "never", "julia", "julia", "--startup-file=no",
                        "--project=/opt/julia_src", "/repo/docs/tools/export_reopt_jl_schema.jl",
                        "--scope", args.scope, "--out", "/out")
        filename = "reopt_jl_schema.json" if args.scope == "full" else "reopt_jl_schema.partial.json"
        content = load_json(julia / filename)
        observed = load_json(julia / "julia_constructor_evidence.json")
        resolved = load_json(live / "resolution" / "resolved_inputs.partial.json")
        if args.scope == "full":
            outputs = load_json(live / "evidence" / "reopt_api_outputs.json")
            staged = root / "schemas"
            stage_reference_schemas(staged, api, outputs, resolved, content, observed, handoff, prior_reviews)
            publish(staged, BUILD / "reference-schemas", root / "previous")
            print("Full schemas staged under docs/build/reference-schemas; release generation has not run.")
            return
        summary = verify_export(content, observed, fixtures, api, resolved)
        integrated = integrate_standalone_evidence(api, resolved, content, summary, fixtures,
                                                    load_json(MAP.with_name("julia_topics.json")))
        review = runtime_review_report(integrated, summary, handoff, prior_reviews, decisions)
        write_json(julia / "reopt_jl_schema.partial.json", content)
        write_json(julia / "julia_constructor_evidence.json", observed)
        write_json(julia / "coverage.json", summary)
        write_json(julia / "resolved_inputs.partial.json", integrated)
        write_json(julia / "runtime_review.json", review)
        publish(julia, BUILD / "julia-constructor-export", root / "previous")
    print(f"Verified {summary['field_count']} standalone fields in {summary['probe_count']} Julia probes. "
          "Draft snapshots: docs/build/julia-constructor-export.")


if __name__ == "__main__":
    main()

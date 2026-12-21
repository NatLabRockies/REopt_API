import tempfile
import tomllib
from pathlib import Path

from .bootstrap_export import ComposeRun, REPO
from .generate_doc_tables import compare_cases, load_json, write_json
from .inventory_inputs import BUILD, MAP
from .run_pilot import publish
from .validate_contracts import validate_snapshot


def field_candidates(api_group, julia_group):
    api_names = {field["id"].partition(".")[2] for field in api_group["fields"]}
    keywords = {name for method in julia_group.get("methods", []) for name in method["keywords"]
                if name.isidentifier()}
    stored = julia_group.get("fields", {}).keys()
    return {
        "constructor_keyword_matches": sorted(api_names & keywords),
        "storage_field_matches_only": sorted(api_names & (stored - keywords)),
        "unmatched_api_fields": sorted(api_names - (keywords | stored)),
        "julia_keywords_not_listed_by_api": sorted(keywords - api_names),
    }


def summarize(api, mapping, evidence, api_observations, julia_observations):
    if api["scope"] != "full" or not api["groups"].keys() == mapping.keys() == evidence["groups"].keys():
        raise ValueError("The approved API groups, full export, and Julia mapping must agree")
    groups = {}
    for group, entry in sorted(mapping.items()):
        actual = evidence["groups"][group]
        if actual["status"] != entry["status"]:
            raise ValueError(f"{group}: Julia mapping status changed")
        if actual["status"] != "api_only" and (actual["symbol"] != f"REopt.{entry['symbol']}" or not actual["methods"]):
            raise ValueError(f"{group}: missing or mismatched Julia source evidence")
        groups[group] = {**actual, **field_candidates(api["groups"][group], actual)}
        if "reason" in entry:
            groups[group]["reason"] = entry["reason"]

    api_cost = api_observations["wind-class-lookup"]["values"]["Wind.installed_cost_per_kw"]
    julia_cost = julia_observations["wind-julia-commercial"]["values"]["installed_cost_per_kw"]
    explicit = julia_observations["wind-julia-api-cost"]["values"]["installed_cost_per_kw"]
    return {
        "purpose": "Candidate mapping only: reflected names do not prove forwarding or defaults.",
        "reopt_jl": evidence["reopt_jl"],
        "julia_version": evidence["julia_version"],
        "groups": groups,
        "wind_commercial_comparison": {
            "api_validator_usd_per_kw": api_cost, "standalone_julia_usd_per_kw": julia_cost,
            "julia_constructor_with_explicit_api_cost_usd_per_kw": explicit,
            "status": "match" if api_cost == julia_cost else "disagreement_pending_review",
            "api_probe": "wind-class-lookup", "julia_probe": "wind-julia-commercial",
            "julia_explicit_probe": "wind-julia-api-cost",
        },
        "financial_comparison": {
            "api_omission_probe": api_observations["financial-discount-omitted"],
            "julia_commercial_probe": julia_observations["financial-julia-commercial"],
            "julia_federal_probe": julia_observations["financial-julia-federal"],
            "note": "The API omits the field before forwarding; the standalone Julia helper resolves the sector values.",
        },
    }


def main():
    api = load_json(BUILD / "full-api" / "reopt_api_inputs.json")
    validate_snapshot("reopt_api_inputs.json", api)
    if api["groups"].keys() != load_json(MAP)["inputs"].keys():
        raise ValueError("Refresh the full API export after updating the approved topic map")
    api_fixture = load_json(MAP.parent / "pilot" / "api.json")["cases"] + load_json(MAP.parent / "full_api_probes.json")
    api_observations = compare_cases(api_fixture, load_json(BUILD / "full-api" / "api_full_evidence.json")["observations"])
    mapping = load_json(MAP.parent / "julia_topics.json")
    with tempfile.TemporaryDirectory(prefix="julia-input-map-", dir=BUILD) as work:
        root = Path(work)
        api_dir, julia = root / "api", root / "julia"
        api_dir.mkdir()
        julia.mkdir()
        with ComposeRun(root, api_dir, julia) as compose:
            compose.run("run", "--rm", "--no-deps", "--pull", "never", "julia", "julia", "--startup-file=no",
                        "--project=/opt/julia_src", "/repo/docs/tools/inventory_julia_inputs.jl", "/out")
        evidence = load_json(julia / "julia_input_evidence.json")
        manifest = tomllib.loads((REPO / "julia_src" / "Manifest.toml").read_text(encoding="utf-8"))
        pin, = manifest["deps"]["REopt"]
        if (evidence["julia_version"] != manifest["julia_version"]
                or evidence["reopt_jl"] != {"version": pin["version"], "tree_hash": pin["git-tree-sha1"]}):
            raise ValueError("Julia input inventory does not match the repository pins")
        fixture = load_json(MAP.parent / "julia_mapping_probes.json")
        julia_observations = compare_cases(fixture, evidence["observations"])
        report = summarize(api, mapping, evidence, api_observations, julia_observations)
        write_json(julia / "julia_input_mapping.json", report)
        write_json(julia / "julia_input_evidence.json", evidence)
        publish(julia, BUILD / "julia-mapping", root / "previous")

    counts = {key: sum(len(entry[key]) for entry in report["groups"].values()) for key in (
        "constructor_keyword_matches", "storage_field_matches_only", "unmatched_api_fields",
    )}
    print(f"Accounted for {len(report['groups'])} groups: {counts}")
    print(f"Checked {len(julia_observations)} standalone Julia observations")
    wind = report["wind_commercial_comparison"]
    print(f"Commercial Wind cost (USD/kW): API {wind['api_validator_usd_per_kw']}; "
          f"standalone Julia {wind['standalone_julia_usd_per_kw']} ({wind['status']})")
    print("Candidate report: docs/build/julia-mapping/julia_input_mapping.json")


if __name__ == "__main__":
    main()

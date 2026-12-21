import tempfile
from pathlib import Path

from .bootstrap_export import ComposeRun
from .generate_doc_tables import compare_cases, load_json
from .inventory_inputs import BUILD, DIRECTIONS, MAP
from .run_pilot import publish
from .validate_contracts import validate_snapshot


def main():
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="api-declarations-", dir=BUILD) as work:
        root = Path(work)
        api, julia = root / "api", root / "julia"
        api.mkdir()
        julia.mkdir()
        with ComposeRun(root, api, julia) as compose:
            compose.run("up", "-d", "--wait", "--wait-timeout", "60", "database")
            compose.run("run", "--rm", "--no-deps", "--pull", "never", "api",
                        "python", "-m", "docs.tools.export_api_schema", "--scope", "full", "--out", "/out", "--database", "compose")
            compose.run("run", "--rm", "--no-deps", "--pull", "never", "julia",
                        "julia", "--startup-file=no", "--project=/opt/julia_src", "/repo/docs/tests/financial_defaults.jl")

        mapping = load_json(MAP)
        inventory = load_json(BUILD / "v3-metadata-inventory.json")
        for direction in DIRECTIONS:
            filename = f"reopt_api_{direction}.json"
            document = load_json(api / filename)
            validate_snapshot(filename, document)
            if document["scope"] != "full" or document["groups"].keys() != mapping[direction].keys():
                raise ValueError(f"{filename}: full export does not match the approved group mapping")
            count = 0
            for name, group in document["groups"].items():
                entry = inventory["groups"][direction][name]
                expected = {f"{name}.{field}" for field in entry["metadata_fields"] | entry["reconciled_unadvertised"]}
                actual = {field["id"] for field in group["fields"]}
                if expected != actual:
                    raise ValueError(f"{direction}.{name}: update the inventory before exporting; fields differ: {sorted(expected ^ actual)}")
                count += len(actual)
            print(f"{filename}: checked {len(document['groups'])} groups and {count} fields")

        cases = load_json(MAP.parent / "pilot" / "api.json")["cases"] + load_json(MAP.parent / "full_api_probes.json")
        evidence = load_json(api / "api_full_evidence.json")
        if evidence["deferrals"] != mapping["deferred_pending_verification"]:
            raise ValueError("Full API evidence deferrals differ from the approved map")
        compare_cases(cases, evidence["observations"])
        print(f"Matched {len(cases)} API observations against the independent fixtures")
        publish(api, BUILD / "full-api", root / "previous")
    print("Validated API declarations staged under docs/build/full-api; no reference snapshots replaced.")


if __name__ == "__main__":
    main()

import argparse
import json
import tempfile
from pathlib import Path

from .bootstrap_export import ComposeRun
from .inventory_inputs import BUILD, MAP


FIXTURE = MAP.parent / "api_handoff_probes.json"


def chp_fuel_cases():
    fixture = json.loads((FIXTURE.parent / "chp_fuel_handoff_probes.json").read_text(encoding="utf-8"))
    suffixes = ("CO2", "NOx", "PM25", "SO2")
    primary = ["fuel_renewable_energy_fraction", *(f"emissions_factor_lb_{name}_per_mmbtu" for name in suffixes)]
    secondary = ["fuel2_renewable_energy_fraction", *(f"fuel2_emissions_factor_lb_{name}_per_mmbtu" for name in suffixes)]
    cases = [{
        "id": f"chp-standard-fuel-{fuel}",
        "inputs": {"CHP": {"fuel_type": fuel, "fuel2_type": fuel, "fuel_cost_per_mmbtu": 7,
                           "fuel2_cost_per_mmbtu": 9, "fuel2_switch_start_year": 5}},
        "expected": {f"CHP.{name}": value for fields in (primary, secondary)
                     for name, value in zip(fields, values, strict=True)},
    } for fuel, values in fixture["standard_fuels"].items()]
    for case in fixture["cases"]:
        if case["id"] == "chp-series-resampled":
            for spec, field in ((case["inputs"]["CHP"], "production_factor_series"),
                                (case["expected"], "CHP.production_factor_series")):
                pattern = spec[field]
                spec[field] = pattern["repeat"] * pattern["count"]
        cases.append(case)
    return cases


def expand_repeated_values(value):
    if isinstance(value, dict):
        if value.keys() == {"repeat", "count"}:
            return expand_repeated_values(value["repeat"]) * value["count"]
        if value.keys() == {"concat"}:
            return [item for segment in value["concat"] for item in expand_repeated_values(segment)]
        return {key: expand_repeated_values(item) for key, item in value.items()}
    if isinstance(value, list):
        return [expand_repeated_values(item) for item in value]
    return value


def load_handoff_cases():
    cases = json.loads(FIXTURE.read_text(encoding="utf-8"))
    batches = [json.loads((FIXTURE.parent / filename).read_text(encoding="utf-8"))
               for filename in ("thermal_handoff_probes.json", "generation_handoff_probes.json",
                                "chp_handoff_probes.json", "heat_technology_handoff_probes.json",
                                "storage_financial_handoff_probes.json")]
    for filename in ("utility_tariff_handoff_probes.json", "ashp_site_handoff_probes.json", "load_handoff_probes.json",
                     "reference_edges_handoff_probes.json"):
        series_cases = json.loads((FIXTURE.parent / filename).read_text(encoding="utf-8"))
        for case in series_cases:
            case["inputs"] = expand_repeated_values(case["inputs"])
            if "expected" in case:
                case["expected"] = expand_repeated_values(case["expected"])
        batches.append(series_cases)
    for batch in [*batches, chp_fuel_cases()]:
        for case in batch:
            if case["id"] == "storage-fixed-soc-resampled":
                for values, field in ((case["inputs"]["ElectricStorage"], "fixed_soc_series_fraction"),
                                      (case["expected"], "ElectricStorage.fixed_soc_series_fraction")):
                    pattern = values[field]
                    values[field] = pattern["repeat"] * pattern["count"]
            if case["id"] == "heat-tech-explicit":
                cst = case["inputs"]["CST"]
                for field in ("production_factor", "elec_consumption_factor_series"):
                    pattern = cst[field]
                    cst[field] = pattern["repeat"] * pattern["count"]
            if case.pop("expect_worker_echo", False):
                if "expected" in case or "stage" in case:
                    raise ValueError(f"{case['id']}: echo assertions cannot override explicit expectations")
                case["expected"] = {
                    f"{group}.{key}": value for group, fields in case["inputs"].items() for key, value in fields.items()
                }
                if case["expected"].keys() & set(case.get("absent", [])):
                    raise ValueError(f"{case['id']}: a supplied echo field cannot also be asserted absent")
        cases.extend(batch)
    return cases


def worker(out):
    from django.db import connections

    from .api_pilot import configure_api_probe, create_probe_tables, observe_api_case, scenario
    from .export_api_schema import compose_database, lookup

    database, data = compose_database()
    configure_api_probe(database)
    from ghpghx.models import GHPGHXInputs, GHPGHXOutputs
    from reoptjl import models

    mapping = json.loads(MAP.read_text(encoding="utf-8"))
    fixture = load_handoff_cases()
    related = [getattr(models, topic["model"]) for topic in mapping["inputs"].values()]
    try:
        create_probe_tables(data, related_models=[*related, models.Message, GHPGHXInputs, GHPGHXOutputs])
        ghp_uuid = "db31ac59-af42-4fec-b8a0-060a6900c2e0"
        GHPGHXInputs.objects.create(ghp_uuid=ghp_uuid, borehole_depth_ft=315)
        GHPGHXOutputs.objects.create(ghp_uuid=ghp_uuid, number_of_boreholes=12)
        observations = []
        for case in fixture:
            inputs = dict(case["inputs"])
            settings = inputs.pop("Settings", {})
            load = inputs.pop("ElectricLoad", {})
            payload = scenario(off_grid=settings.get("off_grid_flag", False), **inputs)
            payload["Settings"] = settings
            if case.get("replace_electric_load"):
                payload["ElectricLoad"] = load
            else:
                payload["ElectricLoad"].update(load)
            stage, serialized = observe_api_case(payload, persist=True)
            expected_stage = case.get("stage", "accepted")
            if stage != expected_stage:
                raise ValueError(f"{case['id']}: expected {expected_stage}, got {stage}: {serialized if stage != 'accepted' else 'unexpected acceptance'}")
            if stage != "accepted":
                group, field, *expected_message = case["error"]
                errors = serialized.get(group, {})
                if field not in errors or (expected_message and expected_message[0] not in json.dumps(errors[field])):
                    raise ValueError(f"{case['id']}: expected {field} validation error: {serialized}")
                observations.append({"id": case["id"], "stage": stage, "values": {"rejected": field}, "absent": []})
                continue
            present = {field: lookup(serialized, field) for field in case["expected"]}
            absent = []
            for field in case.get("absent", []):
                try:
                    lookup(serialized, field)
                except KeyError:
                    absent.append(field)
            observations.append({"id": case["id"], "stage": stage, "values": present, "absent": absent})
    finally:
        connections.close_all()
    (out / "api_handoff_evidence.json").write_text(json.dumps(observations, sort_keys=True, allow_nan=False),
                                                   encoding="utf-8", newline="\n")


def check():
    from .generate_doc_tables import compare_cases, load_json, write_json

    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="api-handoff-", dir=BUILD) as work:
        root = Path(work)
        api, julia = root / "api", root / "julia"
        api.mkdir()
        julia.mkdir()
        with ComposeRun(root, api, julia) as compose:
            compose.run("up", "-d", "--wait", "--wait-timeout", "60", "database")
            compose.run("run", "--rm", "--no-deps", "--pull", "never", "api",
                        "python", "-m", "docs.tools.check_api_handoff", "--worker-out", "/out")
        observed = load_json(api / "api_handoff_evidence.json")
        compare_cases(load_handoff_cases(), observed)
        report = root / "api-handoff.json"
        write_json(report, {
            "scope": "Inputs saved in PostgreSQL and serialized by get_input_dict_from_run_uuid; no HTTP or optimizer run.",
            "observations": observed,
        })
        report.replace(BUILD / report.name)
    print(f"Verified {len(observed)} serialized handoff cases. Report: docs/build/api-handoff.json")


def main():
    parser = argparse.ArgumentParser(description="Check v3 job-worker input serialization")
    parser.add_argument("--worker-out", type=Path, help=argparse.SUPPRESS)
    args = parser.parse_args()
    if args.worker_out is not None:
        if not args.worker_out.is_dir() or any(args.worker_out.iterdir()):
            parser.error("--worker-out must be an existing empty staging directory")
        worker(args.worker_out)
    else:
        check()


if __name__ == "__main__":
    main()

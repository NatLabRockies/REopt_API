import argparse
import ast
import json
import re
import subprocess
import tempfile
from pathlib import Path

from .bootstrap_export import DOCS, REPO, ComposeRun


DIRECTIONS = ("inputs", "outputs")
DISPOSITIONS = ("unadvertised", "deferred_pending_verification")
MAP = DOCS / "data" / "topics.json"
BUILD = DOCS / "build"


def validate_topics(mapping):
    if set(mapping) != {*DIRECTIONS, *DISPOSITIONS} or any(set(mapping[key]) != set(DIRECTIONS) for key in DISPOSITIONS):
        raise ValueError("Expected separate input/output topic, reconciliation, and deferral mappings")
    anchors = set()
    slugs = {}
    for direction in DIRECTIONS:
        for group, topic in mapping[direction].items():
            slug, anchor, category = (topic[key] for key in ("slug", "anchor", "category"))
            if (category not in ("api-reference", "technologies")
                    or not re.fullmatch(r"[a-z][a-z0-9_]*", slug)
                    or not re.fullmatch(r"[a-z][a-z0-9-]*", anchor)
                    or topic["page"] != f"{category}/{slug}.md"
                    or not topic["model"].isidentifier()):
                raise ValueError(f"{direction}.{group}: invalid topic destination or model")
            if anchor in anchors or slugs.setdefault(slug, (group, category)) != (group, category):
                raise ValueError(f"{direction}.{group}: duplicate topic anchor or conflicting slug")
            anchors.add(anchor)
        seen = set()
        for disposition in DISPOSITIONS:
            for field_id, rationale in mapping[disposition][direction].items():
                group, _, field = field_id.partition(".")
                if group not in mapping[direction] or not field.isidentifier() or not rationale.strip():
                    raise ValueError(f"{direction}.{field_id}: invalid field mapping or missing rationale")
                if field_id in seen:
                    raise ValueError(f"{direction}.{field_id}: conflicting field dispositions")
                seen.add(field_id)


def model_gaps(advertised, modeled):
    return {
        "advertised_without_model": sorted(advertised - modeled),
        "modeled_without_metadata": sorted(modeled - advertised),
    }


def collect_metadata(mapping, *, configure=True):
    from .api_pilot import configure_api_probe, read_metadata

    if configure:
        configure_api_probe({"ENGINE": "django.db.backends.dummy"})
    from reoptjl import models, views

    inputs = read_metadata(views.inputs)
    if inputs != read_metadata(views.help):
        raise ValueError("v3 help and job inputs differ")
    result = {"api_major": 3, "groups": {}, "problems": []}
    for direction, metadata in (("inputs", inputs), ("outputs", read_metadata(views.outputs))):
        mapped = mapping[direction]
        groups = {}
        dispositions = {key: mapping[key][direction] for key in DISPOSITIONS}
        used = {key: set() for key in DISPOSITIONS}
        for group in sorted(metadata.keys() - mapped.keys()):
            result["problems"].append(
                f"{direction}: unmapped group {group}; add a reviewed topic and model mapping to docs/data/topics.json"
            )
        for group in sorted(mapped.keys() - metadata.keys()):
            result["problems"].append(f"{direction}: {group} no longer advertised; review archive or redirect before removing its mapping")
        for group, values in sorted(metadata.items()):
            fields = {key: value for key, value in values.items() if key != "possible_sets"}
            topic = mapped.get(group)
            entry = {"metadata_fields": fields, "possible_sets": values.get("possible_sets", []), "topic": topic}
            groups[group] = entry
            if not fields:
                result["problems"].append(f"{direction}.{group}: empty metadata")
            if topic is None:
                continue
            model = getattr(models, topic["model"], None)
            if not isinstance(model, type) or not issubclass(model, models.BaseModel):
                result["problems"].append(f"{direction}.{group}: invalid mapped model {topic['model']}")
                continue
            modeled = {field.attname: field.get_internal_type() for field in model._meta.fields}
            internal = {field.attname for field in model._meta.fields
                        if field.auto_created or (field.name == "meta" and field.is_relation)}
            gaps = model_gaps(fields.keys(), modeled.keys() - internal)
            reconciled, deferred = {}, {}
            for name in gaps["modeled_without_metadata"]:
                field_id = f"{group}.{name}"
                if field_id in dispositions["unadvertised"]:
                    reconciled[name] = dispositions["unadvertised"][field_id]
                    used["unadvertised"].add(field_id)
                elif field_id in dispositions["deferred_pending_verification"]:
                    deferred[name] = dispositions["deferred_pending_verification"][field_id]
                    used["deferred_pending_verification"].add(field_id)
                else:
                    result["problems"].append(f"{direction}.{field_id}: model field is not advertised and has no reconciliation")
            for name in gaps["advertised_without_model"]:
                result["problems"].append(f"{direction}.{group}.{name}: advertised without a matching public model field")
            if values != json.loads(json.dumps(model.info_dict(model))):
                result["problems"].append(f"{direction}.{group}: mapped model metadata differs from the builder")
            entry.update(gaps, model_fields=modeled, internal_fields=sorted(internal),
                         reconciled_unadvertised=reconciled, deferred_pending_verification=deferred)
        for disposition in DISPOSITIONS:
            for field_id in sorted(dispositions[disposition].keys() - used[disposition]):
                result["problems"].append(f"{direction}.{field_id}: stale {disposition} disposition")
        result["groups"][direction] = groups
    return result


def route_patterns(module):
    path = REPO.joinpath(*module.split(".")).with_suffix(".py")
    tree = ast.parse(path.read_bytes(), filename=path.relative_to(REPO).as_posix())
    patterns = next(
        statement.value for statement in tree.body if isinstance(statement, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "urlpatterns" for target in statement.targets)
    )
    if (isinstance(patterns, ast.BinOp) and isinstance(patterns.op, ast.Add)
            and isinstance(patterns.right, ast.Call) and ast.unparse(patterns.right.func) == "static"):
        patterns = patterns.left
    if not isinstance(patterns, ast.List):
        raise ValueError(f"{module}: expected a literal urlpatterns list for the route inventory")
    return tree, patterns.elts


def inventory_routes():
    root, patterns = route_patterns("reopt_api.urls")
    scope = {
        "views.results", "views.help", "views.inputs", "views.outputs", "views.chp_defaults",
        "views.absorption_chiller_defaults", "views.get_ashp_defaults", "views.get_existing_chiller_default_cop",
        "views.pv_cost_defaults", "views.electric_storage_cost_defaults", "views.sector_defaults",
    }
    mounts = {prefix: [] for prefix in ("v3/", "stable/")}
    for entry in patterns:
        if not isinstance(entry, ast.Call) or len(entry.args) < 2:
            continue
        prefix, include = entry.args[:2]
        if (isinstance(prefix, ast.Constant) and prefix.value in mounts
                and isinstance(include, ast.Call) and isinstance(include.func, ast.Name)
                and include.func.id == "include"):
            mounts[prefix.value].append(ast.literal_eval(include.args[0]))
    if not mounts["v3/"] or mounts["v3/"] != mounts["stable/"]:
        raise ValueError("Reconcile v3 and stable URL includes before documenting them as aliases")
    routes = []
    seen = set()
    for module in mounts["v3/"]:
        _, entries = route_patterns(module)
        for entry in entries:
            pattern, target = entry.args[:2]
            view = ast.unparse(target)
            in_scope = module == "reoptjl.urls" and view in scope
            if in_scope:
                seen.add(view)
            routes.append({"module": module, "pattern": ast.literal_eval(pattern),
                           "target": view, "documentation_scope": "planned" if in_scope else "outside job-reference scope"})
    if seen != scope:
        raise ValueError(f"Planned view routes missing: {sorted(scope - seen)}")
    registrations = {}
    for name in ("v3_api", "stable_api"):
        registrations[name] = [
            ast.unparse(call.args[0].func) for statement in root.body
            if isinstance(statement, ast.Expr) and isinstance(call := statement.value, ast.Call)
            and ast.unparse(call.func) == f"{name}.register"
        ]
    if registrations["v3_api"] != registrations["stable_api"] or "REoptJLJob" not in registrations["v3_api"]:
        raise ValueError("Reconcile the job resource registrations with the documented scope")
    job = ast.parse((REPO / "reoptjl" / "api.py").read_bytes())
    meta = next(item for node in job.body if isinstance(node, ast.ClassDef) and node.name == "Job"
                for item in node.body if isinstance(item, ast.ClassDef) and item.name == "Meta")
    values = {item.targets[0].id: ast.literal_eval(item.value) for item in meta.body
              if isinstance(item, ast.Assign) and isinstance(item.targets[0], ast.Name)
              and item.targets[0].id in ("resource_name", "allowed_methods")}
    if values != {"resource_name": "job", "allowed_methods": ["post"]}:
        raise ValueError(f"Reconcile v3 job submission with the resource metadata: {values}")
    return {"prefixes": list(mounts), "included_apps": mounts["v3/"], "view_routes": routes,
            "tastypie_registrations": registrations, "planned_submission": "POST /v3/job/"}


def reviewed_field_diff(report, baseline):
    changes = {}
    for direction in DIRECTIONS:
        current = report["groups"][direction]
        previous = baseline["groups"][direction]
        for group in sorted(current.keys() | previous.keys()):
            current_fields = current.get(group, {}).get("metadata_fields", {})
            previous_fields = previous.get(group, {}).get("metadata_fields", {})
            added = sorted(current_fields.keys() - previous_fields.keys())
            removed = sorted(previous_fields.keys() - current_fields.keys())
            changed = sorted(name for name in current_fields.keys() & previous_fields.keys()
                             if json.dumps(current_fields[name], sort_keys=True) != json.dumps(previous_fields[name], sort_keys=True))
            if added or removed or changed:
                changes[f"{direction}.{group}"] = {"added": added, "removed": removed, "changed": changed}
    return changes


def inventory(baseline):
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="input-inventory-", dir=BUILD) as work:
        root = Path(work)
        api, julia = root / "api", root / "julia"
        api.mkdir()
        julia.mkdir()
        with ComposeRun(root, api, julia) as compose:
            result = compose.run("run", "-T", "--rm", "--no-deps", "--pull", "never", "api",
                                 "python", "-m", "docs.tools.inventory_inputs", "--worker",
                                 stdout=subprocess.PIPE, encoding="utf-8")
        report = json.loads(result.stdout)
        report["routes"] = inventory_routes()
        report["baseline_status"] = "compared" if baseline else "candidate; no reviewed baseline supplied"
        if baseline:
            report["field_changes"] = reviewed_field_diff(report, json.loads(baseline.read_text(encoding="utf-8")))
        for direction, groups in report["groups"].items():
            print(f"{direction}: {len(groups)} groups, {sum(len(group['metadata_fields']) for group in groups.values())} advertised fields")
        output = BUILD / "v3-metadata-inventory.json"
        staged = root / output.name
        staged.write_text(json.dumps(report, indent=2, sort_keys=True, allow_nan=False) + "\n", encoding="utf-8", newline="\n")
        staged.replace(output)
    print("Inventory: docs/build/v3-metadata-inventory.json")
    if report["problems"] or report.get("field_changes"):
        for problem in report["problems"]:
            print(f"- {problem}")
        raise SystemExit("Inventory requires reconciliation; see the report")


def main():
    parser = argparse.ArgumentParser(description="Inventory live v3 job metadata and check the topic mapping")
    parser.add_argument("--baseline", type=Path, help="Compare against a previously reviewed inventory JSON")
    parser.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    mapping = json.loads(MAP.read_text(encoding="utf-8"))
    validate_topics(mapping)
    if args.worker:
        print(json.dumps(collect_metadata(mapping), allow_nan=False))
    else:
        inventory(args.baseline)


if __name__ == "__main__":
    main()

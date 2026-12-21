import argparse
import hashlib
import shutil
import tempfile
from pathlib import Path

from .bootstrap_export import ComposeRun
from .check_api_handoff import load_handoff_cases
from .check_julia_constructor_export import runtime_review_report, stage_reference_schemas, verify_export, load_fixtures
from .generate_doc_tables import compare_cases, load_json, write_json
from .inventory_inputs import BUILD, DOCS, MAP
from .live_reference_preview import live_evidence
from .preview_api_reference import build_preview, read_evidence, stage_fragments
from .resolve_verified_defaults import assemble
from .run_pilot import publish
from .scaffold_topics import topic_pages


def full_julia_export(root):
    api_dir, julia_dir = root / "api", root / "julia"
    api_dir.mkdir(parents=True)
    julia_dir.mkdir()
    with ComposeRun(root, api_dir, julia_dir) as compose:
        compose.run("run", "-T", "--rm", "--no-deps", "--pull", "never", "julia", "julia", "--startup-file=no",
                    "--project=/opt/julia_src", "/repo/docs/tools/export_reopt_jl_schema.jl",
                    "--scope", "full", "--out", "/out")
    return julia_dir


def stage_candidate(staged, *, api_dir, mapping_dir, handoff_observations, snapshot, observations, evidence_mode):
    mapping = load_json(MAP)
    if load_json(api_dir / "api_full_evidence.json")["deferrals"] != mapping["deferred_pending_verification"]:
        raise ValueError("API export deferrals differ from the approved map")
    api = load_json(api_dir / "reopt_api_inputs.json")
    outputs = load_json(api_dir / "reopt_api_outputs.json")
    api_probes, julia_probes = read_evidence(api_dir, mapping_dir)
    handoff = compare_cases(load_handoff_cases(), handoff_observations)
    resolved, prior = assemble(api, snapshot["reopt_jl"], api_probes, julia_probes, handoff)
    schemas = staged / "schemas"
    staged.mkdir()
    stage_reference_schemas(schemas, api, outputs, resolved, snapshot, observations, handoff, prior)
    integrated = load_json(schemas / "resolved_inputs.json")
    evidence = verify_export(snapshot, observations, load_fixtures(), api, resolved, scope="full")
    reviews = runtime_review_report(integrated, evidence, handoff, prior,
                                    load_json(MAP.with_name("runtime_disagreement_reviews.json")))["disagreements"]
    source = staged / "source"
    shutil.copytree(DOCS / "source", source, ignore=shutil.ignore_patterns("_generated"))
    expected, examples = stage_fragments(
        source, mapping, load_json(BUILD / "v3-metadata-inventory.json"), api_dir, mapping_dir, handoff,
        resolved=integrated, reviews=reviews,
    )
    if expected.keys() != topic_pages(mapping).keys():
        raise ValueError("Full reference fragments do not cover the approved topic pages")
    paths = sorted([*schemas.glob("*.json"), *(source / "_generated").rglob("*.md")])
    write_json(staged / "reference-manifest.json", {
        "scope": "full_reference_candidate", "evidence_mode": evidence_mode,
        "sha256": {path.relative_to(staged).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},
    })
    return expected, examples, reviews


def fresh_candidate(root, staged):
    api_dir, mapping_dir, handoff = live_evidence(root / "live")
    julia_dir = full_julia_export(root / "full-julia")
    return stage_candidate(
        staged, api_dir=api_dir, mapping_dir=mapping_dir, handoff_observations=handoff,
        snapshot=load_json(julia_dir / "reopt_jl_schema.json"),
        observations=load_json(julia_dir / "julia_constructor_evidence.json"), evidence_mode="fresh",
    )


def main():
    parser = argparse.ArgumentParser(description="Stage a full reference candidate without changing release roots")
    parser.add_argument("--reuse-staged-evidence", action="store_true", help="replay verified evidence for a local render check only")
    args = parser.parse_args()
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="full-reference-", dir=BUILD) as work:
        root = Path(work)
        staged = root / "candidate"
        if args.reuse_staged_evidence:
            api_dir = mapping_dir = BUILD / "api-reference-live" / "evidence"
            handoff = load_json(api_dir / "api_handoff_evidence.json")
            snapshot = load_json(BUILD / "reference-schemas" / "reopt_jl_schema.json")
            observations = load_json(BUILD / "julia-constructor-export" / "julia_constructor_evidence.json")
            expected, examples, reviews = stage_candidate(
                staged, api_dir=api_dir, mapping_dir=mapping_dir, handoff_observations=handoff,
                snapshot=snapshot, observations=observations, evidence_mode="replayed",
            )
        else:
            expected, examples, reviews = fresh_candidate(root, staged)
        build_preview(staged, expected, examples, reviews=reviews)
        publish(staged, BUILD / "reference-candidate", root / "previous")
    print(f"Staged {len(expected)} pages and {sum(map(len, expected.values()))} sections "
          f"under docs/build/reference-candidate ({'replayed' if args.reuse_staged_evidence else 'fresh'} evidence).")


if __name__ == "__main__":
    main()

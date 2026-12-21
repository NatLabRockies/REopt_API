import argparse
import hashlib
import tempfile
from pathlib import Path

from .bootstrap_export import ComposeRun
from .check_api_handoff import load_handoff_cases
from .generate_doc_tables import compare_cases, load_json, write_json
from .inventory_inputs import BUILD, MAP
from .preview_api_reference import build_preview, prepare_preview, read_evidence
from .resolve_verified_defaults import assemble, coverage
from .run_pilot import publish


BASELINE = BUILD / "api-reference-live"
MANIFEST = "preview-manifest.json"
API_FILES = ("reopt_api_inputs.json", "reopt_api_outputs.json", "api_full_evidence.json")


def live_evidence(root):
    def compose_run(folder):
        project = root / folder
        api, julia = project / "api", project / "julia"
        api.mkdir(parents=True)
        julia.mkdir()
        return api, julia, ComposeRun(project, api, julia)

    api, julia, compose = compose_run("declarations")
    with compose:
        compose.run("up", "-d", "--wait", "--wait-timeout", "60", "database")
        compose.run("run", "-T", "--rm", "--no-deps", "--pull", "never", "api", "python",
                    "-m", "docs.tools.export_api_schema", "--scope", "full", "--out", "/out", "--database", "compose")
        compose.run("run", "-T", "--rm", "--no-deps", "--pull", "never", "julia", "julia", "--startup-file=no",
                    "--project=/opt/julia_src", "/repo/docs/tools/inventory_julia_inputs.jl", "/out")
    handoff, _, compose = compose_run("handoff")
    with compose:
        compose.run("up", "-d", "--wait", "--wait-timeout", "60", "database")
        compose.run("run", "-T", "--rm", "--no-deps", "--pull", "never", "api", "python",
                    "-m", "docs.tools.check_api_handoff", "--worker-out", "/out")
    return api, julia, load_json(handoff / "api_handoff_evidence.json")


def fingerprint(root):
    files = [root / "effective-default-examples.json"]
    for folder in (root / "evidence", root / "source" / "_generated", root / "resolution"):
        if not folder.is_dir() or folder.is_symlink():
            raise ValueError(f"Missing or invalid draft output directory: {folder.relative_to(root)}")
        for path in folder.rglob("*"):
            if path.is_symlink() or not (path.is_file() or path.is_dir()):
                raise ValueError(f"Unexpected draft output: {path.relative_to(root)}")
            if path.is_file():
                files.append(path)
    return {
        path.relative_to(root).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(files)
    }


def require_same(reference, actual):
    differences = [
        *(f"Added: {name}" for name in sorted(actual.keys() - reference.keys())),
        *(f"Removed: {name}" for name in sorted(reference.keys() - actual.keys())),
        *(f"Changed: {name}" for name in sorted(actual.keys() & reference.keys()) if actual[name] != reference[name]),
    ]
    if differences:
        raise ValueError("Draft generation differs:\n" + "\n".join(differences))


def stage_live(root):
    api, julia, handoff = live_evidence(root)
    staged = root / "site"
    expected, examples = prepare_preview(staged, api_dir=api, julia_dir=julia, handoff_observations=handoff)
    evidence = staged / "evidence"
    evidence.mkdir()
    full_api_evidence = load_json(api / "api_full_evidence.json")
    if full_api_evidence["deferrals"] != load_json(MAP)["deferred_pending_verification"]:
        raise ValueError("Live export deferrals differ from the approved map")
    for name in API_FILES:
        write_json(evidence / name, load_json(api / name))
    write_json(evidence / "julia_input_evidence.json", load_json(julia / "julia_input_evidence.json"))
    write_json(evidence / "api_handoff_evidence.json", handoff)
    api_observed, julia_observed = read_evidence(api, julia)
    handoff_observed = compare_cases(load_handoff_cases(), handoff)
    api_schema = load_json(api / "reopt_api_inputs.json")
    resolved, disagreements = assemble(api_schema, load_json(julia / "julia_input_evidence.json")["reopt_jl"],
                                       api_observed, julia_observed, handoff_observed)
    resolution = staged / "resolution"
    resolution.mkdir()
    write_json(resolution / "resolved_inputs.partial.json", resolved)
    write_json(resolution / "coverage.json", {**coverage(api_schema, resolved), "disagreements": disagreements})
    files = fingerprint(staged)
    write_json(staged / MANIFEST, {"scope": "declarations_and_verified_examples_only", "sha256": files})
    return staged, expected, examples, files


def main():
    parser = argparse.ArgumentParser(description="Live generation and drift checks for the draft reference only")
    parser.add_argument("action", choices=("sync", "determinism", "drift"))
    action = parser.parse_args().action
    BUILD.mkdir(exist_ok=True)
    if action == "drift":
        base = load_json(BASELINE / MANIFEST)
        if base["scope"] != "declarations_and_verified_examples_only":
            raise ValueError("Unexpected draft baseline scope")
        require_same(base["sha256"], fingerprint(BASELINE))
    with tempfile.TemporaryDirectory(prefix="live-reference-preview-", dir=BUILD) as work:
        root = Path(work)
        staged, expected, examples, files = stage_live(root / "first")
        if action == "sync":
            build_preview(staged, expected, examples)
            publish(staged, BASELINE, root / "previous")
            print(f"Live draft staged under docs/build/{BASELINE.name}; {len(files)} hashed content files.")
        elif action == "determinism":
            _, _, _, second = stage_live(root / "second")
            require_same(files, second)
            print(f"Two independent live draft runs matched across {len(files)} content files.")
        else:
            require_same(base["sha256"], files)
            print(f"No drift across {len(files)} draft content files.")


if __name__ == "__main__":
    main()

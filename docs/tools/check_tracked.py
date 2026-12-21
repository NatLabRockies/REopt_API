import argparse
import json
import subprocess

from .inventory_inputs import DIRECTIONS, MAP, REPO, validate_topics
from .validate_contracts import SNAPSHOTS


ROOTS = ("docs/schemas", "docs/source/_generated")
REFERENCE_MANIFEST = "schemas/reference-manifest.json"
EXPORT_TOOLS = (
    "docs/tools/export_api_schema.py",
    "docs/tools/export_reopt_jl_schema.jl",
    "docs/tools/generate_doc_tables.py",
)


def expected_paths(mapping):
    validate_topics(mapping)
    paths = {f"{ROOTS[0]}/{name}.json" for name in SNAPSHOTS}
    paths.add(f"docs/{REFERENCE_MANIFEST}")
    for direction, folder in zip(DIRECTIONS, ("defaults", "outputs"), strict=True):
        paths.update(f"{ROOTS[1]}/{folder}/{topic['slug']}.md" for topic in mapping[direction].values())
    return paths


def git(repo, *args, check=True):
    return subprocess.run(
        ["git", "--no-pager", "--literal-pathspecs", *args], cwd=repo, check=check, stdout=subprocess.PIPE,
    )


def verify_tracked(repo, required, *, clean=False):
    required = set(required) | set(EXPORT_TOOLS)
    match = git(repo, "ls-files", "-z", "--error-unmatch", "--", *sorted(required), check=False)
    if match.returncode not in (0, 1):
        match.check_returncode()
    matched = set(match.stdout.decode("utf-8").split("\0")) - {""}
    index = git(repo, "ls-files", "-z", "--", *ROOTS)
    tracked = set(index.stdout.decode("utf-8").split("\0")) - {""}
    present = set()
    invalid = set()
    for base in ROOTS:
        root = repo / base
        if root.is_symlink() or not root.resolve().is_relative_to(repo.resolve()):
            invalid.add(base)
            continue
        for path in root.rglob("*"):
            relative = path.relative_to(repo).as_posix()
            if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
                invalid.add(relative)
            elif path.is_file():
                present.add(relative)

    missing = {name for name in required | tracked if not (repo / name).is_file() or (repo / name).is_symlink()}
    problems = [
        *(f"Not in the Git index: {name}" for name in sorted(required - matched)),
        *(f"Missing or not a regular file: {name}" for name in sorted(missing)),
        *(f"Unexpected linked output path: {name}" for name in sorted(invalid)),
        *(f"Untracked or ignored generated file: {name}" for name in sorted(present - tracked)),
    ]
    if clean:
        status = git(repo, "status", "--porcelain=v1", "--untracked-files=all", "--", *ROOTS)
        if status.stdout:
            problems.append(f"Generated roots are not clean:\n{status.stdout.decode('utf-8').rstrip()}")
    if problems:
        raise ValueError("\n".join(problems))


def main():
    parser = argparse.ArgumentParser(description="Check that the complete generated reference is tracked")
    parser.add_argument("--clean", action="store_true", help="also reject staged or unstaged changes to generated outputs")
    args = parser.parse_args()
    required = expected_paths(json.loads(MAP.read_text(encoding="utf-8")))
    try:
        verify_tracked(REPO, required, clean=args.clean)
    except ValueError as error:
        raise SystemExit(f"Reference tracking check failed:\n{error}") from error
    print(f"Verified {len(required)} generated reference files and {len(EXPORT_TOOLS)} exporter/renderer tools.")


if __name__ == "__main__":
    main()

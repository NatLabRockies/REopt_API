import argparse
import hashlib
import re
import stat
import tempfile
from pathlib import Path

from .check_tracked import REFERENCE_MANIFEST, ROOTS, expected_paths
from .generate_doc_tables import load_json
from .inventory_inputs import BUILD, DOCS, MAP
from .live_reference_preview import require_same
from .preview_api_reference import build_preview
from .stage_full_reference import fresh_candidate


CANDIDATE_MANIFEST = "reference-manifest.json"
MANAGED_PATH = re.compile(r"(?:schemas/[a-z][a-z0-9_]*\.json|source/_generated/(?:defaults|outputs)/[a-z][a-z0-9_-]*\.md)")


def digest(content):
    return hashlib.sha256(content).hexdigest()


def checked_path(root, name, *, directory=False):
    path = root
    for part in name.split("/"):
        path /= part
        try:
            attributes = getattr(path.lstat(), "st_file_attributes", 0)
        except FileNotFoundError:
            continue
        if path.is_symlink() or attributes & stat.FILE_ATTRIBUTE_REPARSE_POINT:
            raise ValueError(f"Linked reference path: {name}")
    valid_type = path.is_dir() if directory else path.is_file()
    if not path.resolve().is_relative_to(root.resolve()) or (path.exists() and not valid_type):
        raise ValueError(f"Invalid reference file: {name}")
    return path


def read_manifest(path):
    manifest = load_json(path)
    if (manifest.get("scope") != "full_reference_candidate" or manifest.get("evidence_mode") != "fresh"
            or not isinstance(manifest.get("sha256"), dict) or not manifest["sha256"]):
        raise ValueError("Reference publication requires a nonempty manifest from fresh full exporters")
    files = manifest["sha256"]
    if any(not MANAGED_PATH.fullmatch(name) or name == REFERENCE_MANIFEST
           or not isinstance(value, str) or not re.fullmatch(r"[a-f0-9]{64}", value)
           for name, value in files.items()):
        raise ValueError("Invalid generated ownership path or digest")
    return files


def candidate_files(candidate, expected):
    manifest = checked_path(candidate, CANDIDATE_MANIFEST)
    hashes = read_manifest(manifest)
    if hashes.keys() != expected:
        raise ValueError("Candidate manifest differs from the canonical reference path set")
    require_same(hashes, installed_hashes(candidate))
    content = {name: checked_path(candidate, name).read_bytes() for name in hashes}
    require_same(hashes, {name: digest(payload) for name, payload in content.items()})
    return {**content, REFERENCE_MANIFEST: manifest.read_bytes()}


def replace_file(path, content):
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
    try:
        temporary.write_bytes(content)
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def install_reference(docs, candidate):
    old_manifest = checked_path(docs, REFERENCE_MANIFEST)
    old_hashes = read_manifest(old_manifest) if old_manifest.exists() else {}
    if any(not name.startswith("source/_generated/") for name in old_hashes.keys() - candidate.keys()):
        raise ValueError("Only stale generated fragments may be retired")
    originals = {}
    for name in sorted(candidate.keys() | old_hashes.keys()):
        path = checked_path(docs, name)
        existing = path.read_bytes() if path.exists() else None
        if name in old_hashes and (existing is None or digest(existing) != old_hashes[name]):
            raise ValueError(f"Previously generated file is missing or locally modified: {name}")
        if name not in old_hashes and name != REFERENCE_MANIFEST and existing is not None:
            raise ValueError(f"Refusing to overwrite an unmanaged file: {name}")
        originals[name] = existing

    changes = sorted(name for name, original in originals.items()
                     if name != REFERENCE_MANIFEST and candidate.get(name) != original)
    if originals[REFERENCE_MANIFEST] != candidate[REFERENCE_MANIFEST]:
        changes.append(REFERENCE_MANIFEST)
    applied, created_dirs = [], []
    try:
        for name in changes:
            path = checked_path(docs, name)
            if name in candidate:
                missing = []
                parent = path.parent
                while not parent.exists():
                    missing.append(parent)
                    parent = parent.parent
                for directory in reversed(missing):
                    directory.mkdir()
                    created_dirs.append(directory)
                replace_file(path, candidate[name])
            else:
                path.unlink()
            applied.append(name)
    except (OSError, ValueError):
        for name in reversed(applied):
            path = checked_path(docs, name)
            if originals[name] is None:
                path.unlink()
            else:
                replace_file(path, originals[name])
        for directory in reversed(created_dirs):
            directory.rmdir()
        raise
    return len(changes)


def installed_hashes(docs):
    hashes = {}
    for folder in ROOTS:
        base = checked_path(docs, folder.removeprefix("docs/"), directory=True)
        for path in base.rglob("*"):
            name = path.relative_to(docs).as_posix()
            target = checked_path(docs, name, directory=path.is_dir())
            if target.is_file():
                hashes[name] = digest(target.read_bytes())
    return hashes


def main():
    parser = argparse.ArgumentParser(description="Generate and check the full reference from fresh live exporters")
    parser.add_argument("action", choices=("sync", "determinism", "drift"))
    args = parser.parse_args()
    expected = {name.removeprefix("docs/") for name in expected_paths(load_json(MAP))} - {REFERENCE_MANIFEST}
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="sync-reference-", dir=BUILD) as work:
        root = Path(work)
        staged = root / "first" / "candidate"
        result = fresh_candidate(staged.parent, staged)
        candidate = candidate_files(staged, expected)
        fingerprints = {name: digest(payload) for name, payload in candidate.items()}
        if args.action == "sync":
            build_preview(staged, result[0], result[1], reviews=result[2])
            count = install_reference(DOCS, candidate)
            print(f"Installed the verified full reference ({count} file changes).")
        elif args.action == "determinism":
            other = root / "second" / "candidate"
            fresh_candidate(other.parent, other)
            require_same(fingerprints, {name: digest(payload) for name, payload in candidate_files(other, expected).items()})
            print(f"Two fresh runs matched across {len(candidate)} generated files.")
        else:
            require_same(fingerprints, installed_hashes(DOCS))
            print(f"No working-tree drift across {len(candidate)} generated files.")


if __name__ == "__main__":
    main()

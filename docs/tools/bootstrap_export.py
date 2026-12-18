import argparse
import hashlib
import json
import os
import re
import secrets
import subprocess
import tempfile
import tomllib
from pathlib import Path
from uuid import UUID


DOCS = Path(__file__).resolve().parents[1]
REPO = DOCS.parent


def image_tags(julia_dir: Path, requirements: Path) -> dict[str, str]:
    project = (julia_dir / "Project.toml").read_bytes()
    manifest = (julia_dir / "Manifest.toml").read_bytes()
    pin = tomllib.loads(manifest.decode("utf-8"))
    runtime = pin["julia_version"]
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", runtime):
        raise ValueError(f"Expected an exact Julia release, got {runtime!r}")
    expected_uuid = UUID(tomllib.loads(project.decode("utf-8"))["deps"]["REopt"])
    entries = pin["deps"]["REopt"]
    if len(entries) != 1 or UUID(entries[0]["uuid"]) != expected_uuid:
        raise ValueError("The manifest must have exactly one REopt entry matching the project UUID")
    if not re.fullmatch("[0-9a-f]{40}", entries[0].get("git-tree-sha1", "")):
        raise ValueError("The manifest must pin the REopt source tree")
    if any(key in entries[0] for key in ("path", "repo-url", "repo-rev")):
        raise ValueError("The manifest must use the registered REopt package")
    julia_context = project + b"\0" + manifest + b"\0" + (DOCS / "containers" / "julia.Dockerfile").read_bytes()
    api_context = requirements.read_bytes() + b"\0" + (DOCS / "containers" / "api.Dockerfile").read_bytes()
    return {
        "DOCS_JULIA_VERSION": runtime,
        "DOCS_JULIA_IMAGE_TAG": f"{runtime}-{hashlib.sha256(julia_context).hexdigest()[:16]}",
        "DOCS_API_IMAGE_TAG": f"py312-{hashlib.sha256(api_context).hexdigest()[:16]}",
    }


def validate_config(config: dict, outputs: dict[str, Path]) -> None:
    if set(config["services"]) != {"api", "julia", "database"} or not config["networks"]["pilot"]["internal"]:
        raise ValueError("The docs export stack must use the isolated pilot network")
    for name, service in config["services"].items():
        if (service.get("ports") or service.get("network_mode") or service.get("env_file")
                or set(service["networks"]) != {"pilot"}):
            raise ValueError(f"{name}: published ports, external networks, and env files are not allowed")
        output_mounts = 0
        for mount in service.get("volumes", []):
            if mount["type"] != "bind":
                continue
            if name == "database":
                raise ValueError("The pilot database must not bind-mount host data")
            if mount["target"] == "/out":
                output_mounts += 1
                if (Path(mount["source"]).resolve() != outputs[name] or mount.get("read_only")
                        or mount.get("bind", {}).get("create_host_path") is not False):
                    raise ValueError(f"{name}: expected this run's writable output directory")
            elif not mount.get("read_only"):
                raise ValueError(f"{name}: repository bind mounts must be read-only")
        if name != "database" and output_mounts != 1:
            raise ValueError(f"{name}: expected exactly one output mount")


class ComposeRun:
    def __init__(self, root: Path, api: Path, julia: Path) -> None:
        if api.resolve() == julia.resolve() or any(not path.is_dir() or any(path.iterdir()) for path in (api, julia)):
            raise ValueError("Compose exporters require separate empty staging directories")
        self.outputs = {"api": api.resolve(), "julia": julia.resolve()}
        self.tags = image_tags(REPO / "julia_src", DOCS / "requirements-export.txt")
        envfile = root / "empty.env"
        envfile.touch(exist_ok=False)
        password = root / "db-password"
        with os.fdopen(os.open(password, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600), "w") as stream:
            stream.write(secrets.token_hex(24))
        self.env = {
            **os.environ,
            **self.tags,
            "DOCS_API_OUT": str(self.outputs["api"]),
            "DOCS_JULIA_OUT": str(self.outputs["julia"]),
            "DOCS_DB_PASSWORD_FILE": str(password),
        }
        project = f"reopt-docs-{secrets.token_hex(8)}"
        self.command = ["docker", "compose", "--env-file", str(envfile), "-p", project, "-f", str(DOCS / "compose.yaml")]

    def run(self, *args: str, **kwargs):
        return subprocess.run([*self.command, *args], cwd=REPO, env=self.env, check=True, **kwargs)

    def check_config(self) -> None:
        subprocess.run(["docker", "compose", "version"], cwd=REPO, check=True)
        result = self.run("config", "--format", "json", stdout=subprocess.PIPE, text=True)
        validate_config(json.loads(result.stdout), self.outputs)
        print(f"Compose config validated for pinned Julia {self.tags['DOCS_JULIA_VERSION']}.", flush=True)

    def __enter__(self):
        self.check_config()
        engine = subprocess.run(
            ["docker", "info", "--format", "{{.OSType}}"], cwd=REPO, check=True, stdout=subprocess.PIPE, text=True,
        )
        if engine.stdout.strip() != "linux":
            raise RuntimeError("The docs exporter images require a Linux Docker engine")
        return self

    def __exit__(self, *_exception):
        self.run("down", "--volumes")


def bootstrap(*, check_config: bool) -> None:
    build = DOCS / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="export-bootstrap-", dir=build) as temp:
        root = Path(temp)
        api, julia = root / "api", root / "julia"
        api.mkdir()
        julia.mkdir()
        compose = ComposeRun(root, api, julia)
        if check_config:
            compose.check_config()
            return
        with compose:
            compose.run("build", "api", "julia")
            for service in ("api", "julia"):
                compose.run("run", "--rm", "--no-deps", service)


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare and smoke-test the isolated documentation export images")
    parser.add_argument("--check-config", action="store_true", help="validate Compose without contacting the Docker engine")
    bootstrap(check_config=parser.parse_args().check_config)


if __name__ == "__main__":
    main()

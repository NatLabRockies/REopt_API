import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .generate_doc_tables import DOCS, TOPICS, generate, verify_rendered


REPO = DOCS.parent
BUILD = DOCS / "build"


def build_html(staged):
    source = staged / "source"
    shutil.copytree(DOCS / "source", source)
    fragments = source / "_generated" / "pilot"
    shutil.copytree(staged / "fragments", fragments)
    chapter = source / "technologies"
    for topic, slug in TOPICS.items():
        page = chapter / f"{slug}.md"
        with page.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(
                f"# {topic}\n\nDraft pilot reference for technical review. "
                "Only selected fields and tested scenarios are documented here.\n\n"
                f"```{{include}} ../_generated/pilot/{slug}.md\n```\n"
            )
    with (chapter / "index.md").open("a", encoding="utf-8", newline="\n") as stream:
        stream.write("\n\n```{toctree}\n:maxdepth: 1\n\n" + "\n".join(TOPICS.values()) + "\n```\n")
    subprocess.run(
        [sys.executable, "-m", "sphinx", "-W", "--keep-going", "-b", "html", "-D",
         "html_theme_options.use_edit_page_button=0", "-D", "smartquotes=0",
         "-d", str(staged / "doctrees"), str(source), str(staged / "html")],
        cwd=REPO, check=True,
    )
    for page in [staged / "html" / "index.html", *(staged / "html" / "technologies" / f"{slug}.html" for slug in TOPICS.values())]:
        if not page.is_file() or not page.stat().st_size:
            raise RuntimeError(f"Sphinx did not produce {page.name}")


def publish(staged, previous):
    destination = BUILD / "pilot"
    if destination.exists():
        destination.rename(previous)
    try:
        staged.rename(destination)
    except OSError:
        if previous.exists():
            previous.rename(destination)
        raise


def main():
    parser = argparse.ArgumentParser(description="Run the native Phase 2B exports and stage a strict HTML preview")
    parser.add_argument("--api-python", default=sys.executable)
    parser.add_argument("--julia", default="julia")
    parser.add_argument("--julia-project", type=Path, default=REPO / "julia_src")
    parser.add_argument("--julia-arg", action="append", default=[])
    args = parser.parse_args()
    BUILD.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="pilot-run-", dir=BUILD) as run:
        api, julia, staged = (Path(run) / name for name in ("api", "julia", "site"))
        for directory in (api, julia, staged):
            directory.mkdir()
        subprocess.run(
            [args.api_python, "-m", "docs.tools.export_api_schema", "--scope", "pilot", "--out", str(api)],
            cwd=REPO, check=True,
        )
        subprocess.run(
            [args.julia, *args.julia_arg, "--startup-file=no", f"--project={(DOCS / args.julia_project).resolve()}",
             str(DOCS / "tools" / "export_reopt_jl_schema.jl"), "--scope", "pilot", "--out", str(julia)],
            cwd=REPO, check=True,
        )
        generate(api, julia, staged)
        build_html(staged)
        verify_rendered(staged)
        publish(staged, Path(run) / "previous")
    print("Pilot staged in docs/build/pilot. Review docs/build/pilot/report.md.")


if __name__ == "__main__":
    main()

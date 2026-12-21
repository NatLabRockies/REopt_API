import argparse
import json
import posixpath
import re
from fnmatch import fnmatchcase
from pathlib import Path

from markdown_it.renderer import RendererHTML
from myst_parser.config.main import MdParserConfig
from myst_parser.parsers.mdit import create_md_parser

from .inventory_inputs import BUILD, DIRECTIONS, DOCS, MAP, validate_topics


MARKER = "<!-- TODO: HUMAN_PROSE_REQUIRED -->"
NAV_START = "<!-- BEGIN REOPT TOPIC SCAFFOLD NAVIGATION -->"
NAV_END = "<!-- END REOPT TOPIC SCAFFOLD NAVIGATION -->"
SECTIONS = {
    "inputs": ("Inputs and default values", "defaults"),
    "outputs": ("Job results", "outputs"),
}
PARSER = create_md_parser(MdParserConfig(enable_extensions={"colon_fence"}), RendererHTML)


def verify_inventory(mapping, inventory):
    if inventory["api_major"] != 3 or inventory["problems"] or inventory.get("field_changes"):
        raise ValueError("Refresh and reconcile the live v3 inventory before scaffolding")
    for direction in DIRECTIONS:
        groups = inventory["groups"][direction]
        if groups.keys() != mapping[direction].keys():
            raise ValueError(f"{direction}: inventory and topic map groups differ; rerun inventory-inputs")
        for group, entry in groups.items():
            if entry["topic"] != mapping[direction][group]:
                raise ValueError(f"{direction}.{group}: mapping changed; regenerate and review the inventory")
        for key, evidence_key in (
            ("unadvertised", "reconciled_unadvertised"),
            ("deferred_pending_verification", "deferred_pending_verification"),
        ):
            recorded = {f"{group}.{name}": rationale for group, entry in groups.items()
                        for name, rationale in entry[evidence_key].items()}
            if recorded != mapping[key][direction]:
                raise ValueError(f"{direction}: {key} has changed; rerun inventory-inputs")


def toctree_entries(contents, chapter):
    entries = []
    for token in PARSER.parse(contents):
        if token.type not in ("fence", "colon_fence") or token.info.strip() != "{toctree}":
            continue
        lines = token.content.splitlines()
        glob = any(line.strip() == ":glob:" for line in lines)
        for line in lines:
            target = line.strip()
            if not target or target.startswith(":"):
                continue
            alias = re.fullmatch(r".+ <([^<>]+)>", target)
            if alias:
                target = alias[1]
            if target == "self" or "://" in target:
                continue
            path = target[1:] if target.startswith("/") else f"{chapter}/{target}"
            entries.append((posixpath.normpath(path).removesuffix(".md"), glob))
    return entries


def page_content(group, topics):
    lines = [f"# {group}", "", MARKER, "", "Draft topic. Narrative documentation is not yet available.", ""]
    for direction, topic in topics:
        title, directory = SECTIONS[direction]
        lines.extend([f"({topic['anchor']})=", f"## {title}", "",
                      f"```{{include}} ../_generated/{directory}/{topic['slug']}.md", "```", ""])
    return "\n".join(lines)


def topic_pages(mapping):
    pages = {}
    for direction in DIRECTIONS:
        for group, topic in mapping[direction].items():
            pages.setdefault(topic["page"], (group, []))[1].append((direction, topic))
    return pages


def scaffold(source, mapping, inventory):
    validate_topics(mapping)
    verify_inventory(mapping, inventory)
    pages = topic_pages(mapping)
    missing = {}
    navigation = {}
    for relative, (group, topics) in pages.items():
        page = source / relative
        if page.is_symlink() or not page.resolve().is_relative_to(source.resolve()):
            raise ValueError(f"Refusing to scaffold outside the source tree: {relative}")
        if not page.exists():
            missing[page] = page_content(group, topics)
        elif not page.is_file():
            raise ValueError(f"Expected a topic file: {relative}")
        chapter = topics[0][1]["category"]
        navigation.setdefault(chapter, []).append(page.stem)

    updates = {}
    for chapter, slugs in navigation.items():
        index = source / chapter / "index.md"
        if index.is_symlink() or not index.resolve().is_relative_to(source.resolve()):
            raise ValueError(f"Refusing to change an index outside the source tree: {chapter}")
        original = index.read_bytes()
        entries = toctree_entries(original.decode("utf-8"), chapter)
        unlisted = sorted(slug for slug in slugs if not any(
            fnmatchcase(f"{chapter}/{slug}", target) if glob else f"{chapter}/{slug}" == target
            for target, glob in entries
        ))
        if unlisted:
            block = ["", "", NAV_START, "", "```{toctree}", ":maxdepth: 1", "", *unlisted, "```", "", NAV_END, ""]
            updates[index] = "\n".join(block).encode("utf-8")

    for page, contents in missing.items():
        with page.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(contents)
    for index, suffix in updates.items():
        with index.open("ab") as stream:
            stream.write(suffix)
    return len(missing), len(updates)


def main():
    parser = argparse.ArgumentParser(description="Scaffold approved v3 documentation topics without replacing prose")
    parser.parse_args()
    with MAP.open(encoding="utf-8") as stream:
        mapping = json.load(stream)
    with (BUILD / "v3-metadata-inventory.json").open(encoding="utf-8") as stream:
        inventory = json.load(stream)
    pages, indexes = scaffold(DOCS / "source", mapping, inventory)
    print(f"Created {pages} topic pages; updated {indexes} chapter indexes.")


if __name__ == "__main__":
    main()

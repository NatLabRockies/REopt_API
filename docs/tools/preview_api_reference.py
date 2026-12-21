import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

from bs4 import BeautifulSoup

from .check_api_handoff import load_handoff_cases
from .effective_default_examples import STAGES, outcome_text, render_examples, resolve_examples
from .generate_doc_tables import as_json, cell, compare_cases, load_json, summary, table, units, write_json
from .inventory_inputs import BUILD, DIRECTIONS, DOCS, MAP, REPO, validate_topics
from .run_pilot import publish
from .scaffold_topics import SECTIONS, topic_pages, verify_inventory
from .validate_contracts import validate_snapshot


def declaration_text(declaration):
    kind = declaration["kind"]
    if kind == "static":
        return as_json(declaration["value"])
    if kind == "none":
        return "Not declared"
    if kind == "required":
        return "Required in field metadata"
    raise ValueError(f"Unsupported Django declaration kind {kind!r}")


def verified_notes(group, api, handoff):
    if group == "GHP":
        return [
            "The stored-response probe used a synthetic exchanger record in a disposable database. It verified the "
            "handoff, not exchanger sizing or simulation results.", "",
        ]
    if group == "ElectricTariff":
        return [
            "The URDB probes verify API validation and serialization using local fixtures. They do not verify "
            "whether a label or name pair exists in the external utility rate database.", "",
        ]
    if group == "Site":
        return [
            "For a federal site, the API requires both `federal_sector_state` and `federal_procurement_type`. "
            "The handoff probes verified a rejection when either was missing and accepted the fixture with both supplied.", "",
        ]
    if group == "Wind":
        api_cost = api["wind-class-lookup"]["values"]["Wind.installed_cost_per_kw"]
        serialized = handoff["wind-commercial-handoff"]["values"]["Wind.installed_cost_per_kw"]
        if serialized != api_cost:
            raise ValueError("Wind cost differs between the validated and serialized cases")
        return [
            "The commercial cost differs between the v3 worker payload and the standalone Julia constructor. "
            "The API supplies its own value before Julia runs; standalone Julia uses its lookup when no cost is passed. "
            "These are separate probes, not a full optimization run.", "",
        ]
    if group == "Financial":
        field = "Financial.offtaker_discount_rate_fraction"
        if field not in api["financial-discount-omitted"]["absent"]:
            raise ValueError("The Financial API omission probe no longer matches the draft note")
        explicit = api["financial-discount-explicit"]["values"][field]
        if (field not in handoff["financial-omitted-handoff"]["absent"]
                or explicit != handoff["financial-explicit-handoff"]["values"][field]):
            raise ValueError("Financial discount rate differs between the validated and serialized cases")
        return [
            "The Julia sector helper examples are not universal defaults for all sectors or procurement types.", "",
        ]
    if group == "CHP":
        scalar = handoff["chp-scalar-handoff"]["values"]
        monthly = handoff["chp-monthly-handoff"]["values"]["CHP.fuel_cost_per_mmbtu"]
        return [
            "### Fuel-price input shape", "",
            f"The worker serializer sent the primary price as a number ({scalar['CHP.fuel_cost_per_mmbtu']:g} USD/MMBtu) "
            f"for the single-price fixture. It kept the {len(monthly)} monthly prices as an array in the monthly fixture.", "",
            "The API rejects a submitted CHP group without a primary price, dual-fuel inputs without a secondary price, "
            "and a long-term fuel switch combined with a fuel limit.", "",
        ]
    return []


def resolved_default_text(default):
    kind = default["kind"]
    if kind == "lookup":
        return f"Lookup: {default['reference']['symbol']} ({', '.join(default['keys'])})"
    if kind == "calculated":
        return f"Calculated by {default['implementation']['symbol']}"
    if kind == "required":
        return "Required in the applicable context."
    if kind == "conditional":
        return summary(default) + (f"; otherwise: {as_json(default['fallback']['value'])}" if "fallback" in default else "")
    return summary(default)


def standalone_text(field):
    evidence = field["standalone_evidence"]
    if evidence["kind"] == "default_rule":
        return resolved_default_text(field["standalone_julia"])
    if evidence["kind"] == "api_only":
        return "API only: " + evidence["reason"]
    probes = ", ".join(row["probe_id"] for row in evidence["probes"])
    return f"Transformed input; no standalone default asserted. Evidence: {probes}."


def render_fragment(direction, group, declaration, inventory, api, handoff, examples, *, resolved=None, reviews=None):
    rows = []
    is_input = direction == "inputs"
    for field in declaration["fields"]:
        origin = field["source"]
        description = field["description"]
        if field["id"].partition(".")[2] in inventory["reconciled_unadvertised"]:
            description += " Accepted in the pilot but not advertised by v3 help."
        row = [field["id"], field["native_type"], units(field), description]
        if is_input:
            row.extend([declaration_text(field["declaration"]),
                        ", ".join(f"{key}: {value}" for key, value in field["bounds"].items()) or "Not declared"])
            if resolved is not None:
                rule = resolved[field["id"]]
                row.extend([resolved_default_text(rule["effective_api"]["default"]), standalone_text(rule)])
        row.append(f"{origin['file']}:{origin['symbol']}")
        rows.append(row)
    headers = ["Field", "Django type", "Units", "Description"]
    if is_input:
        headers.extend(["Declared default", "Declared bounds"])
        if resolved is not None:
            headers.extend(["Effective API default", "Standalone Julia"])
    headers.append("Source")
    notice = (
        "**API declarations.** A model declaration can differ from API validation or standalone Julia. "
        "Where units are marked unknown, they have not been verified."
        if is_input else
        "**v3 output metadata.** A listed field is not a guarantee that every job returns it."
    )
    marker = "<!-- GENERATED REFERENCE: DO NOT EDIT -->" if resolved is not None or reviews is not None else "<!-- GENERATED FOR THE LOCAL API REFERENCE PREVIEW -->"
    if is_input and resolved is not None:
        notice += " Effective API and standalone Julia are shown separately."
    lines = [marker, "", notice, "", table(headers, rows)]
    if is_input and declaration["constraints"]["possible_sets"]:
        lines.extend(["### Alternative input sets declared by the model", "",
                      "These are declarations, not a complete account of validation behavior.", ""])
        for alternative in declaration["constraints"]["possible_sets"]:
            lines.append("- " + cell(", ".join(alternative) if alternative else "Empty alternative (as declared)"))
        lines.append("")
    for name, why in inventory["deferred_pending_verification"].items():
        lines.extend([f"- **Deferred pending verification:** {cell(name)}. {cell(why)}", ""])
    if is_input:
        differences = [item for item in (reviews or ()) if item["field"].partition(".")[0] == group]
        if differences:
            lines.extend(["### Reviewed API and standalone Julia differences", "", table(
                ["Field", "Effective API", "Standalone Julia", "Context", "Evidence"],
                [[item["field"], as_json(item["api"]), as_json(item["standalone_julia"]),
                  item.get("size_class", "Omitted input"),
                  f"{', '.join(item.get('api_probe_ids') or [item['api_probe']])}; {item['julia_probe']}"]
                 for item in differences],
            )])
        lines.extend(render_examples(declaration["fields"], examples))
        lines.extend(verified_notes(group, api, handoff))
    return "\n".join(lines)


def read_evidence(api_dir, julia_dir):
    api_fixture = load_json(MAP.parent / "pilot" / "api.json")["cases"] + load_json(MAP.parent / "full_api_probes.json")
    api = compare_cases(api_fixture, load_json(api_dir / "api_full_evidence.json")["observations"])
    evidence = load_json(julia_dir / "julia_input_evidence.json")
    manifest = tomllib.loads((REPO / "julia_src" / "Manifest.toml").read_text(encoding="utf-8"))
    pin, = manifest["deps"]["REopt"]
    if (evidence["julia_version"] != manifest["julia_version"]
            or evidence["reopt_jl"] != {"version": pin["version"], "tree_hash": pin["git-tree-sha1"]}):
        raise ValueError("The staged Julia evidence is from a different pin")
    julia = compare_cases(load_json(MAP.parent / "julia_mapping_probes.json"), evidence["observations"])
    return api, julia


def stage_fragments(source, mapping, inventory, api_dir, julia_dir, handoff, *, resolved=None, reviews=None):
    validate_topics(mapping)
    verify_inventory(mapping, inventory)
    api, julia = read_evidence(api_dir, julia_dir)
    documents = {}
    for direction in DIRECTIONS:
        filename = f"reopt_api_{direction}.json"
        document = load_json(api_dir / filename)
        validate_snapshot(filename, document)
        groups = document["groups"]
        if document["scope"] != "full" or groups.keys() != mapping[direction].keys():
            raise ValueError(f"{filename} does not cover the approved groups")
        documents[direction] = groups
    examples = resolve_examples(
        load_json(MAP.parent / "effective_default_examples.json"), {"api": api, "julia": julia, "handoff": handoff},
        {field["id"] for group in documents["inputs"].values() for field in group["fields"]},
    )
    expected_pages = {}
    resolved_fields = None
    if resolved is not None:
        validate_snapshot("resolved_inputs.json", resolved)
        if resolved["scope"] != "full" or reviews is None or any(
                row["status"] != "reviewed_document_both" for row in reviews):
            raise ValueError("Full fragments require a full resolved schema and reviewed discrepancies")
        resolved_fields = {field["id"]: field for group in resolved["groups"].values() for field in group["fields"]}
        if resolved_fields.keys() != {field["id"] for group in documents["inputs"].values() for field in group["fields"]}:
            raise ValueError("Full reference fields differ from the live API declaration export")
    for direction, groups in documents.items():
        for group, declaration in groups.items():
            entry = inventory["groups"][direction][group]
            expected = {f"{group}.{key}" for key in entry["metadata_fields"] | entry["reconciled_unadvertised"]}
            if expected != {row["id"] for row in declaration["fields"]}:
                raise ValueError(f"{direction}: staged field coverage differs for {group}")
            topic = mapping[direction][group]
            fragment = source / "_generated" / SECTIONS[direction][1] / f"{topic['slug']}.md"
            fragment.parent.mkdir(parents=True, exist_ok=True)
            with fragment.open("x", encoding="utf-8", newline="\n") as stream:
                rendered = render_fragment(direction, group, declaration, entry, api, handoff, examples,
                                           resolved=resolved_fields, reviews=reviews)
                stream.write((rendered.rstrip("\n") if resolved is not None else rendered) + "\n")
            expected_pages.setdefault(topic["page"], {})[topic["anchor"]] = expected
    return expected_pages, examples


def verify_preview(html, expected_pages):
    for relative, sections in expected_pages.items():
        path = (html / relative).with_suffix(".html")
        page = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
        for anchor, fields in sections.items():
            section = page.find("section", id=anchor)
            if section is None:
                marker = page.find(id=anchor)
                section = marker.find_parent("section") if marker else None
            first_table = section.find("table") if section else None
            actual = {row.find("td").get_text(" ", strip=True)
                      for row in first_table.select("tbody tr") if row.find("td")} if first_table else set()
            if actual != fields:
                raise ValueError(f"{relative}#{anchor}: rendered fields differ from the staged declaration")


def verify_example_tables(html, mapping, examples):
    for field_id, rows in examples.items():
        group = field_id.partition(".")[0]
        relative = mapping["inputs"][group]["page"]
        page = BeautifulSoup((html / relative).with_suffix(".html").read_text(encoding="utf-8"), "html.parser")
        actual = [
            [cell.get_text(" ", strip=True) for cell in row.find_all("td")]
            for row in page.select("tbody tr") if len(row.find_all("td")) == 5
        ]
        expected = [(row["scenario"], STAGES[row["stage"]], outcome_text(row), row["probe"]) for row in rows]
        unmatched = [(scenario, stage, value, probe) for scenario, stage, value, probe in expected if not any(
            cells[:4] == [field_id, scenario, stage, value] and cells[4].startswith(f"{probe};")
            for cells in actual
        )]
        if unmatched:
            raise ValueError(f"{relative}: missing rendered examples for {field_id}: {unmatched}")


def prepare_preview(staged, *, api_dir, julia_dir, handoff_observations):
    mapping = load_json(MAP)
    inventory = load_json(BUILD / "v3-metadata-inventory.json")
    handoff = compare_cases(load_handoff_cases(), handoff_observations)
    source = staged / "source"
    shutil.copytree(DOCS / "source", source, ignore=shutil.ignore_patterns("_generated"))
    expected, examples = stage_fragments(source, mapping, inventory, api_dir, julia_dir, handoff)
    if expected.keys() != topic_pages(mapping).keys():
        raise ValueError("The preview does not cover the complete topic map")
    write_json(staged / "effective-default-examples.json", {"scope": "verified_examples_only", "fields": examples})
    return expected, examples


def build_preview(staged, expected, examples, *, reviews=None):
    html = staged / "html"
    title = "REopt API Reference Draft" if reviews is None else "REopt API Reference Candidate"
    subprocess.run(
        [sys.executable, "-m", "sphinx", "-W", "--keep-going", "-b", "html", "-D",
         f"html_title={title}", "-D", "html_theme_options.use_edit_page_button=0", "-D", "smartquotes=0",
         "-d", str(staged / "doctrees"), str(staged / "source"), str(html)], cwd=REPO, check=True,
    )
    verify_preview(html, expected)
    mapping = load_json(MAP)
    verify_example_tables(html, mapping, examples)
    for difference in reviews or ():
        relative = mapping["inputs"][difference["field"].partition(".")[0]]["page"]
        page = BeautifulSoup((html / relative).with_suffix(".html").read_text(encoding="utf-8"), "html.parser")
        expected_values = [difference["field"], as_json(difference["api"]), as_json(difference["standalone_julia"])]
        if not any([cell.get_text(" ", strip=True) for cell in row.find_all("td")][:3] == expected_values
                   for row in page.select("tbody tr")):
            raise ValueError(f"{relative}: reviewed values for {difference['field']} were not rendered")


def main():
    with tempfile.TemporaryDirectory(prefix="api-reference-preview-", dir=BUILD) as work:
        root = Path(work)
        staged = root / "site"
        expected, examples = prepare_preview(
            staged, api_dir=BUILD / "full-api", julia_dir=BUILD / "julia-mapping",
            handoff_observations=load_json(BUILD / "api-handoff.json")["observations"],
        )
        build_preview(staged, expected, examples)
        publish(staged, BUILD / "api-reference-preview", root / "previous")
    print(f"Verified {len(expected)} pages and {sum(map(len, expected.values()))} sections in docs/build/api-reference-preview.")
    print(f"Verified {sum(map(len, examples.values()))} effective-value examples across {len(examples)} inputs.")


if __name__ == "__main__":
    main()

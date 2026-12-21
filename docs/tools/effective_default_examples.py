from .generate_doc_tables import as_json, table


STAGES = {
    "api": "After v3 validation",
    "handoff": "In the worker payload for Julia",
    "julia": "Standalone Julia",
}


def resolve_examples(definitions, observations, field_ids):
    """Resolve named examples, never infer a default from field metadata or a missing observation."""
    examples = {}
    for field_id, field in sorted(definitions["fields"].items()):
        if field_id not in field_ids:
            raise ValueError(f"Unknown input field in effective-default examples: {field_id}")
        if not field["examples"]:
            raise ValueError(f"No effective-default examples defined for {field_id}")
        examples[field_id] = []
        for case in field["examples"]:
            stage, probe_id = case["stage"], case["probe"]
            probe = observations.get(stage, {}).get(probe_id)
            if not probe or probe["stage"] != "accepted":
                raise ValueError(f"{field_id}: missing accepted {stage} evidence for {probe_id}")
            observed_field = case.get("observed_field", field_id)
            if case.get("omitted", False):
                if observed_field not in probe["absent"] or observed_field in probe["values"]:
                    raise ValueError(f"{field_id}: omission was not observed in {probe_id}")
                outcome = {"kind": "omitted"}
            else:
                if observed_field in probe["absent"] or observed_field not in probe["values"]:
                    raise ValueError(f"{field_id}: value was not observed in {probe_id}")
                outcome = {"kind": "observed_value", "value": probe["values"][observed_field]}
            examples[field_id].append({
                "scenario": case["scenario"], "stage": stage, "probe": probe_id,
                "source": definitions["sources"][case["source"]], "outcome": outcome, "format": field["format"],
            })
    return examples


def outcome_text(example):
    outcome = example["outcome"]
    if outcome["kind"] == "omitted":
        return "Omitted at this stage"
    value = outcome["value"]
    if example["format"] == "value":
        return as_json(value)
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"Expected a numeric value for {example['probe']}, got {value!r}")
    if example["format"] == "usd_per_kw":
        return f"{value:,g} USD/kW"
    if example["format"] == "percent":
        return f"{value:.2%}"
    if example["format"] == "degrees":
        return f"{value:g} degrees"
    raise ValueError(f"Unknown effective-default example format: {example['format']}")


def render_examples(fields, examples):
    rows = []
    for field in fields:
        for example in examples.get(field["id"], ()):
            source = example["source"]
            rows.append((field["id"], example["scenario"], STAGES[example["stage"]], outcome_text(example),
                         f"{example['probe']}; {source['file']}:{source['symbol']}"))
    if not rows:
        return []
    return [
        "### Verified effective-value examples", "",
        "These rows describe tested scenarios only. Omitted from a worker payload does not mean Julia assigns no default. "
        "A missing example is not evidence that a field has no default.", "",
        table(("Field", "Scenario", "Stage", "Observed result", "Probe and source"), rows),
    ]

# Documentation contracts (version 1)

Run `make -C docs test-contract` with the documentation environment active. The tests use synthetic data and do not require Docker, Django, Julia, or any API service. An exporter or resolver must pass its entire output through `validate_snapshot` in `docs/tools/validate_contracts.py` before writing or using it. The validator uses local schema references and rejects empty documents, duplicate field identities, out-of-layer provenance, and incomplete conditional coverage.

| Generated snapshot | What it describes |
| --- | --- |
| `reopt_api_inputs.json` | What the v3 API declares and accepts, including constraints and declared omission behavior. |
| `reopt_api_outputs.json` | What the v3 API returns. Outputs do not have input defaults. |
| `reopt_jl_schema.json` | Mapped public inputs and omission behavior of the pinned standalone Julia package. |
| `resolved_inputs.json` | API input rows with separate Django declarations, effective API validation, Julia behavior for API inputs, standalone Julia behavior, and verified Web Tool prefill where known. |

Use the model's native type for `native_type` and a JSON Schema value definition for `shape`, including array items or union types where known. An empty `bounds` object or `choices` array means no bound or declared choices, not that validation is unexamined. Store alternative input sets at group level using local field names, with constraint evidence in the group rules. Use repo-relative paths and symbols in `source`, relative to the repository identified by its layer.

For conditional defaults, evaluate `cases` in order. A case may constrain only the dependencies it needs. Each case and fallback names an independently asserted probe. Use either a tested fallback or explicit finite `domains`; the latter must cover every possible assignment declared in those domains. Use `lookup` or `calculated` for rules that cannot be represented by literal cases. `none` is a verified absence of an assigned value, not missing evidence. A value of `null` is different from `none`. If a source is unresolved, fail the scoped export.

## Questions for the pilot review

- **PV:** Confirm how single versus named arrays affect mappings and which submitted values survive validation. Distinguish array-tilt defaults from sizing-dependent costs.
- **Electric storage:** Confirm the source and units for each size-class-dependent value and whether the API override and standalone Julia helper agree.
- **Generator:** Probe omitted and explicit costs, including zero, and separate API defaults from off-grid forced overrides and any Julia fallback.
- **CHP:** Verify when alternate fuel type or price becomes required and capture the units on both fuel paths.
- **All four:** Verify what the API actually forwards after field, model, and cross-model validation. Approve API-to-Julia mappings, any normalization of units or types, and pins before using Julia evidence on API rows. A reported Web Tool prefill needs independent client evidence.

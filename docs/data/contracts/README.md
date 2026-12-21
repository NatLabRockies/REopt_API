# Documentation contracts (version 1)

Run `make -C docs test-contract` with the documentation environment active. The tests use synthetic data and do not require Docker, Django, Julia, or any API service. An exporter or resolver must pass its entire output through `validate_snapshot` in `docs/tools/validate_contracts.py` before writing or using it. The validator uses local schema references and rejects empty documents, duplicate field identities, out-of-layer provenance, and incomplete conditional coverage.

| Generated snapshot | What it describes |
| --- | --- |
| `reopt_api_inputs.json` | What the v3 API declares and accepts, including constraints and declared omission behavior. |
| `reopt_api_outputs.json` | What the v3 API returns. Outputs do not have input defaults. |
| `reopt_jl_schema.json` | Mapped public inputs and omission behavior of the pinned standalone Julia package. |
| `resolved_inputs.json` | API input rows with separate Django declarations, effective API validation, Julia behavior for API inputs, standalone Julia behavior, and verified Web Tool prefill where known. |

Use the model's native type for `native_type` and a JSON Schema value definition for `shape`, including array items or union types where known. An empty `bounds` object or `choices` array means no bound or declared choices, not that validation is unexamined. Store alternative input sets at group level using local field names, with constraint evidence in the group rules. Use repo-relative paths and symbols in `source`, relative to the repository identified by its layer.

An API declaration export can carry raw `possible_sets` with `declaration_source` before runtime rules are resolved. An empty alternative is preserved when declared by the model; it does not, by itself, prove that all requests may omit the group. Fields lacking verified units use the explicit `unknown` status rather than being presented as unitless.

Run `make -C docs check-full-api-export` after bootstrapping the Docker images and refreshing the live inventory. It validates the full API declaration export and runs the Wind and Financial probes. It stages API JSON in `docs/build/full-api/` only, not the generated reference. Full Julia field mapping and resolved defaults are separate work.

After the full API export, `make -C docs check-julia-mapping` reflects the constructors and storage types in the pinned Julia image and stages candidate mappings in `docs/build/julia-mapping/`. A constructor keyword, a matching storage field, and a field absent from both surfaces are different kinds of evidence. None alone proves what the API forwards or which defaults depend on the scenario. Keep any API/Julia disagreements visible until reviewed rather than selecting one value.

`make -C docs check-julia-constructor-export` runs the pinned Julia constructors and factories for the selected fields in `docs/data/julia_constructor_probes.json` and `docs/data/julia_thermal_constructor_probes.json`. It validates the partial snapshot and the observed defaults against independently specified expectations, then stages them under `docs/build/julia-constructor-export/`. Shapes describe the scoped constructor results, not every supported input type. The coverage report lists static values that differ from the API; it does not apply a review decision or promote the partial snapshot.

Run `make -C docs check-api-handoff` to verify selected values after saving and reloading the job inputs through the production worker serializer. It uses a disposable PostgreSQL cluster and does not send an HTTP request to Julia or run an optimization.

Run `make -C docs preview-api-reference` to render the staged declarations, Julia observations, and worker handoff evidence for review. The strict build checks every rendered field against the approved inventory and writes to `docs/build/api-reference-preview/` only. It reads previously staged evidence; it does not rerun exporters or satisfy the full generation and drift gates.

The preview renders the named cases in `docs/data/effective_default_examples.json` separately from declarations. Each result must come from an accepted probe: explicitly observed omission is different from `null`, `false`, zero, or missing evidence. The preview also writes `effective-default-examples.json` for review. These examples do not assert defaults for untested scenarios or substitute for a full resolved schema.

With the exporter images bootstrapped and the live inventory refreshed, `make -C docs sync-preview` reruns both exporters and the PostgreSQL handoff probes, checks the evidence, and builds the draft HTML under `docs/build/api-reference-live/`. `check-preview-determinism` runs the draft content pipeline twice into independent staging trees. `check-preview-drift` compares a fresh run with the local live draft baseline and detects added, removed, and changed evidence or fragments. The comparisons cover canonical JSON and MyST fragments, not HTML, doctrees, or narrative. These targets do not publish or modify the committed reference.

The live draft stages `resolution/resolved_inputs.partial.json` and `resolution/coverage.json` for rule review. Only the resolved-input contract accepts the `partial` scope. It means explicitly supported rules for some inputs, not a default of `none` for other fields. `make -C docs check-reference-coverage` rejects a partial scope, missing input rules, or disagreements still awaiting review. A passing draft drift check does not waive this gate.

After the full reference is generated and staged, `make -C docs check-tracked` checks that the exporter tools, schema snapshots, and mapped include fragments exist and are in the Git index. It also rejects untracked or ignored files in the generated roots. Use `make -C docs check-tracked CHECK_TRACKED_ARGS=--clean` in a clean checkout to reject any generated changes. This is a tracking check, not a substitute for full export, coverage, or drift validation.

Reviewed runtime differences are recorded in `docs/data/runtime_disagreement_reviews.json`. The coverage report applies a decision only when the field, scenario, values, probe IDs, and Julia package pin match exactly. A `document_both` decision preserves both values and does not approve any change to the API or Julia implementation.

For conditional defaults, evaluate `cases` in order. A case may constrain only the dependencies it needs. Each case and fallback names an independently asserted probe. Use either a tested fallback or explicit finite `domains`; the latter must cover every possible assignment declared in those domains. Use `lookup` or `calculated` for rules that cannot be represented by literal cases. `none` is a verified absence of an assigned value, not missing evidence. A value of `null` is different from `none`. If a source is unresolved, fail the scoped export.

## Questions for the pilot review

- **PV:** Confirm how single versus named arrays affect mappings and which submitted values survive validation. Distinguish array-tilt defaults from sizing-dependent costs.
- **Electric storage:** Confirm the source and units for each size-class-dependent value and whether the API override and standalone Julia helper agree.
- **Generator:** Probe omitted and explicit costs, including zero, and separate API defaults from off-grid forced overrides and any Julia fallback.
- **CHP:** Verify when alternate fuel type or price becomes required and capture the units on both fuel paths.
- **All four:** Verify what the API actually forwards after field, model, and cross-model validation. Approve API-to-Julia mappings, any normalization of units or types, and pins before using Julia evidence on API rows. A reported Web Tool prefill needs independent client evidence.

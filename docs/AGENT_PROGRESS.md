# Documentation migration progress

- [ ] Phase 0: Pre-flight audit and environment setup (not run as a separate phase).
- [x] Phase 1: Sphinx, MyST, PyData theme, and multiversion scaffold.
- [ ] Phase 2: Schema extraction and generated tables.
- [ ] Phase 3: Content migration.
- [ ] Phase 4: PDF build and print-safe content.
- [ ] Phase 5: CI checks and GitHub Pages deployment.
- [ ] Phase 6: Contributor guide and handoff.

## Phase 1 verification

- `make -C docs html` passed with zero warnings, and `docs/build/html/index.html` was generated.
- `sphinx-multiversion -W docs\source output` passed in an isolated Git fixture. It built `main` and a test release above the floor, skipped a tag below the floor and a tag without Sphinx sources, and rendered same-page version switch links.
- The release floor is `v3.25.0`. The existing repository tag predates the scaffold and will not produce a docs build. No repository branches or tags were changed.
- The PDF link is in place; the PDF build and publication are deferred to Phases 4 and 5. The `sync-docs` target requires the scripts from Phase 2.

To find the Phase 1 commit SHA, run `git log -1 --diff-filter=A --format=%H -- docs/AGENT_PROGRESS.md`.

## Updated plan

The revised plan is in `b3f25856`. The Phase 1 scaffold checkpoint under the previous plan is `7840b0d5`; its results are retained above as historical evidence, not as the revised gate result.

Regenerate the docs dependency lock from the repository root with Python 3.12 available:

```bash
uv pip compile --python-version 3.12 --universal --no-header docs/requirements.in -o docs/requirements.txt
```

### Revised Gate 1: BLOCKED on Linux verification

| Check | Result and evidence |
| --- | --- |
| `python -m pip install -r docs/requirements.txt` and `python -m pip check` | Passed in a fresh Windows environment with Python 3.12.16; no broken requirements. |
| `sphinx-multiversion --help` | Passed. A strict build of an isolated `master` and release-tag fixture also verified that only the development snapshot shows edit links. |
| `make -C docs clean html test-scaffold` | Passed with zero Sphinx warnings. Verified all six required pages under `docs/build/html/`. The permanent test in `docs/tests/test_scaffold.py` checks nested navigation, excluded fragments, and the absence of unavailable version and PDF controls. |
| Fresh install and Gate 1 on Linux | Not run. Docker Desktop did not bring up the local Linux engine; see `docs/BLOCKERS.md`. |

At this checkpoint Phase 2A had not started. The Linux recheck remains open.

### Gate 2A: PASS (local contract tests)

Local work is proceeding without Docker testing. Phase 2A is independent of the runtime pilot and does not clear the open Linux check.

| Check | Result and evidence |
| --- | --- |
| `make -C docs test-contract` | Passed on Windows with Python 3.12.16 and the locked docs requirements. Nine tests exercised value kinds, conditions, inputs and outputs, provenance, and malformed data. The target also failed as expected in a fixture with no tests. |
| `make -C docs test-scaffold html preview-generator` | Passed with zero Sphinx warnings. The example is at `docs/build/generator-preview/index.html`; it is source-grounded, not generated from runtime data. |

The versioned contracts and unresolved pilot questions are in `docs/data/contracts/`. No application services were started, and no schema snapshots or generated reference files were written. Gate 2B requires the four-technology pilot and a technical review before Phase 2C.

### Phase 2B: local preflight

- `python -m pip check` and `make -C docs test-api-pilot-metadata` passed in a separate Python 3.12 environment. The three tests call the real v3 metadata views and check model-level CHP fuel validation with database access disabled.
- `make -C docs test-api-pilot-validation` passed four tests against an isolated, loopback-only PostgreSQL 18.7 cluster on Windows. The tests exercise production-order validation and rollback for PV, ElectricStorage, Generator, and CHP. They also confirm that the Generator export flag omitted from v3 help survives validation when explicitly submitted on-grid.
- `make -C docs test-julia-pilot` passed all 21 assertions with the manifest-pinned Julia 1.13.2 and registered REopt 1.1.0, tree `5a39f3ecddba40783e3bee8430f92223cf1e85ab`. The isolated project's project and manifest files matched the checkout byte for byte. The preflight also rejected Julia 1.13.5 before loading REopt.

### Phase 2B: native comparison ready for technical review

- `make -C docs pilot` passed with a separate API Python environment, disposable PostgreSQL 18.7, and the pinned Julia 1.13.2 project. Both exporters ran live. The comparison matched 18 API and 11 Julia observations and verified the exact values on the four rendered topic pages. Sphinx built with zero warnings.
- `make -C docs test-pilot test-contract` passed (3 pilot tests and 9 contract tests). The metadata and database-backed API regression targets also passed. Rendering the same live evidence into two empty directories produced byte-identical staged content; this was not a full Phase 2C determinism check. A failed exporter left the previous staged report intact.
- Review `docs/build/pilot/report.md` and `docs/build/pilot/html/technologies/index.html`. The staged scope is 11 selected API inputs and four outputs, with five Julia field mappings. The report and evidence identify omitted fields and the Generator help discrepancy. No committed snapshots or narrative files were overwritten.

See `docs/data/pilot/README.md` for native commands. The separate Linux/Compose checks and maintainer decision remain open. Do not start Phase 2C or publish the pilot as a complete reference.

### Phase 2B review handoff

**Status: Approved for the current framework.** The Linux and Compose checks passed; see the verification update below.

- Handoff date: 2026-12-18
- Source revision: `812cf819568191b545b8810c015b9cc458e13366`
- Scope: PV, ElectricStorage, Generator, and CHP; 11 selected API inputs, four outputs, five Julia field mappings, and 29 runtime comparisons.
- Handoff check: `python -m unittest discover -s docs/tests -p test_pilot.py` passed (3 tests).
- Decision (2026-12-18): The technical reviewer approved the current documentation framework for the scoped four-technology pilot identified by the fingerprints below and the Compose report digest in the verification update. This is not approval of the expanded v3 reference or a release.
- Review reference: User-reported decision in this session, 2026-12-18: "the technical reviewer's decision is to approve the current framework". No reviewer name or external reference was supplied.

| Review artifact | SHA-256 |
| --- | --- |
| [Comparison report](./build/pilot/report.md) | `1b8bb34e81184bb18aa2a22ba0ce6510186e9a723d4effb3e0dbd9416c851267` |
| [PV](./build/pilot/html/technologies/pv.html) | `3adaddc5367f0d873f9b8f3dc6eef28ea2fe123ea80acbc77632d6737cb97a25` |
| [ElectricStorage](./build/pilot/html/technologies/electric_storage.html) | `47ab13ded7a70e3fd4e14c6512f373e5a811ed9121bbeb54a0e48987d8c86da9` |
| [Generator](./build/pilot/html/technologies/generator.html) | `e18f68da89c9bc0ed72b19580781008dae79c9fb270c6791a231d4c190a67442` |
| [CHP](./build/pilot/html/technologies/chp.html) | `c31ff0224218290287b3a3cfadad18a9bf14fa80c4253c6ddb326a93472a53fc` |

Record the review reference, scope, decision, and date against these fingerprints. If the reviewed material changes, refresh the fingerprints and request a new decision.

### Phase 2B: offline Compose preparation

- Added the docs-only Compose stack, Python and Julia image recipes, and `bootstrap-export`. The stack derives the Julia version from the pinned manifest and uses an internal network, read-only source mounts, and a per-run writable staging directory.
- `make -C docs check-export-config` passed with a deliberately unreachable Docker endpoint. The configuration guard rejected a published database port, a writable source bind, and a missing staging mount. `make -C docs test-pilot` still passed (3 tests).
- Image builds, container smoke tests, and the PostgreSQL-backed Compose run were not run. The native pilot and its review fingerprints are unchanged. Formal technical review and Linux/Compose verification remain open; Phase 2C has not started.

### Phase 2B: Compose pilot runner prepared

- Added `make -C docs pilot-compose`. It waits for the private PostgreSQL 18 service, runs both bootstrapped exporters with separate writable staging directories, tears down its project, and checks the rendered results before publishing them under `docs/build/pilot-compose/`. It does not replace the native review artifacts.
- `make -C docs check-export-config test-pilot test-contract` passed with no Docker daemon (6 pilot tests, 9 contract tests). The lifecycle tests verify exporter order, teardown on API failure, and output mount isolation.
- `make -C docs test-api-pilot-metadata test-api-pilot-validation` passed (3 metadata tests, 5 database-backed tests). The real PostgreSQL probe refused to initialize a database with existing public tables. A fresh native API export matched the reviewed input schema, output schema, and evidence byte for byte.
- `bootstrap-export` and `pilot-compose` still need a live Linux Docker run. Compare its staged evidence with the native pilot and obtain the pending technical review before Phase 2C.

### Linux and Compose verification (2026-12-18)

- Gate 1 Linux recheck passed in a fresh `python:3.12-slim` container: `pip install -r`, `pip check`, `sphinx-multiversion --help`, the strict Sphinx HTML build into an empty output directory, and `test_scaffold.py`. All six expected pages were present.
- `make -C docs bootstrap-export pilot-compose test-pilot test-contract` passed against the Linux Docker engine using Compose v5.8.1. Both image smoke tests passed. The PostgreSQL-backed Compose run verified all 29 runtime observations, and Sphinx built all four pilot pages with zero warnings. Six pilot tests and nine contract tests passed.
- All six staged JSON files and all four Markdown fragments matched the native pilot byte for byte. The original review artifacts were not replaced. No pilot containers, networks, or volumes remained after teardown.
- [Compose comparison report](./build/pilot-compose/report.md) (SHA-256 `a06337b750c71df54fc577eb496de2421db6cf846a0fab4c5cb00cd030fb94a0`). Framework approval is recorded above. Phase 2C has not started.

### Phase 2C: inventory and mapping review

- `make -C docs inventory-inputs` ran the actual v3 help, inputs, and outputs builders in the bootstrapped Compose API image without a database. The report at `docs/build/v3-metadata-inventory.json` inventories 29 input groups (619 advertised fields) and 26 output groups (512 advertised fields). Both group sets match `docs/data/topics.json`.
- The command intentionally failed on six unreconciled model fields omitted by metadata: `GHP.is_ghx_hybrid`, `HighTempThermalStorage.fluid`, and the four `Financial.pwf_emissions_cost_*_grid` outputs. They share the `id` suffix caught by the metadata filter. That explains their absence from help, but does not prove which inputs are accepted or which outputs clients receive. The scoped Generator exception remains explicitly reconciled using the Phase 2B probe.
- The routing inventory identifies 11 planned Django view patterns plus v3 job submission, and separately lists the other patterns and Tastypie service registrations. It is not a full REST contract.
- On 2026-12-18, the user opted to defer all six fields. `docs/data/topics.json` records two input and four output deferrals with reasons. The inventory reports deferrals separately from verified exceptions. These fields are outside the generated reference scope for now, not confirmed unsupported.
- All three inventory unit tests passed, and the deferrals exactly matched the six mismatches in the previous live report. Docker became unreachable during the rerun and teardown, so the existing report was not replaced. Retry once the Linux engine is back and check cleanup of project `reopt-docs-20929efaf4456e98`.
- After Docker recovered, `python -m docs.tools.inventory_inputs` passed. The refreshed report lists 29 input groups, 26 output groups, and exactly six tracked deferrals with no unresolved mismatches. The interrupted run's empty network was removed, and the new run cleaned up its own resources.
- Topic-map framework approved by the user on 2026-12-18 (this session: "I approve the current framework"). This covers the proposed destinations for all 29 input and 26 output groups and retains the six pending-verification deferrals. Placements can change later; preserve published links if a topic moves. This is not approval of unresolved field behavior or a release.
- Reviewed `docs/data/topics.json` Git blob: `b1c7b9aa3b8328073e9a6cc757bcbc0d249b58d0`. Inventory report SHA-256: `2301933d89e387c2830758fbf7d43a2ae2d942f0cf08aa2121715ae1289cbbde`.
- `make -C docs scaffold-topics` created 31 draft pages for the 29 input and 26 output mappings, with shared pages where the map places inputs and outputs together. It registered them in the two chapter toctrees. A second run made no changes; the scaffold regression test confirmed existing prose and navigation are preserved.
- An isolated strict Sphinx build with synthetic include fragments verified all 31 page links and 55 section anchors. No synthetic data was left in the source tree. The staged pilot renderer also rebuilt and verified the previously collected pilot observations without replacing the reviewed pilot.
- Next: implement the full exporters and renderer, including expanded Wind and Financial runtime tests. The real include fragments are not present yet; the ordinary strict HTML build of the expanded reference depends on `sync-docs` producing them.

### Phase 2C: full API declaration export

- `python -m docs.tools.check_full_api_export` passed using the bootstrapped Compose images. It validated 620 input fields (619 advertised plus the verified Generator flag) and 512 advertised output fields. The six deferred fields remain outside the exported declarations and are tracked in evidence.
- The 23 API cases matched independent fixtures, including Wind's class lookup, explicit zero, and omitted class, and Financial's omitted and explicit offtaker discount rate. The pinned Julia helper independently returned the expected commercial and federal discount rates. The API export preserves declared alternative input sets without treating them as tested rules.
- Ten contract tests and six pilot tests passed. A fresh scoped API export matched the three reviewed Compose pilot API files byte for byte.
- Results are staged in `docs/build/full-api/` only. Next: map the full Julia inputs and resolve and render effective defaults. This does not yet produce the include fragments required by the ordinary HTML build.

### Phase 2C: pinned Julia mapping inventory

- `python -m docs.tools.check_julia_mapping` passed with the pinned Compose Julia image. The candidate report accounts for all 620 exported API inputs: 520 constructor keyword matches, 92 stored-field-only matches, and eight without either match. The unmatched fields are solver/job controls under `Settings`, user metadata under `Meta`, and ground heat exchanger handoff fields under `GHP`. Constructor and storage matches are not verified forwarding or default rules.
- Six standalone Wind and Financial observations matched independent fixtures. Commercial Wind omission resolves to 6,782 USD/kW in the API validator and 6,728 USD/kW when the pinned Julia constructor is called on its own. The constructor preserved 6,782 USD/kW when explicitly supplied. The report retains both defaults and flags the difference for technical review.
- Five inventory tests and six pilot tests passed. The candidate map and evidence are staged under `docs/build/julia-mapping/`. Next: reconcile the routes that transform API inputs and review the Wind difference before turning candidate mappings into effective defaults. No full reference fragments were written.

### Phase 2C: review preview of API declarations

- `python -m docs.tools.preview_api_reference` passed. The warning-free Sphinx build verified the exported fields in all 55 sections across 31 topic pages. Its Wind and Financial pages distinguish Django declarations from the observed API and Julia behavior, and the six deferrals are noted outside the reference tables.
- Review `docs/build/api-reference-preview/html/index.html`. This preview uses the already-staged and validated evidence; it did not rerun exporters, overwrite narrative, or publish reference snapshots. Full resolution, generation, and drift checks remain open.

### Phase 2C: worker serialization evidence

- `python -m docs.tools.check_api_handoff` passed nine cases in disposable PostgreSQL. It ran the API validation sequence, saved and reloaded through `get_input_dict_from_run_uuid`, verified the expected payload fields and omissions, and rolled back each case. No HTTP request or optimization ran.
- The worker payload retained the API's 6,782 USD/kW commercial Wind cost, omitted the unfilled Wind cost and class, and distinguished explicit from omitted Financial discount rates. CHP single prices became scalars while monthly prices remained arrays. The probe also covered the Generator flag, single-PV array normalization, and solver-control fields.
- The strict preview rebuilt all 31 pages with the handoff notes. Six pilot regression tests passed. Evidence is staged at `docs/build/api-handoff.json`; no reference snapshots were replaced. Next: use the reconciled evidence to implement effective-default generation, keeping unverified cases and reviewed disagreements explicit.

### Phase 2C: effective-value example tables

- The local preview now resolves 25 named cases across seven input fields from the API, worker handoff, and standalone Julia evidence. It validates every observed value or omission, renders rows by stage with source and probe references, and records the same rows in `docs/build/api-reference-preview/effective-default-examples.json`.
- The strict preview build passed on all 31 pages; it checked 55 declaration sections and the exact example rows. Two focused example tests and six pilot tests passed. Unverified scenarios are not given an effective default, and the Wind discrepancy remains visible.
- Next: expand tested default rules into the full resolved schema and live generation/drift gates. No committed snapshots or reference fragments were replaced.

### Phase 2C: live draft generation and drift checks

- `python -m docs.tools.live_reference_preview sync` regenerated the API declarations, Julia mapping evidence, and worker handoff probes from fresh Compose runs. The strict Sphinx build checked all 31 topic pages, 55 sections, and 25 effective-value examples before staging the draft under `docs/build/api-reference-live/`.
- `python -m docs.tools.live_reference_preview determinism` matched all 61 JSON and MyST content files across two independent live runs. `python -m docs.tools.live_reference_preview drift` matched a third live run against the staged baseline. The regression test detects added, deleted, and edited output files without treating narrative as generated data.
- The manifest covers draft evidence and fragments only, not HTML or committed reference files. The full resolved-schema and release drift gates remain open; the verified examples are not assumed to be complete effective defaults.

### Phase 2C: partial resolved rules and coverage gate

- The live draft now writes schema-validated rules for Generator installed cost, Wind installed cost, and the Financial offtaker discount rate under `docs/build/api-reference-live/resolution/`. Examples outside those rules are not counted as resolved.
- Fresh probes compared residential, commercial, medium, and large Wind costs. Only the commercial class differed: 6,782 USD/kW in the API and 6,728 USD/kW in standalone Julia. An explicitly empty API class did not trigger the cost lookup.
- `python -m docs.tools.resolve_verified_defaults` rejected release coverage as intended: three of 620 input rules are recorded, 617 remain unresolved, and the commercial Wind disagreement is still pending review. Two gate unit tests, the draft drift regression, and ten contract tests passed.
- The strict live draft build passed and a fresh drift run matched all 63 canonical files. No reference snapshots were replaced. Next: use the per-group coverage list to prioritize remaining runtime rules; do not broaden a default from a single example or promote the partial snapshot.

### Phase 2C: Settings and Generator rules

- The live worker-serialization suite passed 17 cases. Nine Settings rules and four Generator operating/replacement rules were added, bringing the partial schema to 16 of 620 input rules. Defaults, explicit inputs, and off-grid cases were independently asserted; no solver was launched.
- The worker preserves an explicit grid-connected `run_bau: false`, forces `false` off-grid, and omits an explicit on-grid `null`. The last observation is about serialization only, not a claim that the Julia HTTP handler accepts an omitted job control. Generator replacement year follows the financial analysis period on-grid and defaults to year 10 off-grid; the off-grid replacement cost follows installed cost when omitted.
- The live 31-page draft built with zero warnings and updated the Settings and Generator examples. The release guard still rejects the partial schema: 604 inputs remain unresolved and the commercial Wind disagreement is still open. No reference snapshots were published.

### Phase 2C: PV and Wind validation rules

- The worker-serialization suite passed 26 cases. The new renewable fixtures use zero maximum capacity to verify input behavior without a resource download or solver run. They cover all five PV array types, southern and equatorial azimuth defaults, explicit orientations, and grid/off-grid reserve and export cases.
- Added eight PV rules and five Wind rules. The partial schema now covers 29 of 620 API inputs. Grid-connected validation forces PV and Wind reserve to zero; off-grid validation forces export flags false but preserves submitted reserve fractions. The strict live draft build passed and includes new PV azimuth and Wind reserve examples.
- `check-reference-coverage` still rejects the partial schema: 591 inputs remain unresolved and the commercial Wind disagreement is still open. No reference snapshots were published.

### Phase 2C: battery and electric-load rules

- The worker-serialization suite passed 31 cases. Added seven ElectricStorage rules and five ElectricLoad rules. The partial schema now covers 41 of 620 API inputs.
- On omission, backup dispatch used an 80% minimum battery state of charge and optimized dispatch used 20%. The grid-dependent initial SOC and grid-charging defaults were tested separately from explicit input handling. Omitted installed battery costs were absent from the worker payload; these rules do not assign Julia cost defaults.
- Off-grid validation forced the critical-load fraction to 1, but preserved explicit reserve and minimum-load fractions. Grid-connected validation preserved a supplied critical-load fraction and forced reserve and minimum-load fractions to their grid-connected values. The corresponding draft examples rebuilt with zero warnings.
- The release guard still rejects the partial schema: 579 inputs remain unresolved and the commercial Wind disagreement is open. No reference snapshots were published.

### Phase 2C: Site and Financial validation rules

- The handoff suite validated 42 cases, including separate rejections for missing federal state and missing procurement type. Added seven Site rules and eight Financial rules, bringing the partial schema to 56 of 620 API inputs.
- Worker serialization verified that single ownership copies the offtaker tax/discount rates over supplied owner rates, while third-party ownership preserves explicit owner rates and leaves absent rates unset. Grid-connected omission of the microgrid upgrade fraction serialized as 0; explicit null serialized as 0.3. The Site resilience minimum used the longest supplied outage duration when omitted or set to zero.
- The full live draft rebuilt without Sphinx warnings and verified the new Site and Financial examples. The release guard still rejects the partial schema: 564 input rules remain unresolved, and the commercial Wind disagreement is open. No reference snapshots were published.

### Phase 2C: boiler, existing chiller, and electric heater rules

- Grouped omission and explicit-value fixtures verified and resolved all 47 exported API fields for ExistingBoiler (17), Boiler (14), ExistingChiller (5), and ElectricHeater (11). The handoff suite passed 49 cases in total. The partial schema now covers 103 of 620 API inputs.
- Both boiler inputs require a fuel price when submitted: Boiler rejected omission during field validation; ExistingBoiler rejected it during model validation. ExistingBoiler efficiency defaulted to 80% for hot water and 75% for steam. Its emissions and renewable-fuel lookup was checked for all four advertised fuels. An omitted ExistingChiller COP stays out of the worker payload; this does not establish a Julia COP.
- The live preview rebuilt without Sphinx warnings and the release gate still rejects the partial schema (517 unresolved fields and the commercial Wind disagreement remains open). A Windows staging rename failed once and preserved the prior draft; the retry replaced it successfully. No reference snapshots were published.

### Phase 2C: thermal storage and steam turbine rules

- Grouped omission and explicit-value fixtures verified all 81 exported API fields for HotThermalStorage, ColdThermalStorage, HighTempThermalStorage, and SteamTurbine. The handoff suite passed 51 cases in total. The partial schema now covers 184 of 620 API inputs.
- These rules distinguish values supplied by the API from unset fields omitted at the worker boundary. For example, the worker sends the hot-water temperature default of 180 °F but omits an unspecified SteamTurbine installed cost. The high-temperature storage fluid field remains deferred; no standalone Julia defaults were inferred for this batch.
- The strict live draft build and targeted regression tests passed. The release guard still rejects the partial schema: 436 input rules remain unresolved, and the commercial Wind disagreement is open. No reference snapshots were published.

### Phase 2C: generation scalar inputs

- Added 94 API-side rules in one batch: 37 Generator, 34 PV, and 23 Wind inputs. The partial schema now covers 278 of 620 fields. All 54 handoff cases passed. The PV name and six PV/Wind time-series inputs were intentionally not resolved by the scalar probes.
- The worker preserves an explicit nonzero Generator half-load efficiency, but replaces omission or explicit zero with the full-load efficiency. An unset PV installed cost stays out of the worker payload; this is not a Julia cost claim. Draft examples cover both behaviors.
- The strict live draft built and the release guard correctly rejected the partial schema with 342 unresolved inputs. The commercial Wind discrepancy remains open and no reference snapshots were published.

### Phase 2C: CHP pass-through and fuel-price rules

- Added 58 of 76 CHP API-stage rules, including defaults retained by the worker, omitted sizing fields, primary and secondary fuel-price requirements, and on-grid reserve overrides. The handoff suite passed 63 cases, including rejections for missing fuel prices and incompatible fuel switch/limit inputs.
- The strict live draft rebuilt without warnings. The coverage guard still rejects the partial schema: 336 of 620 input rules are resolved, 18 CHP inputs and 284 inputs overall remain unresolved, and the commercial Wind discrepancy is still open. No reference snapshots were published.

### Phase 2C: remaining CHP validation and handoff rules

- Added the remaining 18 CHP API-stage rules (76 of 76). The handoff suite passed 82 cases, including all four standard fuel lookups for primary and secondary fuels, required custom-fuel inputs, paired fuel caps, incompatible fuel switches, naming, maintenance periods, and production-series resampling and invalid-length rejection.
- The strict live draft rebuilt without warnings. These rules describe API validation and the worker payload, not a complete set of standalone Julia CHP defaults. The coverage guard correctly rejected the overall partial schema: 354 of 620 resolved, 266 unresolved, and commercial Wind still awaiting review. No reference snapshots were published.

### Phase 2C: geothermal, thermal, battery, and financial batches

- Added 120 API-stage rules: 37 GHP, 23 CST, 10 AbsorptionChiller, and the remaining 30 ElectricStorage and 20 Financial rules. Three GHP heat-exchanger handoff fields still need dedicated validation or stored-response probes.
- The 92-case handoff suite verified the GHP useful-life floor at the analysis period, CST series forwarding, storage fixed-SOC resampling and invalid-length rejection, and worker omission versus explicit Financial rates and battery sizing fields. These probes do not establish standalone Julia defaults for omitted values.
- The live draft rebuilt without Sphinx warnings. `check-reference-coverage` still rejects the partial schema: 474 of 620 rules are resolved, 146 remain, and the commercial Wind discrepancy is open. No reference snapshots were published.

### Phase 2C: electric utility and tariff rules

- Added all 26 ElectricUtility rules and 12 ElectricTariff rules. The 108-case live handoff suite verified outage requirements and uniform probabilities, Cambium levelization, emissions factor defaults and resampling, accepted tariff alternatives, scalar export rates, and coincident peak timestep handling. No external tariff lookup ran.
- The strict live draft rebuilt without warnings. Four URDB tariff inputs still need dedicated validation or lookup evidence. The overall release guard rejected the partial schema as intended: 512 of 620 resolved, 108 unresolved, and commercial Wind still awaiting review. No reference snapshots were published.

### Phase 2C: air-source heat pumps and remaining Site rules

- Added all 36 ASHP rules and the remaining nine Site rules. All 118 handoff cases passed, including expected rejections for supplying both heat-pump minimums, mismatched reference arrays, and missing coordinates.
- Both heat-pump groups send a 25% minimum peak-capacity fraction when neither minimum is supplied. When an absolute minimum is supplied instead, the fraction stays out of the worker payload. No standalone Julia defaults were inferred for unset heat-pump parameters.
- The strict live draft built and the release guard rejected the overall partial reference: 557 of 620 resolved, 63 unresolved, and the commercial Wind disagreement still open. No reference snapshots were published.

### Phase 2C: load profiles and reference-inheritance blocker

- Added 38 API-stage load rules across ElectricLoad, CoolingLoad, SpaceHeatingLoad, DomesticHotWaterLoad, and ProcessHeatLoad. The 127-case handoff suite verified series resampling, explicit scaling inputs, electric reference profiles forcing year 2017, and direct heating loads leaving an omitted addressable fraction out of the worker payload.
- A live thermal-load inheritance attempt raised `UnboundLocalError` because `InputValidator.cross_clean` calls `assign_ref_buildings_from_electric_load` before the nested helper is defined. Nine thermal-load reference fields remained unresolved at this checkpoint, pending isolated reproduction and positive inheritance probes.
- The strict live draft built with zero warnings. The coverage guard rejected the partial schema as intended: 595 of 620 resolved, 25 unresolved, and the commercial Wind disagreement remains open. No reference snapshots were published.

### Phase 2C: reference inheritance verified

- Isolated probes confirmed that an omitted cooling reference was skipped because the field arrives as an empty string, while heating inheritance invoked the nested helper before its definition. Moved the helper above its first call and allowed blank cooling references to inherit only when no direct profile or electric-load fractions were supplied.
- The 135-case live handoff suite passed. Single and blended electric reference profiles reached all three thermal loads, a missing inheritance source returned a validation error, and explicit annual and monthly cooling fractions still worked without a reference. The strict live draft rebuilt without warnings.
- All nine pending thermal-load reference rules are now resolved. Coverage is 604 of 620 API inputs; 16 remain across ElectricTariff, GHP, Meta, PV, and Wind. The full release gate still rejects the partial schema, and the commercial Wind discrepancy remains open.

### Phase 2C: API input-rule coverage complete

- The remaining 16 API-stage rules are verified, bringing coverage to 620 of 620. The live handoff suite passed 153 cases, including renewable time-series resampling, Meta exclusion from the model payload, offline URDB validation/serialization, and nested GHP exchanger validation and stored-response lookup.
- The nested GHP field-validation code is now shared by the API endpoint and the handoff probes. The stored-response test used a synthetic record in disposable PostgreSQL; no exchanger simulation or live utility-rate lookup ran.
- The strict live draft built and its drift check matched all 63 canonical files. The full release guard still rejects the draft because the commercial Wind difference awaits a review decision. The partial resolution also does not replace the required full Julia export and committed reference checks. No reference snapshots were published.

### Phase 2C: reference Git tracking gate

- Added `check-tracked` for the four required schema snapshots, the input/output fragments derived from the approved map, and the three exporter/renderer tools. It rejects missing, ignored, or untracked generated files; optional `--clean` rejects staged and unstaged generated changes.
- The isolated Git regression passed. The real checkout failed the tracking gate as expected because the full snapshots are not yet generated or staged. The Wind decision and full Julia export are still prerequisites; no files were staged, committed, or published.

### Phase 2C: commercial Wind documentation decision

- On 2026-12-20, Grant Ellwood approved documenting the two verified commercial Wind values as distinct behaviors: 6,782 USD/kW from API validation and 6,728 USD/kW from the pinned standalone Julia constructor. The approval is for documentation only; neither runtime value was changed.
- The review is recorded against the exact stage values, probe IDs, and REopt package pin. The fresh live build passed and the coverage report marks the difference `reviewed_document_both`. The release guard still stops because the schema is scoped as partial; the full Julia export and committed reference checks remain open.

### Phase 2C: pinned standalone Julia constructor export

- Extended the Julia schema exporter with an explicitly partial runtime scope. `python -m docs.tools.check_julia_constructor_export` passed against the pinned image: 19 constructor probes verified 64 API-mapped fields across Settings, Site, Generator, Wind, ExistingBoiler, ExistingChiller, and Boiler. The snapshot and evidence are staged in `docs/build/julia-constructor-export/`.
- The comparison surfaced two stage differences for review: Generator `max_kw` (API 1e9, standalone Julia 1e6) and `production_incentive_max_kw` (API 0, standalone Julia 1e9). Neither behavior was changed, and the previous Wind approval does not cover them.
- Contract and pilot regression suites passed. This is not a full Julia export or a replacement for the committed snapshots; the remaining constructors and scenario-dependent inputs still need verified mappings/default rules before full release checks.

### Phase 2C: PV and thermal Julia constructor batch

- Expanded the pinned Julia snapshot from 64 to 150 fields across 12 groups. The 34 probes now cover PV, CST, ElectricHeater, and the space- and water-heating ASHP factories with local inputs. A second live run reproduced all three staged JSON files byte for byte; contract and pilot regression tests passed.
- Two new static stage differences are listed for review: CST `max_kw` (API 1e9, standalone Julia 1e10) and ElectricHeater `can_supply_steam_turbine` (API true, standalone Julia false). No runtime values changed. Calculated defaults remain separately represented; the static comparison is not an exhaustive disagreement review.
- The export remains partial. Next: verify the mapped dictionary-backed and scenario-coupled Julia inputs before the full reference generation and release checks.

### Phase 2C: dictionary-backed Julia storage batch

- Added 88 API-mapped fields across ElectricStorage and hot, cold, and high-temperature thermal storage. The pinned partial export now covers 238 fields across 16 groups in 48 probes. The probes check the returned storage objects with real Site, Financial, and ElectricLoad context rather than reading the intermediate defaults structs.
- Verified sector-dependent incentives, load-dependent battery cost tiers, off-grid export overrides, and fixed-SOC dispatch overriding explicit SOC controls. The battery probes do not cover SAM-backed peak-shaving or self-consumption strategies. Thermal fields used only in cost calculations were not inferred from derived values; the `HighTempThermalStorage.fluid` deferral is unchanged.
- Added one static difference for technical review: omitted `ElectricStorage.max_kw` resolves to 1,000,000,000 kW at the API stage and 100,000 kW in the pinned standalone Julia constructor. No runtime values changed.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs reproduced all three draft JSON files byte for byte. `python -m docs.tools.run_pilot --backend compose` passed with a warning-free strict Sphinx build, and the contract and pilot regression suites passed (16 tests). Full Julia coverage and the release gates remain open.

### Phase 2C: SteamTurbine and AbsorptionChiller Julia batch

- Added 33 API-mapped fields in eight probes, bringing the pinned partial export to 271 fields across 18 groups in 56 probes. The cases verify boiler-load-dependent steam turbine sizing and costs, federal incentives, and absorption chiller costs interpolated from cooling load. The chiller cases also verify that an explicit heat-transfer medium takes precedence over CHP, which takes precedence over the existing boiler.
- Explicit turbine inlet temperature and production ratios were checked as overrides only. The omitted temperature is calculated internally from steam conditions rather than written to the returned temperature field; the calculated ratios still need independent expectations before export.
- Two new static stage differences require technical review: `AbsorptionChiller.max_ton` (API 1e8, standalone Julia 1e10) and `SteamTurbine.max_kw` (API 1e8, standalone Julia 1e9). Neither behavior was changed.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON. All 16 contract and pilot regression tests passed. The full standalone export and release gates remain open.

### Phase 2C: Financial Julia constructor batch

- Added all 29 advertised Financial input fields in six pinned probes, bringing the partial export to 300 fields across 19 groups in 62 probes. The cases distinguish federal Mountain and Pacific rates, direct and third-party ownership, on-grid and off-grid cost overrides, and CAMx coverage. Health cost defaults are calculated rules, not universal zeroes.
- Outside CAMx, the pinned constructor preserved explicit health costs with the health objective disabled. A separate live attempt with the objective enabled rejected that same fully specified input despite the error message suggesting custom costs as an alternative. The in-grid objective case passed. No runtime behavior was changed.
- `Financial.value_of_lost_load_per_kwh` accepts a numeric scalar or array in the constructor. Its omitted value differs between API validation (0 USD/kWh) and standalone Julia (1 USD/kWh); this needs technical review.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs reproduced all three draft JSON files byte for byte. The generated schema accepted numeric scalars and arrays and rejected strings and mixed arrays. All 16 contract and pilot regression tests passed. Full standalone coverage and the release gates remain open.

### Phase 2C: pinned Julia load constructor batch

- Added eight probes covering ElectricLoad, CoolingLoad, SpaceHeatingLoad, DomesticHotWaterLoad, and ProcessHeatLoad. The probes check full returned profiles against independent expectations for hourly-to-subhourly repetition, critical load and off-grid overrides, cooling from tons or an electric-load fraction, and heating fuel converted with boiler efficiency and addressable fractions.
- Exported five ElectricLoad input defaults, including the reference-profile year and grid-dependent operating reserve and minimum load served. The four thermal load groups are tracked as probed without exported defaults: their returned thermal profiles and annual demand are not the same quantities as the submitted inputs. The partial export now has 305 fields across 20 schema groups in 70 probes.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs reproduced all three draft JSON files byte for byte. All 16 contract and pilot regression tests passed. This batch added no static stage differences; the remaining input rules and release checks are still open.

### Phase 2C: pinned Julia tariff and utility constructor batch

- Added 14 exported fields in six ElectricTariff and ElectricUtility probes, bringing the partial export to 319 fields across 22 schema groups in 76 probes. The offline tariff cases verify annual and monthly rates, monthly rates taking precedence over the annual rate, inline URDB with monthly and time-of-use adders, and the signs and values of NEM, wholesale, and excess export rates.
- The utility cases verify local AVERT region selection and explicit overrides, scalar and hourly emissions profile expansion, equal outage probabilities when omitted, and zero off-grid emissions and clean energy series. The off-grid case supplies the outage interval that Scenario would pass to the constructor. Live Cambium and URDB lookups were not exercised.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON. The generated outage duration schema rejected fractional values and continued to accept numeric probabilities and Financial scalar/array inputs. All 16 regression tests passed; the batch added no static stage differences. CHP and GHP remain the mapped groups with no constructor probes; Meta is API-only.

### Phase 2C: pinned Julia CHP constructor batch

- Added 73 of 76 advertised CHP inputs in six dictionary-constructor probes. The partial export now has 392 fields across 23 schema groups in 82 probes. The cases verify electric-load sizing, steam-boiler efficiency selection, electric-only normalization, sector incentives, capacity-limited fuel and fuel switching, and subhourly availability profiles.
- The omitted `prime_mover` remains null on the returned CHP object even when the sizing helper uses reciprocating-engine data. The constructor also leaves omitted fuel escalation unset; Scenario fills it later. The probe batch does not export the required fuel-cost input, Scenario's cooling-sizing flag, or structured unavailability periods.
- Omitted `CHP.production_incentive_max_kw` differs: API 0 kW, standalone Julia 1e9 kW. No runtime values changed. A live attempt also found that the scalar installed-cost constructor rejects a JSON integer where the equivalent floating-point literal is accepted.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON. All 16 contract and pilot regression tests passed. GHP is the remaining Julia-mapped group without constructor probes; field-level gaps and release checks remain open.

### Phase 2C: pinned Julia GHP constructor batch

- Added 33 exported GHP fields in three probes with synthetic heat-exchanger responses. The cases verify water-to-air and water-to-water heat-pump sizing, conversion of heating and cooling series, borehole-derived versus explicitly supplied GHX costs, and sector incentives. No GhpGhx sizing model or UUID lookup was run.
- Kept the converted purchase flag and derived outputs as evidence, not input defaults. The separate thermal-factor helpers and API-mediated nested exchanger inputs remain outside this constructor batch; the `GHP.is_ghx_hybrid` deferral is unchanged.
- The partial export now has 425 fields across 24 schema groups in 85 probes. All 28 Julia-mapped API groups have constructor probes; four thermal load groups have evidence only, and Meta is API-only. Comparing the partial schema with the live API inventory leaves 195 API fields without a same-ID Julia export row. That count includes API-only and transformed fields and is not a count of missing standalone defaults.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON, all 16 regression tests passed, and no new static stage differences were found. Field-level reconciliation, outstanding technical reviews, and the release gates remain open.

### Phase 2C: field reconciliation and Generator/Wind coverage

- Added the remaining 26 Generator and 25 Wind fields, including the accepted but unadvertised `Generator.sells_energy_back_to_grid`. The partial export now covers all 42 Generator and all 34 Wind API fields, with 476 fields total in 88 probes. The cases verify generator fuel and export overrides, Wind's federal incentive defaults, supplied resource profiles, and off-grid export overrides.
- The coverage report now lists unmatched IDs by Julia-mapped group and lists API-only IDs separately. The live inventory was independently checked to partition into 476 same-ID exports, two API-only fields, and 142 mapped API fields without a same-ID export. The latter still includes transformed fields that need reconciliation, not necessarily an exported default.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON, and all 16 regression tests passed. No new static stage differences were found. The existing commercial Wind review remains scoped to the previously approved comparison.

### Phase 2C: transformed tariff, utility, and load evidence

- The coverage report now links each evidenced transformed input to a probe ID and verified Julia return fields, without assigning a standalone default to a derived result. The checker rejects links to inputs that were not supplied or unmatched, and links to unverified return fields.
- Added four probes for annual demand and coincident peak tariffs, normalized annual electric load, and cooling from monthly or per-timestep electric-load fractions. Together with existing tariff, utility, and heating probes, the report now links 29 mapped inputs to transformed evidence. It retains 476 standalone export rows and separately lists 113 mapped inputs with neither form of evidence. No live URDB or Cambium requests were made.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON across 92 probes. All 17 contract and pilot regression tests passed, including a new test that rejects dangling evidence links. This is still a partial export.

### Phase 2C: heat pump and boiler/heater field reconciliation

- Added 11 standalone rows for air-source heat-pump reference curves and calculated sizing limits. Added 16 transformed input links covering ton-based sizing and peak-load minimums, boiler fuel cost, and MMBtu-based boiler and electric-heater cost and capacity conversions. The probes check reference interpolation, backup operation, cooling-disabled behavior, and load-based sizing bounds.
- All API fields in ASHPSpaceHeater, ASHPWaterHeater, Boiler, and ElectricHeater now have either a same-ID standalone row or a verified transformed input link. That is constructor evidence, not a claim that every rule or scenario path is exhaustive. The overall draft has 487 exported rows, 45 transformed input links by field, and 86 mapped fields still without either.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON across 96 probes. All 17 contract and pilot regression tests passed. No new static stage differences were found.

### Phase 2C: PV, Site, and equipment profile reconciliation

- Added 11 standalone rows and 10 supplied-input evidence links. The pinned cases verify PV size-class O&M, federal incentives and subhourly production-factor expansion; Site coordinates, state normalization and ambient temperatures; and existing boiler/chiller fuel and capital-cost handling. The CST profiles and battery fixed state-of-charge series are verified as supplied inputs, not default values.
- PV, Site, ExistingBoiler, ExistingChiller, CST, and ElectricStorage no longer have fields without either a same-ID export or a verified supplied-input link. This does not cover every scenario path, such as SAM-backed battery dispatch. The draft now has 498 standalone rows, 55 transformed evidence links by field, and 65 mapped fields still without either.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON across 97 probes. All 17 contract and pilot regression tests passed, with no new static stage differences.

### Phase 2C: packaged and scaled load profiles

- Added 12 pinned Julia probes and 22 transformed input links across electric, cooling, space-heating, domestic-hot-water, and process-heat loads. The cases verify named and weighted flat/shift profiles, annual cooling and heating energy scaling, normalization with an addressable load fraction, and electric peak flattening from 8 to 7 kW while preserving energy. The probes compare every hourly value with independently specified expectations.
- The draft now has 498 standalone export rows, 77 fields with transformed evidence, and 43 mapped inputs still lacking either. Remaining load gaps include monthly energy inputs, calendar-year effects, a supplied critical-load series, and normalization for domestic hot water and process heat.
- Two fresh `python -m docs.tools.check_julia_constructor_export` runs produced byte-identical draft JSON across 109 probes. All 17 regression tests passed. This evidence does not require external profile requests, and no new standalone default rows were introduced.

### Phase 2C: monthly load inputs and calendar behavior

- Added seven pinned probes and 12 transformed input links. The monthly cases verify that January 2018 energy lands on its 552 weekday hours and leaves all other hours at zero, across electric, cooling, space-heating, domestic-hot-water, and process-heat profiles. Separate expectations verify preservation of a supplied on-grid critical-load series and normalization of uneven hot-water and process-heat profiles.
- Compared every timestep with independently specified expectations. Monthly and normalized series use an absolute tolerance of 1e-10 kW for floating-point roundoff; the regression checks reject shifted or missing hours, booleans, and deviations above the tolerance. The critical-load case exercises the typed Julia keyword (`Vector{Real}`), not JSON deserialization through Scenario.
- All five load groups now have either a standalone export row or a transformed input link for each API field. The draft has 498 standalone export rows, 89 transformed inputs, and 31 mapped fields still without either. Two fresh pinned exports reproduced all three draft JSON files byte for byte across 116 probes, and all 18 regression tests passed.

### Phase 2C: CHP sizing, GHP response handling, and turbine overrides

- Added nine transformed input links. CHP probes verify that including the supplied cooling load raises the sizing limit from about 292.60 to 475.48 kW, that a three-hour maintenance period maps to the requested hourly indices, and that monthly fuel prices are preserved. GHP probes now supply the response through `ghpghx_responses` and check its conversion and sizing results, building-area O&M, and the purchase flag. SteamTurbine evidence covers explicit temperature and production ratios, not their omitted internal calculations.
- Compose stalled twice during container creation. Both isolated projects were cleaned up without replacing the existing draft. Two fresh runs then passed using the same pinned image with no network or host bind mounts, copying the fixture/tool files and pin into each container and using the existing Python verifier and publisher. All three draft JSON files were byte-identical.
- The draft now has 498 standalone export rows, 98 inputs with transformed evidence, and 22 mapped inputs still lacking either, across 118 probes. All 18 contract and pilot regression tests passed. No runtime behavior or release snapshots changed.

### Phase 2C: thermal depreciation and API-wrapper reconciliation

- Verified how `macrs_itc_reduction` changes the returned net-present cost for cold, hot, and high-temperature thermal storage. Paired omitted-value and explicit-value probes exercise a nonzero tax rate and ITC; the expected costs were calculated separately from the constructor. Also verified that the GHP constructor preserves explicitly supplied heating and cooling thermal factors. Their scenario-level omission lookups are not covered by those probes.
- Classified four fields as API-wrapper inputs with source-backed reasons: the three solver/BAU Settings keys consumed by the Julia HTTP worker and the GHP stored-response UUIDs consumed by Django validation. The draft coverage checker rejects unknown wrapper field IDs or wrapper fields that also appear in the standalone export.
- Independently checked that all 620 live API input IDs are accounted for: 498 standalone rows, 103 transformed inputs, six API-only inputs, and 13 unresolved. Two fresh network-disabled runs using the pinned Julia image produced byte-identical JSON across 124 probes. All 18 contract and pilot regression tests passed.

### Phase 2C: offline URDB, Cambium, and AVERT probes

- Added 12 transformed input links. Eleven exercise the pinned Julia HTTP request and response path with synthetic URDB and Cambium transport responses; the coverage report labels those links `synthetic_http`. The probes verify URDB lookup by label and by utility/rate name, returned metadata replacing supplied metadata, and Cambium request parameters and response units. The AVERT probe verifies the packaged Alaska CO2 series without a transport fixture.
- The pinned URDB utility-name path produced a raw-whitespace URI for an initial multiword fixture, which the pinned URI parser rejected. The passing name lookup uses a space-free utility identifier; multiword URL handling was not changed or claimed verified.
- Two network-disabled pinned runs produced byte-identical JSON across 128 probes. A deliberately mismatched Cambium parameter was rejected rather than being accepted as a zero-series fallback. All 18 contract and pilot regression tests passed.
- The draft now accounts for 498 standalone rows, 115 transformed inputs, six API-only inputs, and one field without either form of Julia evidence (`GHP.ghpghx_inputs`). The remaining field, technical reviews, and release gates are still open.

### Phase 2C: standalone GHP sizing and field-level evidence checkpoint

- Verified `GHP.ghpghx_inputs` by running the real non-hybrid WSHP sizing path through `REopt.Scenario` with the manifest-pinned GhpGhx package. The probe checks the GhpGhx UUID, version, and installed tree and supplies local weather, electric demand, tariff, grid series, and exchanger loads. It verifies the returned thermal profiles, peak size, and ground exchanger capital cost. No external resource request or REopt optimization was needed.
- The Scenario probe uses one-element utility series. An exploratory run confirmed that the pinned Scenario's dictionary converter rejects a scalar renewable fraction before reaching the utility constructor; this is distinct from scalar support at the constructor boundary, and neither runtime was changed.
- Two network-disabled pinned image runs reproduced all three draft JSON files byte for byte across 129 probes. All 18 contract and pilot regression tests passed. The verified inventory now partitions all 620 live API inputs into 498 standalone rows, 116 transformed inputs, and six API-only inputs, with none left in the evidence backlog. This is still a partial reference export: reconcile transformed and wrapper fields into the final contracts, complete discrepancy reviews, and run the release gates before calling Phase 2C complete.

### Phase 2C: integrated draft input contract

- Added `standalone_evidence` to the resolved-input contract and staged the merged draft at `docs/build/julia-constructor-export/resolved_inputs.partial.json`. All 620 fields retain their existing API declarations and effective API rules. The draft carries a standalone Julia rule with verified probe IDs for 498 inputs, transformed probe links for 116 inputs, and an API-only rationale for six inputs. Synthetic HTTP provenance is preserved.
- The contract requires an explicit standalone classification on every `full` resolved row and permits a standalone default only for `default_rule` evidence. The integration step rejects missing, overlapping, and foreign field IDs; it does not mark the draft as full or clear discrepancy reviews.
- Two network-disabled pinned runs reproduced all four staged JSON files byte for byte. Verified that the integration preserves all 620 API rules and rejects a missing field classification. All 22 contract, pilot, and release-coverage regression tests passed. The release snapshots were not generated or published; technical discrepancy reviews and the full release checks remain open.

### Phase 2C: runtime discrepancy review checkpoint

- Staged `docs/build/julia-constructor-export/runtime_review.json` with the nine pending static API/Julia default comparisons and the separately approved commercial Wind comparison. Each static comparison links the verified API handoff observation and Julia constructor probe to the source symbols and exact REopt pin. The report does not imply exhaustive agreement for conditional rules or Scenario paths.
- Replayed the existing pinned Julia and API handoff evidence, reproduced the review report byte for byte, and verified that the release coverage guard rejects the pending decisions. All 23 contract, pilot, and release-coverage regression tests passed. No new runtime or publication approval was recorded.
- On 2026-12-20 Grant Ellwood approved documenting both verified values for all nine pending comparisons and deferred decisions about changing runtime behavior. Recorded the exact probes, values, sources, and pin in `docs/data/runtime_disagreement_reviews.json`. Replayed the review check: the nine new approvals match, the separate Wind approval still applies, and the draft remains blocked at partial scope. This is documentation approval only.

### Phase 2C: full-scope schema staging

- Added the pinned Julia exporter's `full` mode and `make -C docs stage-reference-schemas`. A full Julia schema must list transformed fields, API-wrapper-only fields, and API-only groups. The verifier checks this partition against the live API inventory and pinned probes before integrating it; merely relabeling a partial export is not sufficient. The full resolved schema also requires all exact runtime comparison reviews to match.
- Staged all four full-contract schemas in `docs/build/reference-schemas/`: 620 API inputs, 512 API outputs, 498 standalone default rows plus the input-coverage partition, and 620 integrated input rows. Two fresh network-disabled Julia exports replayed against the existing verified API evidence produced byte-identical staged schemas across 129 Julia probes. Removing one transformed disposition failed before staging. The final contracts revalidated all four files; all 24 focused regression tests passed.
- This is a local schema staging check, not `sync-docs` or the final release determinism test. The next increment must run both exporters fresh, render the full reference fragments, and validate atomic generation, drift, strict HTML, and tracking. No files under the release roots were generated or staged in Git.

### Phase 2C: full reference candidate rendering

- Added `make -C docs stage-reference` to run the full API and Julia exporters and API handoff checks in fresh isolated Compose projects, resolve all input fields, and render the fragments in a copy of the narrative tree. Tables show declaration, effective API, and standalone Julia values separately. The strict Sphinx check verifies all 55 canonical input/output sections and every approved discrepancy row.
- `python -m docs.tools.stage_full_reference --reuse-staged-evidence` passed as a local renderer check. Two fresh `python -m docs.tools.stage_full_reference` runs passed and produced identical bytes for the 59 canonical files (four schemas and 55 fragments). Both fresh candidates built 31 mapped pages without Sphinx warnings and matched the exact canonical path set. All 24 focused regression tests passed.
- The candidate is in `docs/build/reference-candidate/`. No release roots were changed. The remaining work is atomic `sync-docs` with rollback and stale-fragment ownership, the working-tree drift and tracking checks, and strict HTML against the installed reference.

### Phase 2C: atomic reference sync and local release checks

- Added `sync-docs`, `test-docs`, `check-determinism`, and `check-drift` targets. Sync uses fresh exporters and strict candidate HTML, validates the canonical file set, replaces only changed machine-owned files, and retires only stale fragments recorded in the previous manifest. The installer refuses unmanaged collisions or modified generated files and restores earlier changes after a failed write. Git attributes keep published JSON and fragment bytes LF on Windows.
- `python -m docs.tools.sync_docs sync` installed 60 files: four schemas, 55 fragments, and the ownership manifest. `python -m docs.tools.sync_docs determinism` reproduced all 60 byte for byte in two clean stages, and `python -m docs.tools.sync_docs drift` found no differences on another fresh export. `python -m sphinx -W --keep-going -b html docs/source docs/build/html` passed against the installed reference. All 34 documentation regression tests passed, including rollback and stale-fragment ownership.
- `python -m docs.tools.check_tracked` exited 1 as expected: all 60 generated files exist, but none is staged. No Git staging, commit, or publication was performed. The authorized tracking checkpoint and clean-checkout gate remain open.

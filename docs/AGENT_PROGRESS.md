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

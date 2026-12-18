# REopt consolidated documentation — execution plan

**Start here:** Run Phase 0 on `docs_dev`. The integration branch is `master`. No implementation, verification, review, or deployment is marked complete by this plan.

**Goal:** Publish a searchable REopt manual, API reference, and matching offline PDF for each supported release. A reader must be able to tell what REopt does when an input is omitted, which conditions change the result, and where that behavior comes from.

**Architecture:** Keep Sphinx, MyST Markdown, PyData Sphinx Theme, `sphinx-multiversion`, XeLaTeX, and GitHub Pages in `REopt_API/docs/`. Keep Julia developer API docstrings in [REopt.jl's Documenter site](https://natlabrockies.github.io/REopt.jl/dev/). Link to that site rather than copying it. The Web Tool is a separate client; its behavior is not pinned by an API tag.

**First release:** Cover the Web Tool manual, technology assumptions, v3 job input/output reference, authentication, submission, polling, defaults endpoints, Julia quickstart, and existing API contributor guides. Inventory other public endpoints and link to maintained documentation for anything not migrated. A complete OpenAPI specification and interactive explorer are a separate follow-up, not prerequisites for this release. Do not install an OpenAPI extension or reference a nonexistent spec.

## Execution rules

1. Work in the order below. Run shell blocks from the repository root in Bash with `set -euo pipefail`. Activate the docs environment in each new shell after Phase 0. Each phase defines the files and Make targets it must implement **before** running its gate. Commands in later phases are not assumed to exist today.
2. In Phase 0 create `docs/AGENT_PROGRESS.md` from the checklist below. Record each gate, command, result, evidence path, and next action. Record failures and missing prerequisites in `docs/BLOCKERS.md`. Do not record secrets, absolute workstation paths, or unredacted environment dumps.
3. A required failure stops the phase. Diagnose the cause, retry after a change at most three times, then mark `BLOCKED` and report the failing command, concise error, and owner. Never weaken `-W`, remove tests, suppress drift, or replace a missing exporter with a cached success.
4. `PENDING_ENV` applies only to a missing **local** TeX toolchain or an unavailable external link checker. Continue independent preparation, but the equivalent required CI check must pass on the same content before release. A failed build with installed tools is not an environment waiver. Missing Docker, exporter output, source material, or scientific evidence blocks the dependent work.
5. At `REVIEW_REQUIRED`, provide the evidence and stop before the next dependent phase. Only a maintainer or designated subject-matter reviewer can clear it. Record the review reference, scope, decision, date, and reviewed content revision or digest. Invalidate approval when the reviewed material changes. Never invent sign-off.
6. Keep changes phase-sized. Do not switch branches, pull, reset, commit, push, create real tags, publish, edit another repository, or change settings without authorization. If commits are requested, use `docs(phase-<id>): <imperative summary>` and record the resulting SHA in the **next** progress update, not in its own commit. Preserve unrelated changes. Human cutover steps are in Section 6.

| State | Meaning | May advance? |
| --- | --- | --- |
| `PASS` | Required phase checks and applicable reviews passed | Yes |
| `PENDING_ENV` | Only an allowed local check awaits CI | Independent work only; no release |
| `BLOCKED` | Required check, source, or dependency missing or failing | No dependent work |
| `REVIEW_REQUIRED` | Evidence ready for a named human decision | No dependent work |
| `COMPLETE` | All checks and approvals for the stated deliverable recorded | Yes; distinguish implementation from live cutover |

## 0. Confirm the checkout and prerequisites

The following is the baseline observed on `docs_dev`, **not** a permanent version constraint. Recheck it before implementation. If it changes, update the audit and fixtures from the new evidence; do not silently pin old values.

| Fact | Evidence |
| --- | --- |
| Default branch `master`; `v3.25.0` already points to `3e7f1e7a` and contains no Sphinx site | Git refs and `git ls-tree -r v3.25.0 -- docs/`; [release notes](../../CHANGELOG.md#v3250) |
| Julia 1.13.2, registered REopt package 1.1.0 | [Julia image](../../julia_src/Dockerfile), [project UUID](../../julia_src/Project.toml), [manifest](../../julia_src/Manifest.toml) including the package tree hash |
| v3 imports the registered `REopt` package, **not** the local legacy `julia_src/REopt.jl` | [Julia entry point](../../julia_src/http.jl), `import REopt as reoptjl` |
| Django and Tastypie, not Django REST Framework; `/v3/` and `/stable/` are API prefixes | [Dependencies](../../requirements.txt), [root routing](../../reopt_api/urls.py), [job resource](../../reoptjl/api.py), [v3 routes](../../reoptjl/urls.py) |
| 29 input groups and 26 output groups in the job metadata views | [Input and output views](../../reoptjl/views.py), [model field metadata](../../reoptjl/models.py); verify group **names and fields**, not just counts |
| `Scripts/` ignores `docs/scripts/` on case-insensitive checkouts; `docs/` is excluded from the API image | [Git exclusions](../../.gitignore), [Docker exclusions](../../.dockerignore), [Compose mounts](../../docker-compose.yml) |

### Preflight

```bash
set -euo pipefail
test "$(git rev-parse --show-toplevel)" = "$PWD"
test "$(git branch --show-current)" = docs_dev
git status --short --branch
git rev-parse --verify 'master^{commit}'
git merge-base master HEAD
git tag --list 'v*' --sort=-v:refname | python3.12 -c 'import sys; print(sys.stdin.read().splitlines()[:5])'
git ls-tree -r --name-only v3.25.0 -- docs/
python3.12 - <<'PY'
from pathlib import Path
import subprocess, sys, tomllib
assert sys.version_info[:2] == (3, 12)
base = Path('julia_src')
manifest = tomllib.loads((base / 'Manifest.toml').read_text())
project = tomllib.loads((base / 'Project.toml').read_text())
package, = manifest['deps']['REopt']
assert package['uuid'] == project['deps']['REopt']
print(manifest['julia_version'], package['version'], package['git-tree-sha1'])
for name in ('export_api_schema.py', 'export_reopt_jl_schema.jl', 'generate_doc_tables.py'):
    path = Path('docs/tools') / name
    assert subprocess.run(['git', 'check-ignore', '--no-index', '-q', '--', str(path)]).returncode == 1, path
PY
```

If the intended branch or refs are missing, stop and resolve the checkout with the maintainer. Do not branch from `master` and lose the plan. Inspect any existing work before writing. Check for Docker Engine with Compose v2, GNU Make, Git, and optional `latexmk` and `xelatex`. Record the results now; Docker is required from Phase 2B.

Add `/.venv-docs/` and `/docs/migration_raw/` to `.gitignore` if not already covered. `build/` already covers `docs/build/`. Use `docs/tools/` for all scripts. Keep raw downloads, build products, and local environments out of Git and the application image. Do not broaden the application Docker context to expose docs tools.

Create `docs/MIGRATION_NOTES.md` with the verified refs, package versions, tree hash, code paths and symbols, source owners, external access requirements, and existing manual/Wiki links. Create the progress and blocker files. Reuse a compatible environment; never remove an existing one to resolve a version mismatch.

### Gate 0

```bash
if [ ! -e .venv-docs ]; then python3.12 -m venv .venv-docs; fi
source .venv-docs/bin/activate
python -c 'import sys; assert sys.version_info[:2] == (3, 12) and sys.prefix != sys.base_prefix'
test -s docs/MIGRATION_NOTES.md
test -s docs/AGENT_PROGRESS.md
test -f docs/BLOCKERS.md
git check-ignore -q .venv-docs/pyvenv.cfg
git check-ignore -q docs/build/html/index.html
git check-ignore -q docs/migration_raw/example.pdf
```

## 1. Build a warning-free documentation scaffold

Create this layout incrementally. Empty directories need no placeholder commits. Only `docs/source/` is a Sphinx source tree. At the end of this phase all five chapters have real H1 index pages linked from the root.

```text
docs/
  Makefile                         # public command interface
  requirements.in, requirements.txt # direct dependencies and tested lock
  tools/                           # exporters, generator, checks, packaging
  tests/                           # permanent tests and small synthetic fixtures
  data/                            # reviewed contracts, mappings, rules, inventory
  schemas/                         # machine-owned JSON snapshots
  source/
    conf.py, index.md
    _static/images/, _templates/
    _generated/defaults/, _generated/outputs/
    includes/, archive/
    user-guide/, technologies/, api-reference/, julia-package/, developer-guide/
  build/                           # ignored, disposable outputs only
  migration_raw/                   # ignored, never published
```

### Build and authoring contract

- Put `Sphinx>=7.4,<9`, `myst-parser`, `pydata-sphinx-theme`, `sphinx-copybutton`, `sphinx-design`, `sphinx-multiversion`, and `jsonschema` in `docs/requirements.in`. Resolve a compatible set on Python 3.12, pin direct and transitive versions in `docs/requirements.txt`, record the lock regeneration command, and test a fresh install on Linux. Do not add Django, Julia, or one-time PDF extraction tools to the reader build.
- Use `myst_parser`, `sphinx_copybutton`, `sphinx_design`, `sphinx.ext.mathjax`, and `sphinx_multiversion`. Enable `colon_fence`, `dollarmath`, `amsmath`, `deflist`, `fieldlist`, `substitution`, and `tasklist`. Configure `source_suffix`, `_templates`, `_static`, and `exclude_patterns = ['includes/**', '_generated/**', 'archive/**', 'Thumbs.db', '.DS_Store']`. Excluded fragments must still render through MyST includes; test this explicitly.
- Use the PyData theme with section navigation, responsive tables, light/dark mode, repository and Julia reference links, and edit links targeting `NatLabRockies/REopt_API`, `master`, `docs/source`. Disable misleading edit links on release snapshots. Add `_templates/versioning.html` to the primary sidebar. Guard multiversion-only template variables. Do not display a PDF button unless that build will contain the file. Use `pathto('_static/reopt-user-manual.pdf', 1)` for nested pages. Phase 5B defines version selection.
- Set `latex_engine = 'xelatex'` and `latex_documents = [('index', 'reopt-user-manual.tex', 'REopt User Manual and API Reference', 'National Laboratory of the Rockies', 'manual')]`. Use letter paper. Keep the same chapter order and labels for HTML and PDF.
- Chapter directories use kebab-case; topic files and image basenames use snake_case. One H1 per topic; no skipped levels or headings deeper than H3. Reusable `includes/snip_<topic>.md` fragments contain no H1 or explicit targets. Use meaningful image alt text. Use spaces except for Make recipe tabs.
- Provide `make -C docs help`, `clean`, `html`, `linkcheck`, and `latexpdf`. `clean` removes only `docs/build/`. Use the active environment's `python -m sphinx` with `-W --keep-going` for HTML and LaTeX, e.g. `python -m sphinx -W --keep-going -b html source build/html` from `docs/`. Use `python -m sphinx -M latexpdf source build -W --keep-going` for the PDF. `linkcheck` must propagate failures. The ordinary HTML/PDF builds read committed snapshots and **never** start application services or regenerate schemas.

### Gate 1

```bash
python -m pip install -r docs/requirements.txt
python -m pip check
sphinx-multiversion --help >/dev/null
make -C docs clean
make -C docs html
for page in index user-guide/index technologies/index api-reference/index julia-package/index developer-guide/index; do
  test -s "docs/build/html/$page.html"
done
```

Verify a nested page links back to the root, an included test fragment renders without an orphan warning, and the plain local build contains neither a broken switcher nor a dead PDF link. Keep a regression test for these behaviors.

## 2A. Define how defaults are represented

**Do this before building exporters.** The question is not just “What is the declared field default?” It is “What happens for this client and scenario when this value is omitted or supplied?”

| Layer | Owned files | Responsibility |
| --- | --- | --- |
| Source evidence | Application code, pinned package, `docs/data/` | Machine-readable contracts, public group-to-page map, named scenario fixtures, reviewed conditions and references for logic that cannot be reflected |
| Generated reference | `docs/schemas/`, `docs/source/_generated/` | Exported facts, resolved behavior, and MyST fragments. Never hand-edit these paths. |
| Narrative | Five chapters, images, `includes/` | Reviewed explanations, equations, examples, and links to the generated reference |

### Schema and resolution rules

1. Define versioned JSON Schemas under `docs/data/contracts/` for `reopt_api_inputs.json`, `reopt_api_outputs.json`, `reopt_jl_schema.json`, and `resolved_inputs.json`. Generated instances live in `docs/schemas/`. Store `schema_version`, API major, relevant package version/tree hash, scope, and groups keyed by public name. No changing timestamps, machine paths, or checkout SHA in regenerated content. The site version comes from the build ref, not from guessing the next release.
2. Each input field has a stable `<group>.<field>` identity, API type and shape, description, units or explicit unit status, bounds, choices, null/omission semantics, required conditions, and provenance. Preserve alternative input sets (`possible_sets`) as group constraints, not fields. Record cross-field rules, whether explicit values survive validation, and the source symbol or package function for each rule. Output rows describe returned values, not input defaults.
3. Represent omission behavior with a tagged `default` object. `static` requires a typed `value`; `conditional` requires ordered, tested cases and a defined fallback or exhaustive coverage; `lookup` requires a table/function reference and keys; `calculated` requires dependencies and the implementing function; `required` means omission is invalid in the stated context; `none` means no value is assigned. Unresolved evidence is an error for the scoped export, **not** `none`, `0`, `null`, or a guessed number. Preserve zero, `false`, and empty collections distinctly.
4. Keep the **declaration**, **effective API behavior**, **standalone Julia behavior**, and any **verified Web Tool prefill** separate. Reproduce the actual order: submitted values and Django field defaults → `clean_fields()` → model `clean()` → `InputValidator.cross_clean()` → `validated_input_dict` filtering → Julia defaults for what it receives. Document forced overrides even for supplied values. A client prefill is a submitted value, not an API default. An absent API value is not proof of a missing Julia default. Never merge records with a blind dictionary update or expose Julia-only fields as accepted API inputs.
5. Store reviewed mappings and non-reflectable rules in `docs/data/`, with source symbols, dependencies, and probe IDs. Prefer running existing functions over duplicating formulas. If only examples are verifiable, display them as examples beside the rule, not universal defaults. Require a review for disagreements, missing units affecting meaning, or a new unmapped rule. Do not infer client behavior from model fields alone.

Example **resolved default fragment** for omitted `Generator.installed_cost_per_kw`, in dollars per kW. These are baseline test expectations from [the validator](../../reoptjl/validators.py), not constants to hard-code in the renderer.

```json
{
  "kind": "conditional",
  "cases": [
    {"when": {"Settings.off_grid_flag": true}, "value": 880.0},
    {"when": {"Settings.off_grid_flag": false, "Generator.only_runs_during_grid_outage": true}, "value": 650.0},
    {"when": {"Settings.off_grid_flag": false, "Generator.only_runs_during_grid_outage": false}, "value": 800.0}
  ],
  "source": {"layer": "api", "file": "reoptjl/validators.py", "symbol": "InputValidator.cross_clean"}
}
```

### Gate 2A

Implement `make -C docs test-contract` with permanent positive and negative tests in `docs/tests/`. Exercise all six kinds, conditional coverage, missing provenance, duplicate IDs, an output record, unknown kinds, contradictory sources, `0` versus `false` versus omitted, and malformed or empty schemas. The target must fail on zero discovered tests. Record the proposed contract and unresolved modeling questions for the pilot review.

## 2B. Prove the pipeline on four technologies

**Do not widen the scope or migrate the manual yet.** Build the real exporters, resolver, and renderer against the pilot. Use a separate staging tree at `docs/build/pilot/`; pilot output must never prune or overwrite the full reference.

### Reproducible export environment

Implement `docs/compose.yaml`, docs-specific image recipes, and a small runner in `docs/tools/`. Use the same runner locally and in CI. Do not start the application's default Compose stack or depend on developers' running containers.

- `make -C docs bootstrap-export` checks Docker/Compose, reads `julia_src/Manifest.toml`, and builds the two export images. Keep separate, pinned Python exporter requirements in `docs/requirements-export.txt`, using the API dependency versions where shared. Build the Python 3.12 image with `docs/` as its context so `.dockerignore` at the repo root cannot exclude the tools. Include Django, a PostgreSQL driver, django-picklefield, NumPy, pandas, pyproj, requests, rollbar, XlsxWriter, and the imports required by the selected views. Smoke-test the imports in the image and run `pip check`.
- Run Python from `/repo` with `PYTHONPATH=/repo`. Mount the needed application packages (`reoptjl`, `ghpghx`, `reo`), fixtures, and `docs/{tools,data,tests}` read-only at matching paths. Configure isolated Django settings, installed model apps, and `django.setup()` before importing models or views. Do not load deployment settings, user `.env` files, or production credentials. Use a disposable PostgreSQL 18 service on an internal network with no published ports for validator probes: `InputValidator.__init__` calls `APIMeta.save()`. Initialize only a fresh test database, create the required tables with Django's test setup or schema editor, and roll back each case. Never point probes at an existing database or mock the validation rules.
- Build the Julia image from `julia:<manifest julia_version>` with `julia_src/` as context and a docs-specific Dockerfile. Copy **only** `Project.toml` and `Manifest.toml` to `/opt/julia_src`. Set `XPRESS_JL_SKIP_LIB_CHECK=True`; run `julia --project=/opt/julia_src -e 'import Pkg; Pkg.instantiate(); import REopt'`. Do not update the manifest, start `http.jl`, or load the legacy module. Check the actual runtime version, REopt UUID, package version, and tree hash against the checkout; a mismatch fails the export. Mount docs tools, data, and fixtures read-only at `/repo/docs/` subpaths.
- Give each run an isolated Compose project name and unique, empty host staging directory under `docs/build/`. Mount only that output directory writable at `/out` for exporters. Use `docker compose --env-file /dev/null -p <run-id> -f docs/compose.yaml` from the root, `up -d --wait` for the healthy test DB, and `run --rm` for exporters. Always tear down **only this run's** disposable services and volumes in a `finally` block. Dependency installation may need network access; probes must work without live API requests, API keys, commercial solvers, or external datasets.

### Required tools and data flow

| Tool | Contract |
| --- | --- |
| `docs/tools/export_api_schema.py` | Run inside the Python image with `--scope pilot\|full --out /out`. Call the `help`/`inputs` and `outputs` builders in `reoptjl/views.py` in-process. Require successful, nonempty responses. Inspect Django `_meta` and `BaseModel.info_dict` for types, choices, bounds, and declared defaults. Reconcile view keys with model fields and validator inputs; report exclusions explicitly. Run API probes in production validation order as in `reoptjl/api.py`. |
| `docs/tools/export_reopt_jl_schema.jl` | Run `julia --project=/opt/julia_src /repo/docs/tools/export_reopt_jl_schema.jl --scope <scope> --out /out`. Import the registered `REopt` package. Inspect mapped public inputs and call the same default helpers used by `julia_src/http.jl`. Field types alone do not reveal constructor defaults. Emit source identity, dependencies, and scenario evidence; do not serialize internal optimization state. |
| `docs/tools/generate_doc_tables.py` | Run with the docs Python environment and explicit input/output roots. Use `DOCS = Path(__file__).resolve().parents[1]` and `REPO = DOCS.parent`. Validate **all** inputs and resolve sources before writing. Emit deterministic `resolved_inputs.json` and MyST fragments. Escape Markdown, math delimiters, pipes, backticks, multiline text, and accidental directives. Keep long rules legible with short table summaries and labeled detail beneath. |

Build `make -C docs pilot` to execute both exporters, resolve and validate the scoped data, stage four topic pages against a copy of the scaffold, add them to its toctree, and build strict HTML. Produce a review report with field coverage, inputs, expected/observed values, evidence, conflicts, and rendered-page paths. The report is not itself the expected test data.

### Pilot acceptance matrix

| Topic | Mandatory checks | Existing evidence to reuse |
| --- | --- | --- |
| PV | Single and named multiple arrays; fixed and tracking tilt (20° vs 0° in the existing cases); grid/off-grid reserve and forced overrides; sizing-dependent cost | [Validator tests](../../reoptjl/test/test_validator.py), `REopt.get_pv_cost_params` |
| ElectricStorage | Explicit and inferred size classes; at least two load profiles; explicit cost override; no universal installed-cost number | [Cost endpoint cases](../../reoptjl/test/test_http_endpoints.py), [returned-input examples](../../reoptjl/test/test_job_endpoint.py), `REopt.get_electric_storage_cost_params` |
| Generator | All three omitted-cost cases above, a supplied valid cost, and off-grid replacement behavior | [Validator](../../reoptjl/validators.py), [off-grid fixture](../../reoptjl/test/posts/off_grid_validations.json) |
| CHP | Prime mover/size selection, single and dual fuel, implicit fuel 2 type, required fuel 2 price, and invalid switch/limit combinations | [CHPInputs.clean](../../reoptjl/models.py), [CHP endpoint cases](../../reoptjl/test/test_http_endpoints.py), `REopt.get_chp_defaults_prime_mover_size_class` |

Use small local fixtures derived from the cases, not network-dependent end-to-end jobs. Compare the generated representation and rendered text to independently asserted runtime behavior, including a negative case for each topic. Document units and numerical tolerances. Do not refresh expected values automatically after failures.

### Gate 2B — stop for technical review

```bash
docker info >/dev/null
docker compose version
make -C docs bootstrap-export
make -C docs pilot
make -C docs test-pilot
test -s docs/build/pilot/report.md
test -s docs/build/pilot/html/index.html
```

**`REVIEW_REQUIRED`:** a REopt model/API maintainer reviews the four pages and the comparison report. Accept only if conditions, overrides, sources, and displayed units agree with behavior, with zero unexplained differences. Record approval or corrections before 2C. If reflection is insufficient, add a reviewed rule with a runtime probe; never guess or downgrade the check.

## 2C. Expand to all v3 job metadata and enforce drift checks

1. Create `docs/data/topics.json` mapping public group IDs to category, stable slug, page, anchor, model, and optional Julia alias. Discover keys from the builders and check set equality against the mapping. `Meta`, `Settings`, `Financial`, `Site`, loads, tariffs, and utilities belong in the API input reference with links from user guides, not in the equipment list. Use the actual `ExistingChiller` name. Keep output groups separate, including output-only keys such as `Messages` and `HeatingLoad`.
2. Run `make -C docs inventory-inputs` to report additions, removals, and mismatches under `docs/build/`. Account for all baseline groups and fields; changes require an explicit mapping or reviewed exclusion with rationale. Include Wind's size-class lookup and Financial's Julia-derived values in the expanded tests. Capture route coverage for the documented subset from `reopt_api/urls.py`, `reoptjl/urls.py`, and included apps. Do not imply the job views describe all REST endpoints.
3. `make -C docs scaffold-topics` creates only **missing**, mapped narrative stubs, with `<!-- TODO: HUMAN_PROSE_REQUIRED -->`, H1, a stable target, and the correct include. Register them in the chapter toctree immediately, before any strict build. Preserve existing prose and order. On an unmapped group, fail with a suggested mapping rather than silently assigning a technology. `sync-docs` and CI never write narrative. A removed group requires a reviewed archive/redirect decision; never delete prose automatically.
4. `make -C docs sync-docs` always runs **both** full exporters, validates version, scope, schema, field coverage, source references, topic mappings, and nonempty output, then renders in an empty staging directory. Use UTF-8, LF, one final newline, stable JSON key ordering and indentation, sorted groups/fields, and deterministic ordering of cases where semantically valid. Reject nonfinite numbers, duplicates, path traversal, slug collisions, missing files, and partial exports. No fallback to `{}` or previous snapshots.
5. Only after successful staging, replace changed machine-owned files and remove stale **generated** fragments listed by the previous successful manifest. Use temporary files plus atomic replacement and rollback on failure. Restrict all writes to the two generated roots. Keep canonical relative file lists and SHA-256 hashes for comparisons. Never prune on partial or pilot runs.
6. Render `docs/source/_generated/defaults/<slug>.md` and `docs/source/_generated/outputs/<slug>.md` as include-only MyST fragments, with provenance and separate API/Julia notes when they differ. Use compact tables and detail blocks rather than a wide grid of paragraphs. Place each reference at one canonical label; link to it from other pages.

Example for `docs/source/technologies/electric_storage.md`:

````markdown
# Electric storage

(tech-electric-storage-defaults)=
## Inputs and default values

```{include} ../_generated/defaults/electric_storage.md
```
````

### Gate 2C

```bash
make -C docs inventory-inputs
# Complete and review the group mapping before scaffolding.
make -C docs scaffold-topics
make -C docs sync-docs
make -C docs test-docs
make -C docs check-determinism
make -C docs check-drift
make -C docs html
```

- `test-docs` includes contract, pilot, and generator regression tests. In **temporary fixtures only**, change a default and assert the specific rendered row changes; add a `TestTech` and check missing mapping, stub creation, navigation, and idempotence; remove it and verify only its generated output is retired. Simulate a failed exporter, malformed/empty schema, and a changed Julia pin. Assert previous outputs and prose remain byte-identical on failure.
- `check-determinism` runs the complete pipeline twice into independent empty trees and compares sorted relative paths and file bytes. `check-drift` regenerates into a third clean tree and compares it to the working snapshots, including additions, deletions, and untracked files. Neither target writes the working tree. A plain `git diff` is not sufficient.
- Implement `check-tracked` for CI and the authorized staging/commit checkpoint: verify `git ls-files --error-unmatch` for the three tools and all expected snapshot paths, and reject ignored/untracked generated files. In a clean checkout additionally require `test -z "$(git status --porcelain=v1 --untracked-files=all -- docs/schemas docs/source/_generated)"`. Do not require the executor to commit to run local generation tests.

## 3A. Inventory the manual, Wiki, and existing links

Create `docs/data/migration_inventory.csv` **before** replacing content. Record a stable item ID, source URL/revision or PDF SHA-256, page range or section, item type, target page/anchor, disposition, owner, review status, evidence, and reason for any exclusion. Identify the reference snapshot and record changes if an upstream source changes mid-migration.

| Source | Required coverage |
| --- | --- |
| [Web Tool manual](https://reopt.nlr.gov/tool/reopt-user-manual.pdf) or an approved local copy | Every chapter, equation, figure, units note, table, footnote, citation, and appendix |
| [API Wiki](https://github.com/NatLabRockies/REopt_API/wiki) | All pages, especially installation, development, and testing linked from [README](../../README.md) and [CONTRIBUTING](../../CONTRIBUTING.md) |
| [Developer Network](https://developer.nlr.gov/docs/energy-optimization/reopt/) | Authentication, production URL, limits, job workflow, errors, defaults endpoints, and authoritative links for other services |
| [REopt.jl developer docs](https://natlabrockies.github.io/REopt.jl/dev/) | Quickstart, supported solver guidance, and version-appropriate links; flag moving `dev` links as such |

Obtain authorized snapshots or request copies. Store raw material in separate new directories under ignored `docs/migration_raw/`; do not execute downloaded code. If useful, extract with `pymupdf4llm` in a separate disposable environment, using `python -I` and a trusted script outside the download directory. Record the extractor version. Never commit raw PDFs, unverified HTML, secrets, or material without redistribution permission. Preserve source evidence until acceptance.

### Gate 3A

Implement `make -C docs check-inventory` to reject duplicate IDs, unexplained gaps in source coverage, missing targets/dispositions, and exclusions without rationale. Compare the inventory with the original table of contents, page ranges, Wiki page list, and repository links. A missing source is a blocker, not evidence of an empty source. Have the documentation owner confirm the coverage and exclusions before migration.

## 3B. Migrate and review the content

| Destination | Required work |
| --- | --- |
| `user-guide/` | Getting started, Web Tool workflow, assumptions, resilience, emissions, and financial interpretation. Identify Web Tool-specific behavior and its evidence. |
| `technologies/` | Conceptual modeling, equations, units, constraints, citations, diagrams, and the generated reference. Retain each old table until its replacement has been reconciled row by row or the differences approved. |
| `api-reference/` | Authentication, rate limits, `POST /v3/job/`, `GET /v3/job/{run_uuid}/results`, polling/terminal states, errors, `/v3/help`, `/v3/job/inputs`, `/v3/job/outputs`, and scoped defaults routes. Explain `/stable/` as an API alias, not the docs URL. Use sanitized examples and placeholders, never real keys. |
| `julia-package/` | Installation and solver quickstart; link to maintained Julia reference pages. Distinguish standalone Julia from Web Tool and REST behavior. |
| `developer-guide/` | Preserve Wiki instructions for setup, running, testing, and contributing. Update repository entry points only when their replacement destinations exist. |

- Convert equations to MyST math, check signs, indices, superscripts, symbols, and units against the original. Check captions, references, and visual legibility. Reuse `includes/snip_*.md` for shared explanations. Use descriptive `_static/images/` filenames.
- Register each topic in its chapter. Preserve explicit IDs such as `(tech-electric-storage-defaults)=` and record old-to-new links. Web Tool deep links must include the Pages project and version prefix, e.g. `/REopt_API/stable/technologies/electric_storage.html#tech-electric-storage-defaults` once stable exists.
- Clear prose markers only after meaningful text is written. Implement `check-content` to verify inventory destinations and anchors, internal links, topic coverage, heading and snippet rules, and absence of unfinished stubs in the release candidate. Keep the manual and Wiki live.

### Gate 3B — stop for content review

```bash
make -C docs html
make -C docs check-inventory
make -C docs check-content
make -C docs linkcheck
```

Inspect `docs/build/linkcheck/output.txt`. Fix broken links. Record only narrowly scoped, verified, temporary exceptions for blocked external sites, with reason, owner, and recheck date; never ignore a whole domain to hide errors.

**`REVIEW_REQUIRED`:** model reviewers check equations, assumptions, units, defaults, and reconciled tables. Web Tool/API owners check workflows and examples. A documentation owner verifies Wiki coverage and every inventory disposition. Record references to approvals and resolved differences. Do not dispose of raw evidence or retire any old source at this gate.

## 4. Produce and inspect the offline manual

Use the same source and snapshots as HTML. Install `latexmk`, `texlive-xetex`, `texlive-latex-extra`, `texlive-fonts-recommended`, and the additional language/font packages required by the tested build in CI. Record the working package list. Do not change the host system without permission.

Use `::::{only} html` and `::::{only} latex` with matching four-colon closing fences for builder-specific content. Give HTML-only widgets an informative print alternative. Do not nest equal-length backtick fences or hide substantive content from the PDF. Split wide tables, wrap identifiers, and use multi-page tables where appropriate. CSS is not a LaTeX fix.

### Gate 4

```bash
make -C docs latexpdf
test -s docs/build/latex/reopt-user-manual.pdf
make -C docs preview
make -C docs check-pdf
```

`preview` builds HTML with the download enabled and copies the matching PDF to `docs/build/html/_static/reopt-user-manual.pdf`. `check-pdf` validates the PDF signature, nonzero page count, expected chapters, matching copied bytes, nested download links, missing glyphs, and unresolved references. Inspect the LaTeX log for overflow and visually check the longest tables, pilot pages, equations, figures, and page breaks. Record the sample pages and corrections. Require this inspection on the CI artifact if local TeX was unavailable. Never commit compiled PDFs.

## 5A. Enforce validation on pull requests

Create `.github/workflows/docs-pr-check.yml` for **all** `pull_request` events targeting `master` that normally trigger PR validation, including new commits (`synchronize`). Use no `paths` filter: a Julia manifest change, validator, routing change, docs tool, or dependency update must not bypass the gate. Include `workflow_dispatch` for repeatable validation. Use read-only contents permissions, Python 3.12, the docs lock, Docker Compose v2, and no production secrets. Never use `pull_request_target` to execute untrusted changes.

Run the following on a clean checkout. Share the validation commands with the release build rather than maintaining two implementations.

```bash
python -m pip install -r docs/requirements.txt
python -m pip check
make -C docs bootstrap-export
make -C docs test-docs
make -C docs check-determinism
make -C docs check-drift
make -C docs check-tracked
make -C docs html
make -C docs check-inventory
make -C docs check-content
make -C docs preview
make -C docs check-pdf
test -z "$(git status --porcelain=v1 --untracked-files=all)"
```

Allow draft prose markers only in explicitly designated development checks, with file-level warnings. Unmapped fields, broken navigation, and stale output always fail. The merge/release gate must reject remaining `HUMAN_PROSE_REQUIRED` markers, unresolved evidence, or missing required review records. Run external link checks separately on the release candidate and on a schedule so third-party outages do not mask deterministic failures. Upload diagnostics and preview files for review, never raw migration data.

### Gate 5A

Run `actionlint` on the workflow, not just a YAML parser. Exercise the actual validation commands in a clean checkout or CI. Prove failures for an untracked new table, deleted snapshot, changed validator expectation, Julia-only pin mismatch, broken page, and release stub using isolated fixtures. Require a passing clean run. If hosted CI cannot run yet, record the exact remaining CI check; do not claim a successful hosted run.

## 5B. Build and test versioned Pages artifacts without publishing

Create `docs/tools/build_site.py`, `docs/tools/check_site.py`, and `.github/workflows/docs-deploy.yml`. Keep packaging separate from deployment. A dry run must build the exact directory that Pages would receive without upload or publication.

### Ref selection and packaging

1. Fetch full history and tags (`fetch-depth: 0` in Actions). Resolve `origin/master` to a SHA even on detached tag checkouts. In an isolated temporary build repository create a local `master` ref and only the eligible tag refs. Never change the contributor's branches, tags, or worktree. Record ref → commit → Julia version/tree hash in a build manifest.
2. Eligible releases are stable SemVer tags `vMAJOR.MINOR.PATCH` reachable from `master` and containing this Sphinx site, its committed snapshots, and build configuration. Discover the first documentation-bearing tag by content, not by today's latest tag. Exclude prereleases and all pre-Sphinx tags, including `v3.25.0`. Once a release is eligible, a failed or incomplete build must stop publication, not silently drop it. Select the highest **numeric** version from successful eligible builds; never use lexical sorting or the newest arbitrary Git tag.
3. Set `smv_branch_whitelist = r'^master$'`, `smv_tag_whitelist = r'^v[0-9]+\.[0-9]+\.[0-9]+$'`, `smv_remote_whitelist = r'(?!)'`, `smv_released_pattern = r'^refs/tags/v.*$'`, and `smv_outputdir_format = '{ref.name}'` in `conf.py`. Run `sphinx-multiversion docs/source <staging-site>` against the prepared local refs with warnings treated as errors. Verify its output directories match the manifest. Render a switcher with `master` labeled development and released tags sorted numerically. Verify cross-version links on nested pages, with an index fallback when a topic did not yet exist.
4. Build the PDF for **each manifest SHA**, not by interpreting arbitrary output directory names as Git refs. Use a temporary detached checkout/archive of that SHA, its snapshots, and the tested build toolchain. No exports from today's branch into historical releases. Copy the PDF into `<ref>/_static/reopt-user-manual.pdf`. Enable the download widget for packaged builds. Clean up only workspaces created by the builder, including on failure. Do not publish if an older release no longer builds; resolve compatibility first.
5. Copy the complete latest release tree to `stable/` as real files, not symlinks. Check that copied links remain valid and the stable PDF has the same digest as the selected tag. Write a relative root redirect to `./stable/index.html` and `.nojekyll`. **Before the first eligible tag**, build only `master/`, point the root to `./master/index.html`, and do not create `stable/` or redirect the legacy manual. Do not silently fall back to development after a release has been published.
6. Publish only the staged site root, never `docs/build/` wholesale. Exclude doctrees, test reports, temporary repositories, and source snapshots not intended for the public site. Use project-relative links under `/REopt_API/`.

Expected artifact after the first release:

```text
docs/build/site/
  index.html
  .nojekyll
  master/index.html
  master/_static/reopt-user-manual.pdf
  <release-tag>/index.html
  <release-tag>/_static/reopt-user-manual.pdf
  stable/index.html
  stable/_static/reopt-user-manual.pdf
```

### Deployment controls

- Trigger the build on pushes to `master`, release-shaped tags, and manual dispatch. Verify tag eligibility and ancestry before deployment. Use one Pages concurrency group. A manual dry run is the default; feature refs and PRs never deploy.
- Give build jobs only `contents: read`. Require successful validation, link checks, review evidence, and site smoke tests before the deployment job. Use `actions/upload-pages-artifact` for the tested site and `actions/deploy-pages` in the protected `github-pages` environment with `pages: write` and `id-token: write` only there. Pin reviewed action versions. Keep deployment disabled until a maintainer enables `DOCS_PAGES_ENABLED` and approves cutover.
- Do not replace a working site if a new release fails. Preserve the last good artifact/commit and instructions for an authorized redeploy. Hosting settings, tag creation, and redirects remain human responsibilities.

### Gate 5B

```bash
actionlint .github/workflows/docs-pr-check.yml .github/workflows/docs-deploy.yml
make -C docs test-versions
make -C docs site-dry-run
make -C docs check-site
```

Use a throwaway Git fixture containing the candidate docs for dry runs **before merge**. Test no eligible release, one eligible release, and two distinct releases spanning a numeric boundary (`v3.9.0` vs `v3.10.0`), a pre-Sphinx tag, a prerelease, detached checkout, and a failed PDF. Fixture refs must never enter the real repository. Assert the correct HTML and PDF per ref, the actual redirect destination, stable copy, switcher, project-prefixed nested anchors, and no broken local links. Include `test-versions` and the dry-run smoke test in PR CI. Demonstrate that a failed build cannot reach the deploy job. YAML validity alone does not pass this gate.

## 6. Verify the handoff and prepare human cutover

Create `docs/CONTRIBUTING_DOCS.md` with setup, lock updates, target descriptions, adding a technology or rule and its probes, reviewing changed defaults, archiving a topic with redirects, link exceptions, and troubleshooting. Add links from `README.md` and `CONTRIBUTING.md` to the replacement contributor content. Create `docs/HUMAN_HANDOFF.md` with review records, remaining blockers, the checklist below, the stable URLs, and rollback instructions.

### Final implementation gate

From a clean checkout of the authorized candidate, install the locked requirements in Python 3.12 and run:

```bash
set -euo pipefail
make -C docs clean
make -C docs bootstrap-export
make -C docs sync-docs
make -C docs test-docs
make -C docs check-determinism
make -C docs check-drift
make -C docs check-tracked
make -C docs html
make -C docs check-inventory
make -C docs check-content
make -C docs linkcheck
make -C docs preview
make -C docs check-pdf
make -C docs test-versions
make -C docs site-dry-run
make -C docs check-site
test -s docs/CONTRIBUTING_DOCS.md
test -s docs/HUMAN_HANDOFF.md
test -z "$(git status --porcelain=v1 --untracked-files=all)"
```

Record the candidate SHA, package versions, test summaries, reviewer references, and preview artifact location. Require zero unresolved `BLOCKED`, `REVIEW_REQUIRED`, or `PENDING_ENV` items before release. If authorization to commit or run CI is outstanding, report local results separately and leave the clean-checkout/hosted gate open. Do not mark a site live based on local output.

### Human-only checklist

- [ ] Confirm technical and content review, PDF inspection, public redistribution permissions, CI results, and rollback owner. Merge the reviewed `docs_dev` work into `master` through the normal PR process.
- [ ] Enable GitHub Pages with GitHub Actions, configure environment approvals and required checks, and enable `DOCS_PAGES_ENABLED` only when ready. Verify the development preview before releasing.
- [ ] Create the **next maintainer-approved, unused** stable API release tag on a commit containing the validated documentation. Never reuse or move `v3.25.0`. Verify the tagged build, `master/`, `stable/`, and the root redirect on the live site.
- [ ] Open `/REopt_API/stable/technologies/electric_storage.html#tech-electric-storage-defaults` and download `/REopt_API/stable/_static/reopt-user-manual.pdf`. Compare the live PDF digest with the tagged artifact. Verify the version switcher and an older tag where available.
- [ ] Coordinate Web Tool links and a Julia docs cross-link with their owners. Only after live verification, redirect `https://reopt.nlr.gov/tool/reopt-user-manual.pdf` to `https://natlabrockies.github.io/REopt_API/stable/_static/reopt-user-manual.pdf`. Start with a reversible redirect and keep the old PDF available for rollback.
- [ ] Confirm old Wiki links and developer instructions have replacements before posting a migration notice or locking the Wiki. Retain source snapshots according to the approved retention policy; remove only identified temporary extraction files after acceptance.
- [ ] If validation fails after cutover, restore the previous redirect/Wiki notice and redeploy the last known good Pages artifact. Do not rewrite release tags. Record the incident and repeat the failed checks.

## Progress checklist

Copy this table to `docs/AGENT_PROGRESS.md` in Phase 0. Keep the plan itself as the execution specification.

| Done | Phase | Evidence required |
| --- | --- | --- |
| [ ] | 0 | Repository audit, branch, Python, package pin, ignore checks |
| [ ] | 1 | Clean strict HTML, navigation and include tests, locked dependencies |
| [ ] | 2A | Versioned contracts and positive/negative tests |
| [ ] | 2B | Four-topic pilot report, rendered examples, technical approval |
| [ ] | 2C | Full input/output coverage, both exporters, drift and repeatability tests |
| [ ] | 3A | Source inventory and approved migration scope |
| [ ] | 3B | Migrated chapters, table reconciliation, links, content approval |
| [ ] | 4 | Matching PDF, download checks, visual inspection |
| [ ] | 5A | PR checks, failure fixtures, clean CI run |
| [ ] | 5B | Ref-selection tests and verified Pages artifact without publication |
| [ ] | 6 | Clean candidate build, contributor guide, handoff, no outstanding gates |
| [ ] | Human cutover | Live URL and PDF verification, redirects, Wiki disposition, rollback owner |

## Implementation references

- [REopt API repository](https://github.com/NatLabRockies/REopt_API) and [REopt.jl package](https://github.com/NatLabRockies/REopt.jl)
- [SAM Help](https://natlabrockies.github.io/SAM/doc/index.html) — topic, snippet, and context-link conventions
- [Sphinx documentation](https://www.sphinx-doc.org/en/master/), [MyST directives](https://myst-parser.readthedocs.io/en/latest/syntax/roles-and-directives.html), and [PyData Sphinx Theme](https://pydata-sphinx-theme.readthedocs.io/en/stable/)
- [sphinx-multiversion](https://holzhaus.github.io/sphinx-multiversion/master/) and [GitHub Pages custom workflows](https://docs.github.com/en/pages/getting-started-with-github-pages/using-custom-workflows-with-github-pages)

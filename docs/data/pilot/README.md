# Four-technology pilot: local preflight

The native pilot runs the API and Julia exporters, validates their snapshots and observed values, and builds four staged pages and a comparison report. It does not update the committed reference snapshots or replace the Compose verification or maintainer review.

## Run without Docker

```bash
# Separate Python 3.12 environment for the API probes.
python -m pip install -r docs/requirements-export.txt
python -m pip check
make -C docs test-api-pilot-metadata

# Point to the PostgreSQL 18 executables, not a running database.
REOPT_PILOT_PG_BIN=/path/to/postgresql/bin make -C docs test-api-pilot-validation

# Activate the manifest's Julia version and instantiate the unchanged pins before running.
make -C docs test-julia-pilot
```

For Julia, use `JULIA_PROJECT=/path/to/isolated/project` if the unchanged project and manifest were copied into an isolated environment. The test rejects a different Julia runtime, a different REopt identity, and a modified installed REopt source tree before running cases.

The metadata probe uses Django's dummy backend. The validation probe creates a fresh PostgreSQL 18 cluster bound to `127.0.0.1` with temporary credentials. It verifies the data directory before creating only the `APIMeta` table, runs the same three validation stages as the v3 resource, and rolls back each case. It does not submit jobs or accept a connection string to an existing database. Both targets use their own Django settings and run in separate processes.

## Generate the staged comparison

With the docs environment active, pass the separate API environment's Python executable and make the pinned Julia runtime and PostgreSQL binaries available as above:

```bash
export REOPT_PILOT_PG_BIN=/path/to/postgresql/bin
make -C docs pilot API_PYTHON=/path/to/api-env/bin/python JULIA_PROJECT=/path/to/pinned/project
make -C docs test-pilot
```

The pilot runner uses fresh staging directories. It replaces `docs/build/pilot/` only after both exporters, contract and fixture comparisons, and the warning-free Sphinx build succeed. Review `docs/build/pilot/report.md` and `docs/build/pilot/html/index.html`. The fixture expectations in `api.json` and `julia.json` are independent of observed output. The report lists omitted fields by count and the evidence JSON lists their names. Only selected fields are covered; it is not a full API reference.

## Check and bootstrap the Compose environment

```bash
# Requires the Compose CLI, but not a running Docker engine.
make -C docs check-export-config

# Requires a Linux Docker engine and dependency download access.
make -C docs bootstrap-export
make -C docs pilot-compose
```

The offline check resolves the actual Compose configuration, derives the Julia version from the checked-in manifest, and rejects published ports, external service networks, writable repository binds, and shared exporter output mounts. Bootstrap uses a unique project name and an empty env file instead of the application's `.env`. It builds the pinned API and Julia images, smoke-tests them without starting PostgreSQL, and tears down only its own project. The Docker build contexts include only the API requirements or the Julia project and manifest.

`pilot-compose` uses the bootstrapped images and waits for a new PostgreSQL 18 service on the private project network. The API exporter accepts only the project database service and its per-run secret, checks that the database is fresh, and rolls back every probe. Both exporters write to separate empty staging directories. The runner tears down its containers and database volume before generating and verifying the HTML, even if an exporter fails. It stages the result in `docs/build/pilot-compose/` without replacing the native `docs/build/pilot/` review artifacts. The first live Linux run matched all staged native JSON and Markdown fragments byte for byte. The framework approval is recorded in [AGENT_PROGRESS.md](../../AGENT_PROGRESS.md#phase-2b-review-handoff).

| Topic | Local coverage | Still required for the pilot |
| --- | --- | --- |
| PV | Advertised API metadata; single and named arrays, fixed/tracking tilt, reserve and export overrides, duplicate-name rejection; Julia roof sizing, class-dependent USD/kW costs, and mismatched cost-curve lengths. | Reconcile the public input map with the export and rendered rows. |
| ElectricStorage | Advertised API metadata; omitted, explicit, and invalid costs through API validation; Julia small and large loads, explicit class and costs, and out-of-range class handling. | Compare the sizing-dependent Julia defaults with the forwarded API inputs and staged docs. |
| Generator | Advertised API bounds; three omitted-cost cases, explicit zero, off-grid replacement, and invalid costs through API validation; matching standalone Julia cost and replacement cases. | Reconcile the unadvertised export flag and review the rendered comparison. |
| CHP | Advertised API metadata; single and dual fuel, implied secondary fuel type, required price, and conflicting modes through API validation; Julia's two prime-mover selection examples. | Compare the Julia defaults with the public input map and staged docs. |

Expected Julia selections come from the repository's [HTTP endpoint tests](../../../reoptjl/test/test_http_endpoints.py) and the pinned package's cost tables and Generator constructor. Assert exact class labels and discrete table values; the CHP heuristic uses the threshold in the existing endpoint test. Do not refresh expected values from observed output. The metadata probe lists modeled fields not advertised by v3; an exporter must reconcile those differences before deciding whether any of them belong in the public reference.

The metadata probe reported `Generator.sells_energy_back_to_grid` as a model field absent from v3 help. `BaseModel.info_dict` skips attributes ending in `id`, which also matches `grid`. The validation probe now confirms that an explicitly submitted `true` survives the grid-connected validation path and appears in `validated_input_dict`. The exporter must retain the distinction between accepted and advertised inputs rather than silently dropping the field or modifying the help endpoint.

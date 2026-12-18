# Documentation blockers

| Gate | State | Command and error | Owner and next action |
| --- | --- | --- | --- |
| Revised Gate 1: fresh Linux install and build | `RESOLVED` | Docker Desktop originally could not connect to the Linux engine and startup timed out. | On 2026-12-18 the engine responded as `linux`. The fresh Linux Python 3.12 dependency install, strict Sphinx build, and scaffold test passed. |
| Phase 2B: live Compose verification | `RESOLVED` | `make -C docs bootstrap-export pilot-compose test-pilot test-contract` passed on the Linux engine on 2026-12-18. | The scoped technical review is still pending; see `docs/AGENT_PROGRESS.md`. |

# Documentation blockers

| Gate | State | Command and error | Owner and next action |
| --- | --- | --- | --- |
| Revised Gate 1: fresh Linux install and build | `BLOCKED` | `docker info --format '{{.OSType}}'` could not connect to the Docker Desktop Linux engine. `docker desktop start --timeout 90` timed out while Desktop was starting. The Windows checks passed, but they do not replace the required Linux run. | A workstation owner or documentation maintainer must provide a working Docker Linux engine or a Linux runner with Python 3.12 and GNU Make. Rerun Gate 1 there before starting Phase 2A. Phase 2B will also require Docker Engine and Compose. |

Retry: `docker desktop start --timeout 120` also timed out. The default local Docker context had no reachable engine either. The blocker remains open.

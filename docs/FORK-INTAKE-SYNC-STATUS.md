# Fork intake + provenance sync status (2026-12-23)

**Live GitHub provenance ingestion:** 353 forks, 353 unique assignments, **353 other-user upstream parents**, 0 missing, 0 unassigned.
Workflow run `51236748190` succeeded; workflow output commit `02dd088` and manifest refresh commit `cb4fc56`.
Provenance manifests now include verified upstream URL/owner, fork head commit SHA, upstream licence and head metadata.

## Directly pushed into project repositories (9/11)

| Project | Forks | Latest manifest/provenance commit |
|---|---:|---|
| Aetherius-OS | 139 | `cb4fc56` (plus workflow output `02dd088`) |
| Genesis | 51 | `6e342d7` |
| Genesis-Model | 44 | `5de3640` |
| Materials-Atlas-Table-Codex---MAT | 20 | `053be8a` |
| Pi-Agent | 13 | `6b6401e` |
| IDE-Workspace | 11 | `c70c008` |
| Agent-Bridge | 8 | `c59a162` |
| hive-mind-rea-template | 6 | `151e7ef` |
| Aetherius_One | 1 | `05981eb` |

Each updated repo has `docs/FORK-INTAKE.md`, `docs/FORK-INTAKE.json` and `docs/UPSTREAM-PROVENANCE.json`.

## Pending direct push (2/11; Contents-write token scope required)

- **Poietek** — 36 forks. Exact hash-verified copies in Aetherius-OS: `docs/project-fork-intake/Poietek/`.
- **Universal-Bridge** — 24 forks. Exact hash-verified copies: `docs/project-fork-intake/Universal-Bridge/`.

GitHub API returned `403 Resource not accessible by personal access token` for writes to these repositories.
Once Contents read/write is granted for these two repositories, copy `FORK-INTAKE.md`, `FORK-INTAKE.json` and `UPSTREAM-PROVENANCE.json` into their `docs/`.

**Scope:** routing + live provenance ingestion only. Upstream source code has **not** been vendored or copied; licence, security, upstream-purpose and tests still gate any code adoption.

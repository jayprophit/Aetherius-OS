# Absorbed legacy repository content into Aetherius-OS

**Date:** 2026-12-23

All 12 legacy repositories listed by the owner for absorption into **Aetherius-OS** now have:
- a safe full source snapshot under `legacy-imports/<repo>/` with `_ABSORPTION.json`,
- a verifiable source commit SHA, licence record and deletion-gate report in `docs/absorbed/<repo>/ABSORPTION-REPORT.md`,
- exclusions for env files, caches, compiled files, private logs/data and credential-shaped content.

| Source repo | Commit | Licence | Files imported | Status |
|---|---|---|---:|---|
| [`Aetherial`](Aetherial/ABSORPTION-REPORT.md) | `bbd40135d8` | GPL-3.0 | 1621 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`Crossplatform---multiplatform`](Crossplatform---multiplatform/ABSORPTION-REPORT.md) | `0c72134a40` | CC0-1.0 | 11 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`Niche_platform`](Niche_platform/ABSORPTION-REPORT.md) | `4c861935fc` | AGPL-3.0 | 271 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`QVA-merged`](QVA-merged/ABSORPTION-REPORT.md) | `8ccee75350` | None | 33 | REFERENCE_ONLY_LICENSE_UNDECIDED |
| [`Quantum-OS`](Quantum-OS/ABSORPTION-REPORT.md) | `52913be1bd` | MIT | 164 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`Veyra`](Veyra/ABSORPTION-REPORT.md) | `a0a7abede0` | MIT | 1749 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`VirtualAssistant`](VirtualAssistant/ABSORPTION-REPORT.md) | `9f4f64f79e` | MIT | 12 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai`](Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai/ABSORPTION-REPORT.md) | `cf20029f24` | AGPL-3.0 | 141 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`aetherial-platform`](aetherial-platform/ABSORPTION-REPORT.md) | `a5cf8945b8` | MIT | 1255 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`aetherion-engine`](aetherion-engine/ABSORPTION-REPORT.md) | `e9a084afda` | AGPL-3.0 | 12 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`aetherium`](aetherium/ABSORPTION-REPORT.md) | `21d758dd66` | MIT | 1460 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |
| [`self-building-ai`](self-building-ai/ABSORPTION-REPORT.md) | `64808e6455` | MIT | 38 | ABSORBED_SNAPSHOT_NOT_BUILD_WIRED |

See [DEDUP-REPORT.md](DEDUP-REPORT.md), `legacy-imports/INDEX.json` and `legacy-imports/LICENSE-NOTICES.md`.

> Snapshots are preserved for audit/history and are not automatically build-wired. Licence, security and test review remain required before code reuse.

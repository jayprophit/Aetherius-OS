# Absorption deletion record — 2026-12-23

**Owner instruction:** absorb listed old repositories into Aetherius-OS and delete once absorbed/de-duplicated.

**Evidence before deletion:**

- Workflow `Legacy Repo Absorption Import` succeeded (run `51288124101`, commit `0705deb0c5`) importing 12 repositories into `legacy-imports/` with safe source snapshots + manifests.
- 6,767 files imported; 508 exact duplicate-content groups catalogued in `legacy-imports/INDEX.json` / `docs/absorbed/DEDUP-REPORT.md`.
- Reports and licence notices committed at `6e9cdd8e0c`; source SHAs recorded and matched.
- Deleted repositories were verified to return HTTP 404 after deletion.

## Deleted repositories (12)

| Repository | Source snapshot |
|---|---|
| `jayprophit/aetherion-engine` | `legacy-imports/aetherion-engine/` |
| `jayprophit/aetherial-platform` | `legacy-imports/aetherial-platform/` |
| `jayprophit/Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai` | `legacy-imports/Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai/` |
| `jayprophit/self-building-ai` | `legacy-imports/self-building-ai/` |
| `jayprophit/VirtualAssistant` | `legacy-imports/VirtualAssistant/` |
| `jayprophit/Niche_platform` | `legacy-imports/Niche_platform/` |
| `jayprophit/Crossplatform---multiplatform` | `legacy-imports/Crossplatform---multiplatform/` |
| `jayprophit/aetherium` | `legacy-imports/aetherium/` |
| `jayprophit/Veyra` | `legacy-imports/Veyra/` |
| `jayprophit/QVA-merged` | `legacy-imports/QVA-merged/` |
| `jayprophit/Quantum-OS` | `legacy-imports/Quantum-OS/` |
| `jayprophit/Aetherial` | `legacy-imports/Aetherial/` |

## Tracked first-party apps/book absorbed separately (not deleted)

- `LedgerLands` → `apps/LedgerLands/` (184 files, commit `410d1a400e49`; catalogue regenerated and test passed in workflow `51289822284`).
- `football-card-game` → `apps/football-card-game/` (230 files; same workflow passed).
- `THE-ARCHITECTURE-OF-SHADOWS` → `books/Architecture of Shadows Book/` including MASTER/STUDENT PDF + EPUB editions (same commit).
- `apps/aetherion-engine/` was not separately re-created because the source repo was already deleted after safe snapshot in `legacy-imports/aetherion-engine/`.

## Licensing

- Source licence notices retained in snapshots; root licence notice: `legacy-imports/LICENSE-NOTICES.md`.
- QVA-merged had no supplied licence: reference only pending owner decision (`legacy-imports/QVA-merged/LICENSE-NOTE.md`).
- Aetherial GPL-3.0 notice retained, not relicensed.

All snapshots are audit/history material and are not automatically wired into builds. No secrets/raw IDs were imported.

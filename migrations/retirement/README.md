# Predecessor repository retirement — Stage 21-R / 22 Track E checkpoint

Machine-readable record: `retirement-register.v1.json` (8 repositories x 14 gates; RET-008 football-card-game added in Stage 25).

## Current status (evidence-backed; independent acceptance 0/41; deletions 0/7)

| Repository | Destination | Status | Primary blocker |
| --- | --- | --- | --- |
| CryptoMonopoly | Aetherius-OS | AWAITING_APPROVAL | canonical consolidation branch not merged to master; independent acceptance |
| Pi-Agent | Aetherius_One | AWAITING_APPROVAL | branch not merged to main; independent acceptance |
| LedgerLands | Aetherius-OS | RETIREMENT_BLOCKED | proprietary licence decision required; branch merge |
| Genesis-Model | Genesis | RETIREMENT_BLOCKED | functional integration into Genesis runtime not demonstrated; merge |
| IDE-Workspace | Aetherius_One | RETIREMENT_BLOCKED | functional integration qualification (durable backup now remotely verified) |
| Universal-Bridge | Poietek -> Aetherius-OS | RETIREMENT_BLOCKED | only ub-session import boundary integrated; licence and C++/hardware integration outstanding |
| Poietek | Aetherius-OS | PARTIALLY_MIGRATED | creative application not absorbed; API metadata pending (durable mirror now remotely verified) |
| Football Card Game | Aetherius-OS | AWAITING_APPROVAL | app on master and build previously fixed; explicit deletion approval not recorded; independent review pending |

## Durable backups in this checkpoint

- Native Git mirrors (all branches/tags, complete object stores fetched natively):
  `backups/<repo>-git-mirror.tar.gz` for CryptoMonopoly, Genesis-Model, LedgerLands,
  Universal-Bridge and Pi-Agent; digests in `native-git-mirror-digests.json`.
- API object-store history backups (commits/trees/blobs/refs/metadata with restoration
  results) copied into `provenance/` for CryptoMonopoly, Genesis-Model and LedgerLands.
- IDE-Workspace (55.7 MB) and Poietek (30.1 MB) native mirrors are now published in
  verified 4 MB chunks under `backups/large/` with `MANIFEST.json`; all 23 chunk
  git-blob hashes matched the remote tree at commit `57d4319`, and full assembly
  SHA-256 (`4f83e099…`, `ad503192…`) matched the source mirrors.
- Existing durable evidence also remains in destination branches: Aetherius-OS
  `migrations/consolidated/*` + `migrations/history-backups/*` and Aetherius_One
  `migrations/consolidated/*`.

## Cross-references

- Authoritative registry: `jayprophit/Aetherius_One` `registry/REPOSITORY_RETIREMENTS.json`
  and `registry/CROSS_REPO_PROGRAMME.json` retirement annotations (published on a
  development branch, not merged to protected branches).
- AUDF finding register: `docs/security/audf-findings.v1.json` (41 findings).
- No repository was deleted, and no protected branch was merged.

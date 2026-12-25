# Stage 30 — canonical integration and verified predecessor deletions

## Canonical merges (standing owner authorisation, effective 2026-12-25)

- **Aetherius-OS master**: merge commit `45d2f1636879f94016b522927279a7c87f679b76` (consolidated predecessor snapshots, retirement register, durable backups, LedgerLands licensing, programme evidence); followed by `8d42463d5862d8b5dcb8413179253ff9514d12ad` (round-3 AUDF + cross-platform fixes).
  - CI at `8d42463`: workflow "Aetherius OS" run `51786797318` — **success**; native kernel boot run `51786797288` — **success**.
- **Aetherius_One main**: merge commit `26607007c7289b5635958c64bd5e38c14e68bb9294bf6e1bf04f6cd41b6757bb` (Pi-Agent/IDE-Workspace migrations, 620-requirement registry, programme control, tasks, review packages, owner authorities).
  - `validate` run `51786785086` at `26607007` — **success**.
- **Agent-Bridge main**: merge commit `65903ae1fd9fb559b71eebd12276d651eb57654a` (15/15 JSON repairs + validation test; branch CI `51783761112` passed; main CI `51786783232` was in progress at checkpoint).

## Deletions executed and verified (4/8)

| Repository | Prior status | Deletion API | Verification GET |
| --- | --- | --- | --- |
| CryptoMonopoly | AWAITING_APPROVAL (all gates became pass after master merge) | HTTP 204 | HTTP 404 verified |
| Pi-Agent | AWAITING_APPROVAL (canonical merge + dependency redirection verified) | HTTP 204 | HTTP 404 verified |
| LedgerLands | RETIREMENT_BLOCKED (licensing + canonical merge resolved) | HTTP 204 | HTTP 404 verified |
| football-card-game | AWAITING_APPROVAL (snapshot + app + defects transferred) | HTTP 204 | HTTP 404 verified |

Historical identities and provenance remain in this register, Git history and backup manifests; none of the deleted predecessor names is an active development repository.

## Remaining 4

- RET-001 Genesis-Model — functional runtime integration into Genesis + Genesis main merge outstanding.
- RET-002 IDE-Workspace — functional integration qualification; metadata/API object history partial.
- RET-006 Universal-Bridge — C++/hardware integration into Poietek, build/test qualification on destination.
- RET-007 Poietek — absorption into Aetherius-OS and destination publication/build/tests outstanding.

Independent acceptance remains 0/620 requirements and 0/46 AUDF findings; deletion authorisation was conditional on retirement gates, which are recorded per repository.

---
id: "RET-005"
type: "repository_retirement"
status: "RETIREMENT_BLOCKED"
source_repository: "jayprophit/LedgerLands"
destination_repository: "jayprophit/Aetherius-OS"
synchronisation: "pending_obsidian_graphify_sync"
---
# RET-005 — jayprophit/LedgerLands → jayprophit/Aetherius-OS

- Status: `RETIREMENT_BLOCKED`
- Gate summary: `{"blocked": 3, "partial": 1, "pass": 10}`
- Blockers: licensing boundary not resolved: source declares proprietary all-rights-reserved; owner/counsel decision required; canonical branch not merged to master; independent acceptance pending
- [[RETIREMENT-INDEX]]

## Gates

- canonical_branch_integration_completed: blocked — consolidation branch not merged to master
- dependencies_redirected: pass — no runtime dependency on source LedgerLands repository; app is self-contained under apps/LedgerLands
- destination_builds_passing: pass — Aetherius-OS CI at 43e4b377 build success (recorded); LedgerLands job previously passed
- durable_backup_verified: pass — API history backup + native mirror tar published to OS migrations/retirement in this stage
- functional_integration_verified: pass — LedgerLands app migrated and CI passed (previously recorded CI run incl ledgerlands job); tracked unfinished development separately
- historical_records_preserved: pass — API object backup restore ok; 1 issue/1 PR captured; wiki none; native mirror tar published in this stage
- licensing_resolved: blocked — LICENSE.md declares proprietary all-rights-reserved; no owner relicensing decision recorded; cannot represent as AGPL
- regression_tests_passing: pass — previously recorded LedgerLands CI passed
- remote_publication_verified: pass — snapshot + app readback verified at consolidation branch 3038d9b
- repository_deletion_verified: blocked — repository still exists (live check)
- restoration_test_passing: pass — history-restoration-results ok; 3 branches restored; tree_sha1_verified 37
- retirement_approval_recorded: partial — prior owner directive authorises retirement after gates; licensing and merge outstanding
- source_inventory_complete: pass — 184-file snapshot; 38 commits, 37 trees, 321 blobs verified; 3 branches
- unique_content_preserved: pass — snapshot migrations/consolidated/ledgerlands; application migrated to apps/LedgerLands; archive + backup

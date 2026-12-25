---
id: "RET-006"
type: "repository_retirement"
status: "RETIREMENT_BLOCKED"
source_repository: "jayprophit/Universal-Bridge"
destination_repository: "jayprophit/Poietek -> jayprophit/Aetherius-OS"
synchronisation: "pending_obsidian_graphify_sync"
---
# RET-006 — jayprophit/Universal-Bridge → jayprophit/Poietek -> jayprophit/Aetherius-OS

- Status: `RETIREMENT_BLOCKED`
- Gate summary: `{"blocked": 8, "partial": 1, "pass": 5}`
- Blockers: only UB session-format bridge/import boundary integrated into Poietek integration branch; C++ core, hardware backends, VST3 plugin interface, firmware/evidence not integrated into Poietek main; licensing unresolved (NOASSERTION; EULA/SDK licence/third-party notices require owner decision); Poietek integration branch not merged to Poietek main; Poietek itself not yet absorbed into Aetherius-OS; native mirror (7.3MB) to be published in OS archive; API object backup held locally (27MB JSON dir); independent acceptance pending
- [[RETIREMENT-INDEX]]

## Gates

- canonical_branch_integration_completed: blocked — not merged to Poietek main or Aetherius-OS
- dependencies_redirected: blocked — Poietek integration branch still references/absorbs UB components; canonical redirect incomplete
- destination_builds_passing: blocked — Poietek main destination build not yet qualified with full UB content; integration branch tests exist but no CI result verified this turn
- durable_backup_verified: pass — native mirror tar published to Aetherius-OS migrations/retirement in this stage; API metadata captured
- functional_integration_verified: blocked — only UB session import boundary integrated; hardware/MIDI/firmware functional integration outstanding
- historical_records_preserved: pass — API object backup integrity ok; native mirror tar published in OS archive; metadata captured
- licensing_resolved: blocked — licence metadata NOASSERTION; EULA/SDK/third-party terms require owner decision
- regression_tests_passing: blocked — ub-session tests present; Linux CI not verified this turn
- remote_publication_verified: pass — Poietek branch f5acee05 published with 4-file UB import boundary; readback pending
- repository_deletion_verified: blocked — repository still exists (live check)
- restoration_test_passing: pass — API object restore ok; native mirror tar extraction refs equal (pending final digest record)
- retirement_approval_recorded: blocked — no deletion approval recorded
- source_inventory_complete: pass — 196 files; API object backup 58 commits, 50 trees, 269 blobs verified; 8 branches/1 tag; 8 issues/PRs
- unique_content_preserved: partial — session-format bridge and import tests present on Poietek integration branch; C++/hardware/docs/evidence preserved only in backups

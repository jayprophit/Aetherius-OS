---
id: "RET-007"
type: "repository_retirement"
status: "PARTIALLY_MIGRATED"
source_repository: "jayprophit/Poietek"
destination_repository: "jayprophit/Aetherius-OS"
synchronisation: "pending_obsidian_graphify_sync"
---
# RET-007 — jayprophit/Poietek → jayprophit/Aetherius-OS

- Status: `PARTIALLY_MIGRATED`
- Gate summary: `{"blocked": 11, "partial": 2, "pass": 1}`
- Blockers: full Poietek creative application (Tauri/React/TS/audio/MIDI/UI/assets/plugins) not absorbed into Aetherius-OS; Universal-Bridge integration branch not merged into Poietek main; native mirror 30MB local-only; remote durable upload pending; no API metadata capture (issues/PRs/releases) due to GitHub API rate limit; no functional integration tests in destination; independent acceptance pending
- [[RETIREMENT-INDEX]]

## Gates

- canonical_branch_integration_completed: blocked — not integrated
- dependencies_redirected: blocked — destination migration not started
- destination_builds_passing: blocked — no Aetherius-OS destination build
- durable_backup_verified: blocked — 30MB native mirror local only; 4MB-part upload pending
- functional_integration_verified: blocked — Poietek not integrated into Aetherius-OS; only UB bridge files prepared on Poietek integration branch
- historical_records_preserved: partial — native mirror includes all branches/tags; API metadata (issues/PRs/releases/wiki) not captured
- licensing_resolved: partial — AGPL-3.0 detected on source; destination licence placement/third-party notices not completed
- regression_tests_passing: blocked — no destination test evidence
- remote_publication_verified: blocked — no destination publication
- repository_deletion_verified: blocked — repository still exists (live check)
- restoration_test_passing: blocked — native extract refs matched on first restore; final recorded run pending
- retirement_approval_recorded: blocked — no deletion approval recorded
- source_inventory_complete: pass — 1106-file tree, 21 branches, 133 commits; native mirror fetched complete (30MB tar; refs 42)
- unique_content_preserved: blocked — native mirror local only; not yet published durably; no destination snapshot in Aetherius-OS

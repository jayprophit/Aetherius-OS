---
id: "RET-002"
type: "repository_retirement"
status: "RETIREMENT_BLOCKED"
source_repository: "jayprophit/IDE-Workspace"
destination_repository: "jayprophit/Aetherius_One"
synchronisation: "pending_obsidian_graphify_sync"
---
# RET-002 — jayprophit/IDE-Workspace → jayprophit/Aetherius_One

- Status: `RETIREMENT_BLOCKED`
- Gate summary: `{"blocked": 5, "partial": 1, "pass": 8}`
- Blockers: integration qualification outstanding (snapshot + IDE source tree; not full runtime integration); native 55.7MB mirror is local-only, remote durable upload pending; API blob object capture incomplete due to secondary rate limit; canonical branch not merged to main; independent acceptance pending
- [[RETIREMENT-INDEX]]

## Gates

- canonical_branch_integration_completed: blocked — consolidation branch not merged to main
- dependencies_redirected: pass — no runtime dependency on IDE-Workspace repository found in inspected manifests/workflows
- destination_builds_passing: pass — Aetherius_One pi-agent-migration-validation run 51724591347 success incl IDE build/test (previously recorded)
- durable_backup_verified: blocked — 55.7MB native mirror retained locally; source archive chunks already durable in Aetherius_One; remote native mirror publication pending
- functional_integration_verified: blocked — IDE source tree integrated; full functional integration qualification outstanding
- historical_records_preserved: partial — metadata + native mirror complete locally; API object backup incomplete due to rate limit; remote durable upload pending
- licensing_resolved: pass — AGPL-3.0 compatible; licence preserved in archive
- regression_tests_passing: pass — run 51724591347 success (previously recorded); independent re-run pending
- remote_publication_verified: pass — 287/287 staged files verified at 9cbfe27e; later branch head c35855bb
- repository_deletion_verified: blocked — repository still exists (live check)
- restoration_test_passing: pass — CI native Git preservation matrix incl IDE-Workspace run 51724591347 (recorded); local extract refs equal pending
- retirement_approval_recorded: blocked — no recorded owner deletion approval
- source_inventory_complete: pass — full source archive 289 files SHA-256 bf6309180; metadata branches/issues/pulls; live tree 327 entries
- unique_content_preserved: pass — 9 verified archive chunks + ide/ source tree under migrations/consolidated/ide-workspace; readback 287/287

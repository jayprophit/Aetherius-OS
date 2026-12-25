---
id: "RET-003"
type: "repository_retirement"
status: "AWAITING_APPROVAL"
source_repository: "jayprophit/Pi-Agent"
destination_repository: "jayprophit/Aetherius_One"
synchronisation: "pending_obsidian_graphify_sync"
---
# RET-003 — jayprophit/Pi-Agent → jayprophit/Aetherius_One

- Status: `AWAITING_APPROVAL`
- Gate summary: `{"blocked": 2, "partial": 2, "pass": 10}`
- Blockers: canonical branch not merged to main; independent acceptance 0/41; deletion authorisation recorded in prior owner directive but execution gated on remaining gates; populate target logical directories / complete authoritative branch integration
- [[RETIREMENT-INDEX]]

## Gates

- canonical_branch_integration_completed: blocked — consolidation branch not merged to main; PR #1 open
- dependencies_redirected: partial — HTTP-Referer runtime reference to Pi-Agent repository redirected to Aetherius_One in this stage commit
- destination_builds_passing: pass — Aetherius_One migration CI and validate workflow runs succeeded (previously recorded); new commit CI pending
- durable_backup_verified: pass — archive + metadata durable in Aetherius_One; native mirror tar published to Aetherius-OS migrations/retirement in this stage
- functional_integration_verified: pass — harness suite 561 tests passed and integrated parity verified in migration CI (previously recorded)
- historical_records_preserved: pass — native Git preservation verified 46 refs / 4631 reachable objects in run 51723187550; native mirror tar (48 refs) archived in this stage
- licensing_resolved: pass — AGPL-3.0 compatible; licence preserved
- regression_tests_passing: pass — 561-test harness suite passed on Linux (previously recorded)
- remote_publication_verified: pass — readback 356/356 at b58f0a50; final branch head ad6fc999 recorded
- repository_deletion_verified: blocked — repository still exists (live check)
- restoration_test_passing: pass — native bundle restore verification and API history restore (fossil evidence) recorded; native mirror extraction refs pending re-run
- retirement_approval_recorded: partial — prior owner directive authorises retirement after gates pass; gate execution still gated on canonical merge and independent acceptance
- source_inventory_complete: pass — 568-file snapshot manifest; metadata 24 branches, 12 issues/PRs, releases empty
- unique_content_preserved: pass — harness/ registry/ agents/ extensions/ skills/ etc migrated; 356/356 readback; archive SHA-256 d4d7fbab

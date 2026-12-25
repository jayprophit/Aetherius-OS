---
id: "AUDF-F014"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F014 — Concurrent event-store writers lack transactional locking

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `locking_and_refresh`
- Regression test: `tests/test_audf_security.py::test_f014_concurrent_writers_do_not_lose_events`
- Baseline observation: two store instances on the same path: later write overwrote the first; persisted kinds=['from-b']

## Remediation summary
Event store uses a thread lock plus advisory file lock, refreshes from disk under lock, and rejects cross-instance replays.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

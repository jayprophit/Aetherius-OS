---
id: "AUDF-F011"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F011 — Outbox and dead-letter queues are not persisted

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `durable_queues`
- Regression test: `tests/test_audf_security.py::test_f011_outbox_and_dead_letter_persisted`
- Baseline observation: queued item existed only in memory; a reopened router reported an empty outbox

## Remediation summary
Outbox and dead-letter queues are persisted atomically to state_path and reloaded on restart with capacity validation.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

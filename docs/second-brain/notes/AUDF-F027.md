---
id: "AUDF-F027"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F027 — Retry handling lacks exponential backoff and scheduling

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `backoff_scheduling`
- Regression test: `tests/test_audf_security.py::test_f027_exponential_backoff_and_scheduling`
- Baseline observation: deliver_outbox exhausted all 5 attempts in 4 immediate call(s) with no clock advance; no next_attempt_at/backoff state

## Remediation summary
Queued items carry next_attempt_at with exponential backoff capped at retry_max_delay; deliver_outbox respects now.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

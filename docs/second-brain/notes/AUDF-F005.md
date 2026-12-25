---
id: "AUDF-F005"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F005 — Queued events are not reauthorised before delivery

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `reauthorisation`
- Regression test: `tests/test_audf_security.py::test_f005_queued_events_reauthorised_before_delivery`
- Baseline observation: deliver_outbox() accepts no authorizer and delivered the queued event

## Remediation summary
Queued items carry authorisation metadata and are re-verified and re-authorised at delivery; missing authorizer blocks, denial dead-letters.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

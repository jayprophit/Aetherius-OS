---
id: "AUDF-F004"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "critical"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F004 — Preferred adapters can bypass required capability matching

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `critical`
- Remediation area: `capability_enforcement`
- Regression test: `tests/test_audf_security.py::test_f004_preferred_adapter_cannot_bypass_capability`
- Baseline observation: event requiring 'communication' was delivered to adapter declaring only 'storage'

## Remediation summary
Preferred adapters must provide the required capability; mismatch raises before storage and queued delivery never bypasses capability matching.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

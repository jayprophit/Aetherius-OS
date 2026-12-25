---
id: "AUDF-F022"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F022 — Federated routing contains an ineffective conditional ending in 'and False'

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `routing_policy`
- Regression test: `tests/test_audf_security.py::test_f022_no_ineffective_routing_conditional`
- Baseline observation: source of FabricRouter.publish contains 'and False'

## Remediation summary
Removed the ineffective 'and False' branch; _candidates implements explicit mode, availability and capability filtering.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

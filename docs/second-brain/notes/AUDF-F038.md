---
id: "AUDF-F038"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F038 — Maximum service lease duration is not enforced

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `lease_bounds`
- Regression test: `tests/test_audf_security_round2.py::test_f038_maximum_service_lease_enforced`
- Baseline observation: unbounded lease accepted

## Remediation summary
Configurable max_lease_seconds enforced on registration and renewal.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

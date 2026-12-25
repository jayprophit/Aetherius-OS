---
id: "AUDF-F029"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F029 — Protocol version capability dictionaries remain mutable despite the frozen descriptor

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `immutable_descriptor`
- Regression test: `tests/test_audf_security_round2.py::test_f029_version_capability_map_immutable`
- Baseline observation: capabilities_by_version dict mutated after frozen construction

## Remediation summary
Nested capability map is copied into an immutable FrozenDict; caller mutation has no effect.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

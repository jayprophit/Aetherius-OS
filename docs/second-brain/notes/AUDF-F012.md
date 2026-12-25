---
id: "AUDF-F012"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F012 — Event payloads remain mutable despite frozen event dataclass

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `immutable_payload`
- Regression test: `tests/test_audf_security.py::test_f012_event_payload_deeply_immutable`
- Baseline observation: mutating ev.payload changed event_id from sha256:427be32cd to sha256:c917f91c1

## Remediation summary
Event payloads are deep-frozen (FrozenDict/FrozenList) so mutation raises TypeError and content IDs remain stable.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

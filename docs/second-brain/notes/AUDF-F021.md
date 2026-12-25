---
id: "AUDF-F021"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F021 — Event storage occurs before required-capability validation

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `validate_before_store`
- Regression test: `tests/test_audf_security.py::test_f021_capability_validated_before_storage`
- Baseline observation: publish raised on unknown capability but the event had already been stored

## Remediation summary
required_capability and routing inputs are validated before the event is stored.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

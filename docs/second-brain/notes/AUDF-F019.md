---
id: "AUDF-F019"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F019 — Protocol capabilities are not version-specific

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `version_capabilities`
- Regression test: `tests/test_audf_security.py::test_f019_version_specific_capabilities`
- Baseline observation: negotiated version 1.0.0 still reported capability 'relay' declared only at descriptor level

## Remediation summary
ProtocolDescriptor supports capabilities_by_version; negotiation intersects capabilities for the selected version only.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

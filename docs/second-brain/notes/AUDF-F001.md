---
id: "AUDF-F001"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "critical"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F001 — Update threshold taken from supplied manifest rather than trusted policy

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `critical`
- Remediation area: `trusted_policy`
- Regression test: `tests/test_audf_security.py::test_f001_update_threshold_from_trusted_policy`
- Baseline observation: verify_update_manifest accepted threshold=1 supplied by the untrusted manifest; no independent policy input exists

## Remediation summary
Acceptance threshold, allowed signers and unique key accounting now come from an independently supplied UpdatePolicy; manifest threshold conflicts are rejected and one key cannot fill multiple slots.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

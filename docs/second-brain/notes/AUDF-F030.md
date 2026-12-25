---
id: "AUDF-F030"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P0"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F030 — Public service dictionary permits direct modification outside authenticated registration and revocation

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P0`
- Remediation area: `private_state`
- Regression test: `tests/test_audf_security_round2.py::test_f030_service_directory_private_state`
- Baseline observation: directory.services public dict accepted direct insertion

## Remediation summary
Service state moved to private _services; services property returns a read-only MappingProxyType snapshot.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

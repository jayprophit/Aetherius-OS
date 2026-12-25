---
id: "AUDF-F037"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F037 — Lease renewal authorisation receives the existing record rather than the proposed new lease

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `renewal_authorisation`
- Regression test: `tests/test_audf_security_round2.py::test_f037_renewal_authorizer_receives_proposed_lease`
- Baseline observation: renewal authorizer received [1500.0]

## Remediation summary
Renewal authorizer now receives the proposed record with the new lease.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

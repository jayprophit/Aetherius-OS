---
id: "AUDF-F002"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "critical"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F002 — Service records can declare themselves trusted without authenticated registration

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `critical`
- Remediation area: `authorizer_required`
- Regression test: `tests/test_audf_security.py::test_f002_service_trust_requires_authenticated_registration`
- Baseline observation: ServiceDirectory.register accepted a record declaring trust_state=trusted with no authorizer callback

## Remediation summary
ServiceDirectory.register requires an authenticated authorizer callback that decides the stored trust state; unauthenticated or denied registration raises.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

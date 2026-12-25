---
id: "AUDF-F016"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F016 — Service revocation has no authenticated authority boundary

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `authenticated_revocation`
- Regression test: `tests/test_audf_security.py::test_f016_revocation_requires_authority`
- Baseline observation: revoke(service_id) takes no authorizer and succeeded

## Remediation summary
ServiceDirectory.revoke and renew require an authenticated authorizer callback; unauthorised calls raise.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

---
id: "AUDF-F007"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F007 — Update expiry is optional

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `mandatory_expiry`
- Regression test: `tests/test_audf_security.py::test_f007_update_expiry_required`
- Baseline observation: manifest without expires_at verified successfully

## Remediation summary
Expiry is required by default policy, must be in the future and within the trusted maximum manifest lifetime.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

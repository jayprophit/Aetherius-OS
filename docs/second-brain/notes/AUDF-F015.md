---
id: "AUDF-F015"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F015 — Service endpoints are unrestricted and lack destination policy validation

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `endpoint_policy`
- Regression test: `tests/test_audf_security.py::test_f015_service_endpoint_policy`
- Baseline observation: accepted endpoints: ['javascript:alert(1)', 'https://[userinfo-redacted]@evil.example/x', 'file:///etc/passwd', 'x' * 40]

## Remediation summary
Service endpoints are bounded, scheme-allowlisted, credential-free and validated on record construction and directory load.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

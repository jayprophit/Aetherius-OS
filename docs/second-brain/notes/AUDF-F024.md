---
id: "AUDF-F024"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F024 — Service discovery lacks expiry, heartbeat and freshness verification

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `service_leases`
- Regression test: `tests/test_audf_security.py::test_f024_discovery_freshness_leases`
- Baseline observation: ServiceRecord fields: ['capabilities', 'endpoint', 'owner_project', 'protocol_id', 'service_id', 'trust_state', 'version']

## Remediation summary
Service registrations require lease_expires_at, renew is authorised, discovery filters expired leases.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

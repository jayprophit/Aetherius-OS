---
id: "AUDF-F036"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P0"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F036 — Endpoint scheme validation alone does not prevent unsafe network destinations

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P0`
- Remediation area: `destination_policy`
- Regression test: `tests/test_audf_security_round2.py::test_f036_endpoint_destination_policy`
- Baseline observation: metadata link-local endpoint accepted

## Remediation summary
EndpointPolicy blocks loopback, private, link-local, multicast, reserved, unspecified IPs, localhost/local/metadata names and ambiguous numeric hosts unless explicitly allowed.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

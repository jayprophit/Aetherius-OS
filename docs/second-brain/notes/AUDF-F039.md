---
id: "AUDF-F039"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P0"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F039 — Persisted service records require stronger integrity and trust-state validation on reload

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P0`
- Remediation area: `persisted_integrity`
- Regression test: `tests/test_audf_security_round2.py::test_f039_persisted_record_integrity_and_trust_validation`
- Baseline observation: persisted directory had no integrity digest or trust validation

## Remediation summary
Registry/directory files carry SHA-256 integrity digests; reload validates digest, schema, records, endpoints and lease/capability consistency.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

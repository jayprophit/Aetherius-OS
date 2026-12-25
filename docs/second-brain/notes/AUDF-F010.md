---
id: "AUDF-F010"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F010 — Downloaded artifact bytes are not verified against declared digest

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `artifact_digest`
- Regression test: `tests/test_audf_security.py::test_f010_artifact_digest_verified_against_actual_bytes`
- Baseline observation: verify_update_manifest returns ok without any artifact bytes parameter or digest comparison

## Remediation summary
verify_artifact_bytes hashes supplied artifact bytes and compares against the declared sha256 digest; policy requires bytes by default.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

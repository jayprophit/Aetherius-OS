---
id: "AUDF-F017"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F017 — Capability attenuation does not verify the parent grant or delegation chain

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `delegation_chain`
- Regression test: `tests/test_audf_security.py::test_f017_attenuation_verifies_parent_and_chain`
- Baseline observation: attenuate_grant issued a child grant from an unverified parent

## Remediation summary
attenuate_grant requires a verifier to approve the parent grant; verify_delegation_chain validates issuer/subject linkage, proof refs, ability and caveat monotonicity.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

---
id: "AUDF-F020"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F020 — Semantic version parsing permits noncanonical representations

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `canonical_semver`
- Regression test: `tests/test_audf_security.py::test_f020_noncanonical_semver_rejected`
- Baseline observation: _semver('01.02.3') returned (1, 2, 3)

## Remediation summary
Semantic version regex rejects leading zeros, extra components and non-canonical forms.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

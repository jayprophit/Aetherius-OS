---
id: "AUDF-F035"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F035 — Service clock values require explicit finite-number validation

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `clock_validation`
- Regression test: `tests/test_audf_security_round2.py::test_f035_clock_values_finite_validated`
- Baseline observation: NaN clock accepted during registration

## Remediation summary
_now() rejects non-finite, negative, boolean and non-numeric clock values in register/renew/discover.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

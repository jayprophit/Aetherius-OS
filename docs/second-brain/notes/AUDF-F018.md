---
id: "AUDF-F018"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F018 — LWW CRDT lacks authenticated clock bounds and future-timestamp protection

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `clock_bounds`
- Regression test: `tests/test_audf_security.py::test_f018_crdt_clock_bounds`
- Baseline observation: set() accepted a timestamp one billion seconds in the future

## Remediation summary
LWWMap rejects timestamps beyond trusted clock + max_future_skew and non-finite values.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

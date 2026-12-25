---
id: "AUDF-F008"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F008 — Non-finite expiry values bypass expiration checks

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `finite_time`
- Regression test: `tests/test_audf_security.py::test_f008_non_finite_expiry_rejected`
- Baseline observation: {'nan': 'accepted', 'inf': 'accepted'}

## Remediation summary
Expiry, issued_at, trusted time, leases and CRDT timestamps reject NaN/Infinity and booleans.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

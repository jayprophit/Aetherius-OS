---
id: "AUDF-F009"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F009 — No update rollback or downgrade protection

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `rollback_protection`
- Regression test: `tests/test_audf_security.py::test_f009_rollback_and_downgrade_protection`
- Baseline observation: verify_update_manifest has no installed-version/minimum-version input; a lower version manifest is accepted

## Remediation summary
Trusted policy current_version and minimum_version reject equal, lower or downgraded updates.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

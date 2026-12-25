---
id: "AUDF-F032"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F032 — Service directory persistence lacks equivalent transactional rollback protection

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `transactional_persist`
- Regression test: `tests/test_audf_security_round2.py::test_f032_service_directory_persist_failure_rolls_back_memory`
- Baseline observation: failed save left service registered in memory

## Remediation summary
Directory register/renew/revoke persist candidate state before committing memory.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

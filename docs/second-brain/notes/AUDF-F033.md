---
id: "AUDF-F033"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F033 — Protocol registry lacks cross-process transactional protection

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `file_locking`
- Regression test: `tests/test_audf_security_round2.py::test_f033_f034_cross_instance_and_cross_process_state`
- Baseline observation: second registry instance overwrote first

## Remediation summary
Mutations take a POSIX advisory file lock and reload remote state before writing; cross-instance test added.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

---
id: "AUDF-F034"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "P1"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F034 — Service directory lacks cross-process transactional protection

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `P1`
- Remediation area: `file_locking`
- Regression test: `tests/test_audf_security_round2.py::test_f034_multiprocess_event_store_and_directory_writes`
- Baseline observation: second directory instance overwrote first

## Remediation summary
Directory mutations lock and reload under fcntl file lock; fork-based multiprocess regression test runs where permitted.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-I]]

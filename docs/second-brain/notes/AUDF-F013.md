---
id: "AUDF-F013"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F013 — Failed persistence can leave the in-memory event store incorrectly modified

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `transactional_append`
- Regression test: `tests/test_audf_security.py::test_f013_failed_persistence_does_not_mutate_memory`
- Baseline observation: append raised OSError but events/seen retained the unpersisted event

## Remediation summary
LocalEventStore persists the candidate log before committing memory; failed writes leave events and seen unchanged.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

---
id: "AUDF-F025"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F025 — CRDT lacks deletion tombstones and synchronisation semantics

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `crdt_tombstones`
- Regression test: `tests/test_audf_security.py::test_f025_crdt_tombstones`
- Baseline observation: LWWMap exposes set/get/merge/to_dict only; no delete/tombstone operation

## Remediation summary
LWWMap.delete writes tombstones that survive merge and prevent older writes resurrecting deleted keys.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

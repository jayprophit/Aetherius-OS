---
id: "AUDF-F003"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "critical"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F003 — Outbox delivery does not enforce offline or local-only operating modes

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `critical`
- Remediation area: `mode_enforcement`
- Regression test: `tests/test_audf_security.py::test_f003_offline_and_local_only_never_deliver`
- Baseline observation: router in mode=offline delivered a queued event to a network adapter via deliver_outbox()

## Remediation summary
deliver_outbox is a no-op in offline and local_only modes; queued events never reach adapters while offline.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

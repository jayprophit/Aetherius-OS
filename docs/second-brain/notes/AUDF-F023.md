---
id: "AUDF-F023"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F023 — No comprehensive aggregate message-size or queue-capacity limits

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `bounded_resources`
- Regression test: `tests/test_audf_security.py::test_f023_message_and_queue_bounds`
- Baseline observation: 2 MiB event accepted; FabricRouter has no queue/size limit parameters

## Remediation summary
Event canonical size, max_event_bytes, max_queue_depth, max_dead_letters, max_events and max_sequence bounds are enforced.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

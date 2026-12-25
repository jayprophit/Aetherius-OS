---
id: "AUDF-F028"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "medium"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F028 — Trust and protocol registries are not durable across restarts

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `medium`
- Remediation area: `durable_registries`
- Regression test: `tests/test_audf_security.py::test_f028_registries_durable`
- Baseline observation: ProtocolRegistry/ServiceDirectory constructors accept no persistence path

## Remediation summary
ProtocolRegistry and ServiceDirectory persist to versioned JSON files with atomic writes and validated reload.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

---
id: "AUDF-F006"
type: "audf_finding"
status: "remediated_pending_independent_acceptance"
severity: "high"
independent_verification: "not_started"
source: "jayprophit/Aetherius-OS"
baseline_reproduced: true
synchronisation: "pending_obsidian_graphify_sync"
---
# AUDF-F006 — Signature verification is optional by default, including remote imports

- Status: `remediated_pending_independent_acceptance` (implementer-reported; independent acceptance `not_started`)
- Severity: `high`
- Remediation area: `fail_closed_signatures`
- Regression test: `tests/test_audf_security.py::test_f006_signature_verification_fails_closed_by_default_and_on_import`
- Baseline observation: FabricRouter default require_signature=False; import_remote accepted an unsigned event with no verifier

## Remediation summary
require_signature defaults to True; import_remote always requires a configured verifier and rejects unsigned or failed events even when publish verification is disabled.

## Links
- [[AUDF-FINDINGS-INDEX]]
- [[RETIREMENT-INDEX]]
- [[WPK-H]]

# Stage 35 — Tri-Compute residual remediation

Baseline: `ae74a999157a951b5854d06f9a5f53818fb44c29` (v2). Stage 35 v3 fixes the residual review findings:

- TCB-F006: task `allow_network` can only narrow policy (AND semantics) with strict Boolean validation.
- TCB-F005: registration authorizer moved to bridge-construction runtime authority; no per-call caller-supplied authorizer.
- TCB-F004: hardware claims require bridge hardware_verifier approval and recorded verified status.
- TCB-F002/F003: workload identity state machine with pre-execution reservation persisted to disk; settlement idempotent; ledger failure retained in transactional outbox without double settlement.
- TCB-F015: timeout/cancellation fail closed and charge budget; residual: daemon thread cannot be forcibly killed in host Python — enforceable termination requires isolated worker.
- TCB-F021: inflight reservation persisted before execution with crash recovery (charged as failed attempt); fcntl cross-process state transaction lock.
- TCB-F014: failed attempts consistently retryable before/after restart; only successful receipts are replay-protected.
- TCB-F001: SecurityPolicy frozen after validation.
- TCB-F008: independent pure-Python reference statevector simulator validates quantum states up to global phase and rejects zero-probability shot outcomes.
- TCB-F009: linear validators require exact integer outputs (no coercion).
- TCB-F010/F011: nested dataclass payloads frozen; restored receipts frozen on load.
- TCB-F013: executable digest binds executor, validator, version, operations, domain and scope dependency chain; provenance includes validator digest.
- TCB-F022: transactional ledger outbox with retry flush; shared ProgrammeControlStore adapter remains residual.
- TCB-F024: concurrent history capacity reserved atomically; payload/result caps enforced; residual pre-allocation memory ceiling needs isolated worker limits.

Tests: 19 regression tests (`test_bridge.py` 11, `test_bridge_residual.py` 8); local iPad stub run 18 passed + 1 numpy integration skipped; CI runs numpy integration.
Register: docs/security/tcb-findings.v1.json (22 remediated pending independent acceptance; F015/F022/F024 partially remediated with documented residual limitations). No independent acceptance claimed.

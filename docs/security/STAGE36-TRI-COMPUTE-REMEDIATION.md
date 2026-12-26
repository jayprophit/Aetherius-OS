# Stage 36 — Tri-Compute residual remediation (implementer evidence only)

Canonical base: `2e2e80b0c982d0f761a584afea35f39f3041fa0c` on `jayprophit/Aetherius-OS`.

## Implemented against residual findings

- **TCB-F021 (transactions/recovery):** per-bridge worker id, per-reservation `owner_id`, unique `fence_token`, `heartbeat_at` and `lease_expires_at`; startup and execution only recover expired/missing-lease reservations; an active reservation held by another bridge is preserved. State reload is authoritative (settled in-flight records removed; stale local snapshots cannot resurrect outbox events). POSIX uses `fcntl.flock`; Windows uses `msvcrt.locking`; absence of both fails closed. Reservation and settlement saves roll back in-memory state on persistence failure. State schema v2 accepts legacy v1.
- **TCB-F002/F003 (atomic budget + conservative failure settlement):** settlement checks the reservation owner/fence, removes only the owner's reservation, charges once, and rolls back on persistence error. Failed attempts still remove `_seen` to permit controlled retry and are charged per attempt.
- **TCB-F014 (idempotent replay):** restoring receipts populates `_seen` with the full receipt; replay is evaluated before history capacity checks; successful replay at full history capacity returns the original immutable receipt.
- **TCB-F022 (outbox):** every event carries a unique `event_id`; delivery claims are serialized through the durable state with claim expiry; receiver `EventDeduplicator` persists accepted ids; `DeduplicatingLedgerSink` provides at-most-once delivery to a receiver across restart/replay. Stale outbox snapshots are replaced from disk.
- **TCB-F015 (partial):** cooperative `ExecutionControl` exposes cancellation/deadline checks via `current_execution_control()`; timed-out executors receive cancellation. A non-cooperative Python daemon thread still cannot be forcibly terminated in-process; hard termination remains an isolated-worker requirement.
- **TCB-F024 (partial):** payload/result/history caps remain enforced. A true pre-allocation memory ceiling still requires isolated-worker/OS resource limits.

## Tests added

`kernel/compute/tests/test_bridge_stage36.py` — 8 regression tests covering active reservation preservation, expired-lease fencing, persistence rollback, replay after restart at full capacity, unique outbox ids/receiver dedup/no stale resurrection, concurrent outbox claim delivery once, cooperative cancellation context, and stale in-flight cleanup.

Local worker result: 27 tests run, 26 passed, 1 skipped (numpy integration unavailable on iPad worker). CI result is authoritative for Linux/numpy.

## Status boundary

Implementer evidence only. Independent acceptance remains **0/25 TCB findings**; no status here is an independent verdict. TCB-F015 and TCB-F024 remain partially remediated with the residual limitations above.

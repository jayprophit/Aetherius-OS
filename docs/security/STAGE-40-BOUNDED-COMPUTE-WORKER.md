# Stage 40 — Linux bounded trusted compute execution

Baseline: Aetherius-OS master 6dd6b9c3c0d3ad8a4bf5d615e82990f4dc031a8b.

TCB-F015 and F024 still had real residuals: a timed-out Python daemon thread can
continue executing, and result limits after allocation cannot bound memory. A
new explicit policy mode supplies a real, separately killable Linux subprocess
for the built-in binary, ternary and quantum simulator kernels.

## Use

```python
from aetherius_kernel.bridge import TriComputeBridge, SecurityPolicy, ComputeTask

bridge = TriComputeBridge(
    SecurityPolicy(require_isolated_execution=True,
                   worker_memory_bytes=512 * 1024 * 1024),
    registration_authority=qualified_owner_registration_authority,
)
bridge.register_isolated_defaults()
receipt = bridge.execute(ComputeTask("example-1", "binary", "dot", {
    "weights": [1, 0, 1], "activations": [1, 1, 0],
}))
```

Provide the existing owner-approved registration authority; the example
deliberately does not grant arbitrary registration.

The bridge's existing budget reservation, conservative failure settlement,
receipt history, policy binding, durable state, fencing and ledger outbox
remain authoritative. Isolated mode rejects arbitrary registered callbacks,
never falls back to threads, and fails closed where Linux resource limits are
unavailable. Fixed worker IDs preserve scope (native host binary, simulated
ternary and simulated quantum). It uses a clean interpreter environment,
fixed code path, bounded JSON request/response with request digest,
implementation file digest, and a private temporary working directory.
RLIMIT_AS/CPU/FSIZE/CORE are installed before importing NumPy and kernels.
Deadline includes child execution and reference validation; cancellation or
timeout kills the worker process group and reaps the direct process.
No pickle or task-supplied command/import is accepted.

## Qualification and residual boundaries

- Real child binary/ternary/quantum execution and reference validation.
- Real child kill and reap, cancellation, allocation ceiling and output cap.
- Durable replay and failure accounting; isolated policy cannot reopen as
  legacy default policy.
- Quantum oracle residual: reversed measurement bitstrings previously passed
  because the oracle accepted both endiannesses. NaN states could also bypass
  floating comparison. Tests reject both.
- Linux only; no hostile-plugin privilege/filesystem/network sandbox claim.
  These fixed trusted workers run as the calling OS user. Third-party code,
  other OS limits, distributed workers and native privileged kernel integration
  remain separate qualifications. Parent-side task preparation and legacy host
  callbacks are not resource-isolated. Existing legacy default policy digest
  behavior is preserved; production consumers must opt in. No physical QPU
  or ternary processor claim. No independent acceptance implied.

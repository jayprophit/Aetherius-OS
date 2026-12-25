# Stage 34 — Tri-Compute Bridge hardening (TCB-F001..TCB-F025)

Implementer remediation of Kai's 25 static-review findings on `kernel/compute/aetherius_kernel/bridge.py`
(baseline `fdfbe4db`). Register: `docs/security/tcb-findings.v1.json`.

Key changes: strict SecurityPolicy validation; atomic budget reservation and conservative failure charging;
authenticated backend registration and hardware evidence requirement; enforced task constraints; mandatory
strict validators with exact binary/ternary/quantum oracles; immutable tasks/results/history; canonical
provenance bound to backend version/executable digest/policy digest; idempotent task replay; deadline and
cancellation handling; sanitised errors; monotonic timing; budget-aware advisory routing; explicit quantum
program requirement; dynamic health probes; durable state; ledger hook; bounded payload/result/history;
removed automatic hardware preference.

Verification: local stub-package run of pure-Python tests 10 passed + 1 numpy integration test skipped on iPad;
CI Linux x64/ARM64 kernel compute tests with numpy execute the integration test. No independent acceptance claimed.

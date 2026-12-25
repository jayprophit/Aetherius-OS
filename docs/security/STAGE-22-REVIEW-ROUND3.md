# Stage 22 — AUDF independent review round 3 (AUDF-F042..AUDF-F046)

Status: **5 residual findings reproduced against the round-2 remediation
(`f92b8083d60a6569309efb894a798baa834f98ae`); remediations and regression tests
implemented; independent acceptance still 0/46.**
Reviewed baselines: `43e4b3777645894d887adef0378dea50435286e0` (Stage 21) and
`f92b8083d60a6569309efb894a798baa834f98ae` (Stage 22 round 2).

## 1. What was verified

* Round-2 code and suite fetched from `f92b808`: protocols 5/5, fabric 11/11,
  security round 1 28/28, security round 2 13 (12 pass, 1 fork test skipped on
  iPad). Existing suites remained green after this round's changes.
* Candidate findings from my earlier review (F029–F041) are present and fixed in
  round 2: descriptor capability map frozen (`FrozenDict`), private `_services`
  with read-only snapshot, transactional persist-before-commit, fcntl file lock +
  reload on writes, finite clock, endpoint policy, proposed-record renewal
  authorisation, lease ceiling, SHA-256 file integrity, threaded/fork concurrency
  tests, and local HMAC primitives.
* Round 3 then probed the round-2 code independently; five residual weaknesses
  reproduced and were corrected in this batch.

## 2. New findings reproduced and remediated

| ID | Pri | Reproduced observation on `f92b808` | Remediation |
| --- | --- | --- | --- |
| F042 | P1 | After `a.revoke("svc")`, an already-open `ServiceDirectory b` still returned `svc` as trusted; a registration in one registry was invisible to another open registry | `discover()` and `ProtocolRegistry.get/list()` refresh from disk under the file lock before answering |
| F043 | P0 | Edited persisted `trust_state` to `trusted` and endpoint, recomputed the public SHA-256 digest, and the file reloaded cleanly | Optional `integrity_key` (>=16 bytes) switches registry/directory to HMAC-SHA256, verified in constant time and cross-checked for algorithm; unkeyed files rejected when a key is configured and vice versa |
| F044 | P0 | `http://127.1/x`, `http://0177.0.0.1/x`, `http://127.0.1/x`, `http://0x7f.0.0.1/x`, `http://100.64.0.1/x` and `http://intranet/x` were accepted | Reject non-canonical numeric labels (dotted decimal/hex/leading zeros), require `ip.is_global` for literals (covers CGNAT 100.64/10), reject single-label network hosts unless private networks are explicitly opted in |
| F045 | P1 | `FabricRouter(require_receipts=True)` with no `receipt_verifier` delivered with `receipt="attacker-string"` and `receipt_verified=False` | `_attempt_send` fails closed when receipts are required but no verifier is configured; delivery queues |
| F046 | P1 | `HmacReceiptVerifier` accepted a validly signed receipt whose `claim` was `"rejected"`; router reported `delivered`/`receipt_verified=True` | Verifier enforces `expected_claim` (default `"delivered"`); other claims are rejected |

All five are mapped to regression tests in `tests/test_audf_review_round3.py`.

## 3. Status corrections to the round-2 register

* **AUDF-F041 (P0) is not remediated.** The HMAC-SHA256 classes added in round 2
  are symmetric local-qualification primitives; they do not qualify production
  cryptographic callbacks, public-key trust or an authenticated remote receipt
  authority. `audf-findings.v1.json` now marks F041
  `partially_remediated_external_dependency`.
* **AUDF-F039** remains `remediated_with_residual_pending_independent_acceptance`:
  keyed integrity is now available and closes the tamper path when configured,
  but the default unkeyed digest only detects corruption (F043).
* **AUDF-F036** remediation was incomplete until the F044 hardening (see above).

## 4. Verification evidence

* Local iPad (Python 3.14, stdlib only): 62 tests across five modules;
  61 executed and passed, 1 forked-process test skipped because iOS denies
  `fork()`. Threaded concurrency tests (barrier, 8 shared-instance and 6
  separate-instance writers) execute and pass locally; fork tests run in CI.
* CI: `tests/test_audf_review_round3.py` added to `ci.yml` (`audf-tests`) and
  `consolidation-validation.yml` on branch
  `stage22/audf-review-round3-2026-12-25`; dispatch/result recorded separately.
* Register: `docs/security/audf-findings.v1.json` now 46 findings
  (43 remediated pending independent acceptance, 2 remediated with residual,
  1 partially remediated external dependency).

## 5. Requirement mapping (existing IDs only)

Mapped to existing records in `src/programme/requirements.json`; no duplicate
requirement IDs created.

* F042: REQ-p17-owned-state, REQ-p24-service-orchestrator, REQ-p27-network-hierarchy
* F043: REQ-p17-owned-state, REQ-p16-evidence-traceability, REQ-p25-supply-chain
* F044: REQ-p27-network-hierarchy, REQ-p21-sandbox-runners, REQ-p24-service-orchestrator
* F045: REQ-p19-independent-review-gate, REQ-p27-degraded-link, REQ-p17-verification-continuity
* F046: REQ-p27-degraded-link, REQ-p16-evidence-traceability, REQ-p19-skill-packages

The 620-record baseline cited in Stage 21 (`jayprophit/Aetherius_One`
`registry/REQUIREMENT_CROSSWALK.json`) is still not present on the accessible
`Aetherius_One` default branch (404; 38 files at HEAD). The 620 mapping remains
blocked and open.

## 6. Residual risk and next executable tasks

1. Run CI on `stage22/audf-review-round3-2026-12-25`; confirm the three fork
   tests (round 2 + round 3 inheritance) execute on Linux and pass.
2. Independent acceptance of F001–F046; do not count F041 or the unkeyed F043
   default as closed.
3. Qualify a production public-key verifier and an authenticated remote receipt
   authority for F041 (external dependency).
4. Require `integrity_key` in deployments that persist `trusted` state, and
   plan migration for existing unkeyed state files.
5. Transport adapters must still enforce egress controls (DNS rebinding,
   redirects); the endpoint policy is a registry-level control only.

## 7. Knowledge infrastructure and other tracks

Obsidian, Graphify, Hive Mind, external competitor research, Linux workers and
benchmark execution are not available in this iPad workspace. No
synchronisation, benchmark or competitor record is claimed. Machine-readable
findings and this report are the durable evidence produced by this stage.

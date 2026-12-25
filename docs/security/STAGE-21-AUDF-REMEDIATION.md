# Stage 21 — AUDF security remediation (AUDF-F001..AUDF-F028)

Status: **implementer-remediated, CI pending at the time of writing, independent acceptance 0/28**.
Baseline revision: `jayprophit/Aetherius-OS` `3038d9baf62d60059985f8d17a2a8a155ea386f5`
(branch `consolidation/master-integration-2026-12-25`).

## 1. What was reproduced before remediation

An in-process reproduction harness exercised the two baseline modules
(`tools/audf_protocols.py`, `tools/audf_fabric.py`) and observed **28 of 28**
registered weaknesses. Evidence:

* `audit/` report artefacts outside the repository (session workspace):
  `evidence/stage21/audf-findings-reproduction-baseline.json`
* Machine-readable finding register: `docs/security/audf-findings.v1.json`

Every finding records: identifier, severity, title, baseline observation, remediation
area, regression test and verification status. None are closed for independent acceptance.

## 2. What changed

### `tools/audf_protocols.py`

| Finding | Remediation |
| --- | --- |
| F001 | `UpdatePolicy` (threshold, allowed signers, unique key accounting) supplied independently of the manifest; manifest threshold conflicts rejected. |
| F002 | `ServiceDirectory.register(rec, authorizer=...)` requires an authenticated authority that decides the stored trust state. |
| F007/F008 | Expiry required by default; finite-number validation for expiry, issued_at, trusted time and leases; lifetime bound. |
| F009 | Rollback/downgrade protection via `current_version` / `minimum_version`. |
| F010 | `verify_artifact_bytes` compares sha256 of actual artifact bytes; required by default policy. |
| F015 | Endpoint allowlist, length bound, no credentials/control characters. |
| F016 | Authenticated `revoke` and `renew` with authority decide. |
| F019 | Per-version `capabilities_by_version`; negotiation intersects capabilities at the selected version. |
| F020 | Canonical-only semantic version regex (no leading zeros/extra components). |
| F024 | Mandatory service leases; discovery filters expired records. |
| F028 | Durable `ProtocolRegistry` / `ServiceDirectory` with atomic writes and validated reload. |

### `tools/audf_fabric.py`

| Finding | Remediation |
| --- | --- |
| F003 | Offline/local-only modes never deliver queued events. |
| F004 | Preferred adapters cannot bypass required capability matching. |
| F005 | Queued events re-verified and re-authorised before delivery; missing authorizer blocks, denial dead-letters. |
| F006 | `require_signature=True` by default; `import_remote` always requires a configured verifier. |
| F011 | Outbox and dead-letter queues persisted to versioned atomic state file, reloaded on restart. |
| F012 | Deep-frozen event payloads (`FrozenDict`/`FrozenList`); mutation raises `TypeError`, IDs stay stable. |
| F013 | Persist-before-commit append: failed writes leave memory untouched. |
| F014 | Thread + advisory file lock, refresh-from-disk under lock, cross-instance replay rejection. |
| F017 | `attenuate_grant` verifies the parent grant; `verify_delegation_chain` validates linkage, abilities and caveats. |
| F018 | CRDT clock bounds (`clock` + `max_future_skew`), finite timestamps. |
| F021 | Capability and routing inputs validated before storage. |
| F022 | Ineffective `and False` branch removed; explicit `_candidates` routing policy. |
| F023 | Event size, queue depth, dead-letter, store and CRDT capacity bounds. |
| F025 | Tombstone deletion with deterministic merge (`LWWMap.delete`, `keys()`). |
| F026 | Optional mandatory/verified delivery receipts (`require_receipts`, `receipt_verifier`). |
| F027 | Exponential backoff with `next_attempt_at` scheduling and bounded attempts. |

## 3. Tests

* `tests/test_audf_protocols.py` — 5 tests
* `tests/test_audf_fabric.py` — 11 tests
* `tests/test_audf_security.py` — 28 finding-mapped regression tests
* CI: new `audf-tests` job in `.github/workflows/ci.yml`; consolidation workflow extended.

Local execution (iPad, Python 3, stdlib only): 44/44 passed (implementer evidence only).

## 4. Competitive references consulted

The remediation follows established mechanisms (not code copied) from TUF/Uptane
(trusted update metadata, rollback/expiry), UCAN-style delegation chains, Automerge/Yjs
tombstone CRDTs, SQLite-style transactional durability and standard backoff queues.
No third-party code was vendored; modules remain stdlib-only.

## 5. Knowledge-system reconciliation (Track B/C/D)

The authoritative programme registries already exist in `jayprophit/Aetherius_One`
(`registry/WORK_PACKAGES.json`, `REQUIREMENT_CROSSWALK.json`, `RESEARCH_CANDIDATES.json`)
and the OS repository has `docs/GAP-ANALYSIS-REGISTRY.*`. This stage registered
**WPK-H** in the Aetherius ONE work-package registry rather than creating a competing
TODO system.

Blockers recorded honestly:

* Obsidian vault, Graphify installation and external competitor corpora are **not
  present in the iPad session workspace**; no claim of sync/query is made.
* Independent acceptance remains **0/620** requirements and **0/28** AUDF findings.
* No benchmark or competitor benchmark was executed in this stage.

## 6. Remaining work

* Independent review (Kai) of the 28 remediations and the 44 tests.
* CI verification at the published revision (recorded separately after dispatch).
* Requirements crosswalk mapping from WPK-H findings to the 620 baseline records.
* Real cryptographic verifier/authorizer implementations supplied by qualified adapters
  (this stage only enforces the trust boundaries and fail-closed contracts).

# Stage 22 — AUDF review round 2 (AUDF-F029..AUDF-F041)

Status: implementer-remediated, CI pending at time of writing, independent acceptance **0/41**.
Baseline reviewed: `jayprophit/Aetherius-OS` `43e4b3777645894d887adef0378dea50435286e0`.

## Reproduced candidate findings

Twelve runtime-observable weaknesses and one test-quality finding were reproduced
against the 43e4b377 source (see `evidence/stage22/audf-round2-baseline-reproduction.json`
in the session workspace; F040 concerns the quality of the prior concurrency test).

| Finding | Area | Remediation |
| --- | --- | --- |
| F029 | Descriptor immutability | `capabilities_by_version` frozen into an immutable mapping; caller mutation has no effect. |
| F030 | Service state privacy | `ServiceDirectory` state moved to `_services`; `services` returns a read-only `MappingProxyType` snapshot. |
| F031/F032 | Transactional persistence | Protocol registry and service directory persist the candidate state before committing memory; save failures roll back. |
| F033/F034 | Cross-process safety | Registry/directory mutations take a thread lock plus POSIX advisory file lock and reload remote state before writing; multi-process test runs where `fork` is permitted (Linux CI). |
| F035 | Clock validation | `_now()` rejects NaN, infinity, negative, boolean and non-numeric clock values. |
| F036 | Destination policy | `EndpointPolicy` blocks loopback/private/link-local/multicast/reserved/unspecified IP destinations, localhost/local/metadata hostnames, ambiguous numeric hosts and embedded credentials; explicit allowlist or private-network opt-in available. |
| F037 | Renewal authorisation | Renewal authorizer receives the proposed record containing the new lease. |
| F038 | Lease bounds | `max_lease_seconds` enforced on registration and renewal. |
| F039 | Persisted integrity | Registry and directory files carry SHA-256 integrity digests; reload validates digest, schema, fields, endpoints, leases and capability/version consistency. |
| F040 | Concurrency tests | New genuine thread test (8 threads, barrier, 80 events) and fork-based multiprocess test for event store and directory. |
| F041 | Local authentication primitives | Added stdlib HMAC-SHA256 `HmacEventAuthenticator` and `HmacReceiptVerifier` (constant-time compare) with router integration. Public-key trust and remote receipt infrastructure remain an explicit external qualification dependency. |

## Tests

- `tests/test_audf_security_round2.py` — 13 finding-mapped tests (12 pass locally on iPad, multiprocess test skipped because `fork` is not permitted; expected to run on Linux CI).
- Existing suites remain green locally: protocols 5, fabric 11, security round 1 28.
- Total local: 57 tests (56 executed, 1 platform-skipped).

## Boundaries

- No production cryptography, public-key verification, live network transports or remote receipt
  infrastructure is claimed; the HMAC primitives are symmetric local-qualification primitives only.
- Independent acceptance remains pending; requirement mapping to the 620 baseline is still outstanding.

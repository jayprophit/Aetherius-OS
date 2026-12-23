# Aetherius OS — AI handoff TODO list (2026-12-23)

## Built and tested
- 145+ app slices? See `apps/TODO_APPS.md`; 5 new slices on 2026-12-23: `aetherius-jobs`, `aetherius-events`, `aetherius-travel`, `aetherius-property`, `aetherius-legal` (domain core + tests; CI tests pending).
- Shared service registry/ports, `ServiceRegistry` truthful UI, runtime protocol layer, secret scans, static Pages, registries.

## Built in latest pass (2026-12-23)
- [x] Map and Test Estate workflow `51311191087` success: 17 stdlib test files/90 cases, registry/fork/research validators, kernel pytest, npm typecheck, root Vitest, all app-slice tests; generated `docs/architecture-map/ESTATE-ARCHITECTURE-MAP.md/.json` at commit `14f3f03` (145 apps/63 tools/12 imports/6 registries; 9 unpopulated layers explicit).
- [x] Estate architecture mapper + full test workflow: scans apps/tools/tests/imports/kernel/registries to 17 layers, writes docs/architecture-map, runs Python stdlib tests, registry/fork/research validation, kernel pytest, typecheck, root Vitest and all app-slice tests. Structural mapping only; uncovered layers explicit.
- [x] Executable architecture registry crosswalk (`tools/architecture_registry.py`, 5 tests): 17 layers, 9 profiles, 29 proposed namespaces, requirement coverage per namespace/layer and uncovered namespace gating (no phantom completion).
- [x] Ecosystem governance gates (`tools/ecosystem_governance.py`, 7 tests): L0–L7 requirement records with evidence-required validation, separate completion metrics, canonical single-owner authority registry and fail-closed release gate. Oversight machinery only; not 620/620 implementation.
- [x] Athena athletics app slice: `apps/aetherius-athena-athletics` with 20 drills from Batches 24–25, safety/tracking fields, search/plan/log core and 4 tests; workflow run `51306170029` passed; images/audio not downloadable and Calisthenics/remaining batches remain uningested.
- [x] Ingested owner-supplied **Master Aetherius Architecture & Requirements Registry** baseline: layers, deployment profiles, proposed canonical owners, 29 proposed requirement namespaces, lifecycle/evidence fields and owner decisions pending. No numeric IDs allocated; 620/620 remains target, not verified progress.
- [x] Aetherius app slices for LedgerLands + football-card-game: `apps/aetherius-ledgerlands` (3 tests) and `apps/aetherius-football-card-game` (4 tests); full product source already tracked in `apps/LedgerLands` / `apps/football-card-game`; catalogue 150 directories/142 slices; workflow `51297297893` green.
- [x] Absorption deletions recorded: 12 legacy repos deleted after safe snapshots/reports verified (404); LedgerLands + football-card-game tracked in apps/ and Architecture of Shadows PDF/EPUB tracked in books/ (commit 410d1a400e49; catalogue + build/todo reports regenerated; workflow 51290553949 passed). See `docs/ABSORPTION-DELETION-RECORD-2026-12-23.md`.
- [x] Legacy absorption snapshot: 12 old repositories safely imported to `legacy-imports/<repo>/` (6,767 files, 508 exact duplicate-content groups catalogued; env/cache/private/secret-shaped files excluded). Per-repo `docs/absorbed/<repo>/ABSORPTION-REPORT.md`, dedupe report, licence notices and QVA reference-only note added. Source commits/SHAs pinned; not wired into builds.
- [x] Token refresh retry: all 12 previously token-blocked legacy repos received shared data/governance/onboarding/comms/mesh/smart-network/AI-protocol policies; Poietek and Universal-Bridge fork intake/provenance manifests pushed (11/11 target project repos synced). See `docs/LEGACY-REPO-POLICY-SYNC-2026-12-23.md` and `docs/FORK-INTAKE-SYNC-STATUS.md`.
- [x] Per-project fork intake: all 353 forks assigned uniquely across 11 projects; `docs/FORK-INTAKE.md` + `docs/FORK-INTAKE.json` placed in each target project repository, plus `docs/FORK-INTAKE-INDEX.*` and `tools/verify_fork_intake.py` in Aetherius-OS. Routing only — no upstream code imported without licence/security verification.
- [x] Private Nostr-style envelope: secp256k1 ECDH + ChaCha20 + HMAC-SHA256 (`tools/private_nostr_envelope.py`, 4 tests) — real local encryption; **not certified NIP-44 v2 byte-compatible**; no keys stored/published.
- [x] Unified Resource Fabric simulation (`tools/resource_fabric.py`, 5 tests): compute/memory/storage/energy/time/budget allocation, capability/permission gates, priority, rollback/accounting.
- [x] Microkernel/OS mechanism simulation (`tools/os_kernel_sim.py`, 5 tests): capability syscalls, paged memory, IPC, filesystem, scheduler, checkpoint/tamper rejection.
- [x] Metacognition in Genesis-Model (`metacognition.py`, 5 tests): calibration, abstention, active learning, contradiction detection, reflection/adversarial review.
- [x] AI model/learning registry (`tools/ai_model_registry.py`, 5 tests): 57 model types, 43 learning paradigms, statuses, SPEC_REQUIRED owner terms (vial learning/no content learning). Catalogue only, no trained weights.
- [x] AI protocol engine (`tools/generative_protocols.py`, 6 tests): 25 protocols; 11 local baselines with valid PNG/WAV/GIF/DXF/STL/text/email/code/plan/summary/classify artifacts; contract-only protocols return MODEL_REQUIRED. No live model.
- [x] Mesh network simulation (`tools/mesh_network.py`, 6 tests): multi-hop opaque relay, fragmentation/reassembly, alternate quality routes, duplicate/TTL protection, store-and-forward offline buffer flush, E2E envelope test. Simulated only.
- [x] Smart network controller (`tools/smart_network.py`, 6 tests): scored profiles balanced/realtime/bulk/emergency/low_power/private, trust/payload/eligibility gates, circuit breaker/failover, offline queue flush, dynamic metrics. Simulated only.
- [x] Multi-transport encrypted communication service (`tools/communication_service.py`, 8 tests): E2E public-key messaging/attachments/groups, call signalling and per-frame encrypted call media, simulated WiFi/BT/cellular/satellite/internet/mesh routing with fallback and offline queue. Transports simulated; envelope not audited/NIP44-certified.
- [x] Encrypted private-message service (`tools/private_message_service.py`, 5 tests): ciphertext-only envelopes via injected cipher, simulated relay delivery, inbox/read/thread/delete, no plaintext stored, live=false.
- [x] Governance/KYC/no-KYC/unrestricted policy engine (6 tests); onboarding payment-only Network ID (5 tests); chain/Nostr router (6 tests); cross-chain consensus sim (4 tests).

## Not built / next
- [ ] Onboarding/Network ID simulation built (5 tests): unique AI permit + username + OS binding + gov-ID commitment -> payment-only Network ID; TODO real device attestation, onboarding UI, authorised KYC provider/government-ID integration, encrypted permit registry, legal review.
- [ ] Governance policy engine built (6 tests): restricted/standard/unrestricted + KYC/no-KYC + consensus + hard invariants; still TODO: real KYC provider, jurisdiction rule packs, on-chain governance contracts, legal review.
- [ ] Implement decentralised data policy across every app: persistent data only chain or Nostr; private actions require NIP-44 encryption (currently blocked/not plaintext); local cache/outbox ephemeral only; no central app DB.
- [ ] Cross-chain consensus end goal (ordos.io-inspired, improved): simulation prototype exists (4 tests), no live chains/contracts/wallets; audit ordos.io, specify BFT/bridge/finality/reorg, implement real attestations on testnet after security/legal gate.
- [ ] Build UI + backend/API + persistence adapters for every app slice listed in `apps/TODO_APPS.md` (domain cores are not complete apps).
- [ ] Implement vertical slices for all 1835 platform features (`docs/audit/MASTER-REGISTRY-EXT-032-072.*`) — currently registered, all Unverified.
- [ ] Obtain missing individual feature names for OS categories GMR-073–112 (1535 declared, detail rows not supplied); implement OS features (boot/kernel/drivers/settings/security/accessibility etc.).
- [ ] Build all 112 Aetherius OS innovation entries GMR-113–126 (currently Proposed).
- [ ] Real local stack activation on Linux/VPS/Crabbox (Docker/Node unavailable on iPad): run `tools/estate_activation.py --live`.
- [ ] Finish native OS architecture: bootable image, hybrid microkernel, binary/ternary/quantum compute fabric, drivers, filesystem, networking; currently architecture/simulations only.
- [ ] Wire app slices to shared `platform_services` semantics and App Store distribution/update/signing.
- [x] Added `.github/workflows/apps.yml` (Node 24) running `typecheck:apps` + `test:apps` for every app slice; verify it green in Actions, then fix any slice failures it reports.
- [ ] Accessibility, security/privacy review, external providers only with approved credentials.

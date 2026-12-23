# Aetherius OS — AI handoff TODO list (2026-12-23)

## Built and tested
- 145+ app slices? See `apps/TODO_APPS.md`; 5 new slices on 2026-12-23: `aetherius-jobs`, `aetherius-events`, `aetherius-travel`, `aetherius-property`, `aetherius-legal` (domain core + tests; CI tests pending).
- Shared service registry/ports, `ServiceRegistry` truthful UI, runtime protocol layer, secret scans, static Pages, registries.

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

# Unified Ecosystem Gap Register (owner-supplied audit ingestion)

**Date:** 2026-12-23 · **Status:** working gap register derived from the owner-pasted Athena audit conversation. Not an independent certification.

Historical audit figures — **19/620 requirements mapped (3.06%)** and **379 reported passing tests** — are retained as historical and **not claimed as current verified measurements**.

## Canonical ownership (recommended)

| Capability | Authoritative project |
|---|---|
| os and apps | **Aetherius-OS** |
| orchestration | **Aetherius-One** |
| transitional harness | **Pi-Agent** |
| identity organism | **Genesis (Organism)** |
| model | **Genesis-Model** |
| personality embodiment | **Genesis-Human** |
| external actions permissions | **Agent-Bridge** |
| agent communication | **Hive Mind shared component** |
| development interface | **IDE-Workspace** |
| scientific materials | **MAT** |
| music hardware | **Universal-Bridge** |
| distribution | **Aetherius-Store** |

## Gap items

| ID | Severity | Gap | Recommended owner | Action |
|---|---|---|---|---|
| GAP-C1 | critical | Overlapping execution/governance authority | Agent-Bridge | Define versioned authority contracts; Agent-Bridge sole execution/approval boundary; Pi-Agent/Aetherius One/Genesis call through it. |
| GAP-C2 | critical | No demonstrated complete integrated ecosystem release | Aetherius-One | Prove one authorised end-to-end task through OS/ONE/Genesis/Bridge with evidence, verification and recovery. |
| GAP-C3 | critical | Requirements completion ambiguity (spec vs code vs tested vs verified) | Aetherius-OS | Maintain per-requirement fields: source ID, acceptance criteria, owner, files, commit SHA, tests, independent verification, integration evidence, limitations. |
| GAP-H1 | high | Repository consolidation/absorption incomplete | Aetherius-OS | Continue absorption with provenance; 12 old repos snapshotted/deleted and 353 forks routed/provenance-ingested; Genesis/Pi-Agent/IDE/hive consolidation remains. |
| GAP-H2 | high | Historical Genesis architecture conflict | Genesis-Model | Reconcile canonical Genesis Organism/Model/Human roles and legacy Genesis repo without discarding unique code/research. |
| GAP-H3 | high | Mobile-first deployment gap | Aetherius-OS | Replace Windows/PowerShell-only setup paths with browser/iPad/Android/desktop parity and test on device. |
| GAP-H4 | high | Licensing/dependency compatibility exposure | Aetherius-OS | Component-level licence inventory (AGPL/MIT/GPL/CC/proprietary); preserve legacy notices; no blind upstream code vendoring. |
| GAP-H5 | high | Security verification gaps (isolation, secrets, devices) | Agent-Bridge | Threat model, secret scan, sandbox/worker isolation tests, permission tests and independent assessment. |
| GAP-H6 | high | Product breadth exceeds functional depth | Aetherius-OS | Define acceptance criteria per app; distinguish domain-core tests from UI/backend/persistence/device integration. |
| GAP-M1 | medium | Historical conversation/research traceability | Aetherius-OS | Ingest owner-pasted conversation text/images with provenance; await ChatGPT export for exhaustive coverage. |
| GAP-M2 | medium | Owner-gated infrastructure | owner | GPU/CUDA, Supabase/Firebase, KMS/KYC, app signing and live chain/Nostr require owner credentials/approval. |

## Recommended engineering order

1. Recover/reconcile estate inventory and provenance
2. Complete Agent-Bridge execution boundary
3. Consolidate Pi-Agent into Aetherius One
4. Complete browser-accessible IDE
5. Integrate Genesis Organism/Model/Human with shared comms
6. Demonstrate first integrated authorised release
7. Shared application infrastructure
8. Expand OS applications
9. Native OS distribution and device certification
10. Independent research programmes

## Evidence links already in Aetherius-OS

- `docs/FORK-ABSORPTION-MAP.md` + `docs/FORK-PROVENANCE-INDEX.md` — 353 forks routed/provenance ingested (not vendored).
 - `docs/ABSORPTION-DELETION-RECORD-2026-12-23.md` — 12 old repos safely snapshotted and deleted.
 - `docs/APP-SLICES-LEDGERLANDS-FOOTBALL.md` — product apps and first-party slices.
 - `docs/KERNEL-HAL-PREFLIGHT.md` — fail-closed HAL + arm64 CI.

This register intentionally keeps acceptance criteria, implementation evidence and independent verification separate per the audit recommendation.

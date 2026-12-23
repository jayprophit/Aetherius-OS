# Absorption report — `aetherial-platform`

**Date:** 2026-12-23
**Source commit:** `a5cf8945b807fcd3e4b32641149a15c24c2acc0f`
**Licence:** MIT
**Language:** TypeScript
**Status:** ABSORBED_SNAPSHOT_NOT_BUILD_WIRED

## Role and result

Unified social, e-commerce, e-learning, AI, blockchain and IoT platform

Full-stack TypeScript reference implementation; archived source snapshot.

## Canonical destination in the current estate

Aetherius-OS `apps/` catalogue + `apps/app-kit` platform substrate; `tools/app_chain_nostr_integration.py`; `docs/DECENTRALISED_DATA_POLICY.md`.

## Preservation

- Full safe source snapshot: `legacy-imports/aetherial-platform/` (**1255 files**, 19,782,621 bytes).
- Snapshot manifest: `legacy-imports/aetherial-platform/_ABSORPTION.json`.
- Excluded at import: **1** files — `.env`/env files, caches, compiled `.pyc`, private logs/data and credential-shaped content are intentionally not copied.
- Exact duplicate-content groups across all legacy imports are catalogued in `legacy-imports/INDEX.json` and `docs/absorbed/DEDUP-REPORT.md`.

## Licensing and handling

- Original licence notice is retained inside `legacy-imports/aetherial-platform/` where present; it is not relicensed by this absorption.
- The repository is archived for history/reference and is **not automatically wired into the Aetherius-OS build**; any code reuse requires review, tests and licence compliance.
- No secrets, raw government IDs, private keys, wallet keys or live credentials are included.
- High-risk autonomous execution/payment/custody/robotics capabilities remain owner/legal/security gated.

## Deletion gate

Source repository may be deleted from GitHub only after:
1. snapshot commit exists in Aetherius-OS;
2. snapshot manifest and source head SHA match;
3. owner has approved deletion (owner instruction 2026-12-23);
4. de-duplication record is present.

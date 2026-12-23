# Absorption report — `Veyra`

**Date:** 2026-12-23
**Source commit:** `a0a7abede0096f637367c9a732ee7d59e13f8764`
**Licence:** MIT
**Language:** Python
**Status:** ABSORBED_SNAPSHOT_NOT_BUILD_WIRED

## Role and result

Enterprise AI/service platform prototype

Python/TypeScript repository; archived source snapshot with caches removed.

## Canonical destination in the current estate

Genesis-Model foundation modules; Aetherius-OS `docs/AI_MODELS_AND_PROTOCOLS.md`; Agent-Bridge policy/execution boundary.

## Preservation

- Full safe source snapshot: `legacy-imports/Veyra/` (**1749 files**, 12,447,107 bytes).
- Snapshot manifest: `legacy-imports/Veyra/_ABSORPTION.json`.
- Excluded at import: **1238** files — `.env`/env files, caches, compiled `.pyc`, private logs/data and credential-shaped content are intentionally not copied.
- Exact duplicate-content groups across all legacy imports are catalogued in `legacy-imports/INDEX.json` and `docs/absorbed/DEDUP-REPORT.md`.

## Licensing and handling

- Original licence notice is retained inside `legacy-imports/Veyra/` where present; it is not relicensed by this absorption.
- The repository is archived for history/reference and is **not automatically wired into the Aetherius-OS build**; any code reuse requires review, tests and licence compliance.
- No secrets, raw government IDs, private keys, wallet keys or live credentials are included.
- High-risk autonomous execution/payment/custody/robotics capabilities remain owner/legal/security gated.

## Deletion gate

Source repository may be deleted from GitHub only after:
1. snapshot commit exists in Aetherius-OS;
2. snapshot manifest and source head SHA match;
3. owner has approved deletion (owner instruction 2026-12-23);
4. de-duplication record is present.

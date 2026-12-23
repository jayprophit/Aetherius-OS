# Absorption report — `Aetherial`

**Date:** 2026-12-23
**Source commit:** `bbd40135d83f8a0d7244a0d31c57f2c8818c894a`
**Licence:** GPL-3.0
**Language:** Python
**Status:** ABSORBED_SNAPSHOT_NOT_BUILD_WIRED

## Role and result

Multi-facet platform prototype (GPL-3.0)

Python/TypeScript prototype; GPL-3.0 upstream licence preserved; archived source snapshot.

## Canonical destination in the current estate

Aetherius-OS apps/platform docs and reference modules; GPL-3.0 notice retained; not relicensed.

## Preservation

- Full safe source snapshot: `legacy-imports/Aetherial/` (**1621 files**, 16,488,001 bytes).
- Snapshot manifest: `legacy-imports/Aetherial/_ABSORPTION.json`.
- Excluded at import: **1** files — `.env`/env files, caches, compiled `.pyc`, private logs/data and credential-shaped content are intentionally not copied.
- Exact duplicate-content groups across all legacy imports are catalogued in `legacy-imports/INDEX.json` and `docs/absorbed/DEDUP-REPORT.md`.

## Licensing and handling

- Original licence notice is retained inside `legacy-imports/Aetherial/` where present; it is not relicensed by this absorption.
- The repository is archived for history/reference and is **not automatically wired into the Aetherius-OS build**; any code reuse requires review, tests and licence compliance.
- No secrets, raw government IDs, private keys, wallet keys or live credentials are included.
- High-risk autonomous execution/payment/custody/robotics capabilities remain owner/legal/security gated.

## Deletion gate

Source repository may be deleted from GitHub only after:
1. snapshot commit exists in Aetherius-OS;
2. snapshot manifest and source head SHA match;
3. owner has approved deletion (owner instruction 2026-12-23);
4. de-duplication record is present.

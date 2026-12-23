# Absorption report — `Niche_platform`

**Date:** 2026-12-23
**Source commit:** `4c861935fc107a9192be904ed04b5e0f92314be4`
**Licence:** AGPL-3.0
**Language:** JavaScript
**Status:** ABSORBED_SNAPSHOT_NOT_BUILD_WIRED

## Role and result

Multi-feature web platform (social, commerce, learning, jobs, blogs, chat)

TypeScript/Next.js prototype with caches excluded; archived source snapshot.

## Canonical destination in the current estate

Aetherius-OS `apps/` slices + app-kit; `docs/PLATFORM-LAYERS.md`; chain/Nostr data policy.

## Preservation

- Full safe source snapshot: `legacy-imports/Niche_platform/` (**271 files**, 1,987,399 bytes).
- Snapshot manifest: `legacy-imports/Niche_platform/_ABSORPTION.json`.
- Excluded at import: **15** files — `.env`/env files, caches, compiled `.pyc`, private logs/data and credential-shaped content are intentionally not copied.
- Exact duplicate-content groups across all legacy imports are catalogued in `legacy-imports/INDEX.json` and `docs/absorbed/DEDUP-REPORT.md`.

## Licensing and handling

- Original licence notice is retained inside `legacy-imports/Niche_platform/` where present; it is not relicensed by this absorption.
- The repository is archived for history/reference and is **not automatically wired into the Aetherius-OS build**; any code reuse requires review, tests and licence compliance.
- No secrets, raw government IDs, private keys, wallet keys or live credentials are included.
- High-risk autonomous execution/payment/custody/robotics capabilities remain owner/legal/security gated.

## Deletion gate

Source repository may be deleted from GitHub only after:
1. snapshot commit exists in Aetherius-OS;
2. snapshot manifest and source head SHA match;
3. owner has approved deletion (owner instruction 2026-12-23);
4. de-duplication record is present.

# Absorption report — `aetherium`

**Date:** 2026-12-23
**Source commit:** `21d758dd661a2bd70a7f85ffcd8a814ced257242`
**Licence:** MIT
**Language:** Python
**Status:** ABSORBED_SNAPSHOT_NOT_BUILD_WIRED

## Role and result

AI knowledge base and agent platform prototype

Python/TypeScript repository; archived source snapshot with caches/secrets scanned out.

## Canonical destination in the current estate

Aetherius-OS `docs/AGENT-COMMUNICATION-BRIDGE.md`; Genesis-Model `communication_bridge.py`; Agent-Bridge adapter layer.

## Preservation

- Full safe source snapshot: `legacy-imports/aetherium/` (**1460 files**, 14,200,784 bytes).
- Snapshot manifest: `legacy-imports/aetherium/_ABSORPTION.json`.
- Excluded at import: **79** files — `.env`/env files, caches, compiled `.pyc`, private logs/data and credential-shaped content are intentionally not copied.
- Exact duplicate-content groups across all legacy imports are catalogued in `legacy-imports/INDEX.json` and `docs/absorbed/DEDUP-REPORT.md`.

## Licensing and handling

- Original licence notice is retained inside `legacy-imports/aetherium/` where present; it is not relicensed by this absorption.
- The repository is archived for history/reference and is **not automatically wired into the Aetherius-OS build**; any code reuse requires review, tests and licence compliance.
- No secrets, raw government IDs, private keys, wallet keys or live credentials are included.
- High-risk autonomous execution/payment/custody/robotics capabilities remain owner/legal/security gated.

## Deletion gate

Source repository may be deleted from GitHub only after:
1. snapshot commit exists in Aetherius-OS;
2. snapshot manifest and source head SHA match;
3. owner has approved deletion (owner instruction 2026-12-23);
4. de-duplication record is present.

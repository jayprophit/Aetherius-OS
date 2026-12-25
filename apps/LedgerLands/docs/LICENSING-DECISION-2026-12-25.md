# LedgerLands licensing decision — 2026-12-25

- **Authority:** Jonathan Powell (repository owner) authorised Kai to make licensing decisions for owner-owned repository code and specifically to resolve the LedgerLands and Universal-Bridge licensing boundaries (Stage 29 owner authority, 2026-12-25).
- **Decision:** LedgerLands owner-original code is released under **AGPL-3.0-or-later**.
- **Scope:** only code for which the owner holds the necessary rights. Third-party dependencies retain their own licences and notices; no third-party code is relicensed.
- **Historical record:** prior proprietary notice preserved verbatim in `LICENSE-HISTORICAL-PROPRIETARY.md` and Git history.
- **Third-party obligations:** recorded in `THIRD-PARTY-LICENCE-INVENTORY.md` (31 direct dependencies plus lockfile-derived transitive licence counts). Distribution must include required third-party copyright/licence texts.
- **Repository changes:** `LICENSE.md` replaced active proprietary notice (dev branch); root `package.json` license set to `AGPL-3.0-or-later`; historical notice and inventory added.
- **Integration boundary:** LedgerLands stays a distinct application directory under Aetherius-OS `apps/LedgerLands`; merging the development branch into the canonical branch remains subject to separately recorded merge authorisation.
- **Acceptance:** licensing decision authorised; technical verification remains separate.

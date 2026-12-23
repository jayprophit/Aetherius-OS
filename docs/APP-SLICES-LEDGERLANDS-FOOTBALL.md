# LedgerLands and Football Card Game — Aetherius OS app integration (2026-12-23)

Both absorbed products are now tracked in Aetherius OS both as full product source and as first-party `@aetherius` app slices.

## Full product source (tracked)

- `apps/LedgerLands/` — 184 files, safe import manifest, original monorepo/API/UI/Prisma source retained.
- `apps/football-card-game/` — 230 files, safe import manifest, original UI/game/schema source retained.

## First-party Aetherius app slices

| Slice | Package | Domain core / tests |
|---|---|---|
| `apps/aetherius-ledgerlands` | `@aetherius/aetherius-ledgerlands` | Practice double-entry property ledger: role-gated funding, ownership transfer, overdraft rejection, balanced entries; 3 node:test cases |
| `apps/aetherius-football-card-game` | `@aetherius/aetherius-football-card-game` | Deterministic turn-based card match: energy/turn enforcement, seeded RNG, snapshot/restore, winner; 4 node:test cases |

Workflow `Add Project App Slices` passed (run `51297297893`, commit `3b5e8550d9fc`):
- both slice test suites passed,
- app catalogue regenerated to **150 directories / 142 @aetherius slices**,
- build and todo derived reports regenerated,
- catalogue/report gates passed.

## Honest boundaries

- Domain integration slices and safe source snapshots are tracked; full product UIs/backends/database migrations, online multiplayer, real-value GameFi and payment/custody features are not claimed complete and remain TODO/gated.
- Practice ledger uses integer practice units only; no real funds.

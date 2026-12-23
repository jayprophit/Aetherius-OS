# Aetherius Football Card Game

Aetherius OS integration slice for the absorbed **football-card-game** product (`apps/football-card-game`).

- Deterministic turn-based card match core (`attack`, `defense`, `chance`).
- Energy/turn enforcement, match completion, winner calculation.
- Snapshot/restore and deterministic seeded RNG tests.
- No online multiplayer or real-money wagering.

## TODO

- Connect the full React UI and AI coaching dashboard to the app shell
- Add online multiplayer over encrypted transport with approved backend adapters
- Replace toy card rules with reviewed game design and keep tests deterministic

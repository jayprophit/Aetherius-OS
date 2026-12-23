# Estate Structure and Absorption Plan

**Date:** 2026-12-23
**Scope:** the 28 starred repositories + Athena app alias. Unstarred learning repositories are outside this plan.

## Main projects (kept)

| Project | Role | Absorbs / receives |
|---|---|---|
| **Aetherius-OS** | OS shell, apps platform, kernel, cloud/security layers; owns `apps/Athena` | web/platform/quantum/engine/old assistant/old platform repos |
| **Aetherius_One** | Umbrella agent/OS identity | **Pi-Agent foundation (whole repo)**, IDE-Workspace integration, self-building-ai patterns |
| **Agent-Bridge** | Execution/runtime, tool policy, approvals, identity authority | all communication adapter policy paths |
| **Genesis-Model** | Canonical Genesis model/organism repository | duplicate `Genesis` repo, `hive-mind-rea-template` as agent communication bridge |
| **Materials-Atlas-Table-Codex---MAT** | Scientific materials atlas and generated book | kept standalone |

## Apps (kept standalone)

- **Universal-Bridge** — DAW/device/hardware bridge app.
- **Poietek** — music production suite / DAW app.
- **LedgerLands** — property-trading/practice-currency ledger app; absorbs CryptoMonopoly history.
- **Athena** — app inside `Aetherius-OS/apps/Athena` (no separate repo).
- **football-card-game** — football card game app.

## Book (kept standalone)

- **THE-ARCHITECTURE-OF-SHADOWS** — PDF/EPUB reference book and build scripts; not merged into app code.

## Structural changes requested

- **Pi-Agent → Aetherius One:** Pi-Agent is the foundation for Aetherius One; merge Pi-Agent into Aetherius_One, preserve provenance/CI/tests, then retire old Pi-Agent repo.
- **IDE-Workspace → Aetherius One + Aetherius-OS:** IDE UI merges into Aetherius_One workspace; host integration merges into Aetherius-OS; retire old repo after both pass.
- **hive-mind → Genesis:** merge into Genesis-Model as the **agent communication bridge** supporting 5+ agent communication languages/protocols, including Gobble (owner spec required), MCP, A2A, FIPA-ACL/KQML, AgentSpeak/Jason and ATSM. See `AGENT-COMMUNICATION-BRIDGE.md`.
- **Genesis duplicate → Genesis-Model:** Genesis is an older subset; verify remote trees, then delete old Genesis repo.
- **All other starred repos:** see `STARRED-REPO-ABSORPTION-MAP.md`; copy unique content into destination, dedupe, test, then delete old repo in a final batch.

## Deletion gate

No old repository is deleted until its destination contains the merged content, de-duplication is recorded, destination tests/CI pass, and the evidence commit is linked. Deletion is the final step.

See also: `FORK-ABSORPTION-MAP.md` for the 353 forks, `STARRED-REPO-ABSORPTION-MAP.md` for the 28 starred repositories, and `VERIFICATION-SNAPSHOT-2026-12-22.md` for test evidence.

# Canonical repository ownership

Updated 27 December 2026. The seven retained projects are Aetherius OS, Aetherius ONE, Genesis, Ergynth, Agent-Bridge, MAT and Hive Mind. Genesis owns Genesis-Model. The historical plan below is preserved for provenance only.

| Source | Canonical owner | Capability to preserve |
|---|---|---|
| IDE-Workspace | Aetherius OS | Standalone editor, build and development tools. Aetherius ONE consumes versioned interfaces. |
| Poietek | Aetherius OS | Audio production, project persistence and playback |
| Universal-Bridge | Aetherius OS | Hardware and DAW session interoperability, with its proprietary and legacy rights kept separate |

Standalone operation does not require keeping an original repository. Delete each original after verified functional absorption, recoverable preservation, licence and security checks, dependency cutover and independent qualification. The IDE workspace state module alone does not complete IDE migration.

The Verify absorption sources workflow checks the pinned public branches and tags by restoring a Git bundle. Its temporary artifacts must be preserved durably before retirement. Reconcile changes since the pin, LFS objects, submodules and GitHub-only records separately. A successful bundle restore does not establish runtime parity. Keep Universal-Bridge outside the AGPL distribution until the applicable rights and integration boundary are documented.

---

## Superseded plan from 23 December 2026

### Estate Structure and Absorption Plan

**Date:** 2026-12-23
**Scope:** the 28 starred repositories + Athena app alias. Unstarred learning repositories are outside this plan.

#### Main projects (kept)

| Project | Role | Absorbs / receives |
|---|---|---|
| **Aetherius-OS** | OS shell, apps platform, kernel, cloud/security layers; owns `apps/Athena` | Web-platform, aetherial-platform, Niche, self-building-ai, Veyra, Aetherial, aetherium, QVA-merged, Quantum-OS, VirtualAssistant, Crossplatform, aetherion-engine, GitHub-Markdown-Syntax; shared IDE and hive-mind bridge integration |
| **Aetherius_One** | Umbrella agent/OS identity | **Pi-Agent foundation (whole repo)**, IDE-Workspace integration, shared hive-mind communication bridge |
| **Agent-Bridge** | Execution/runtime, tool policy, approvals, identity authority | all communication adapter policy paths |
| **Genesis-Model** | Canonical Genesis model/organism repository | duplicate `Genesis` repo, `hive-mind-rea-template` as shared agent communication bridge |
| **Materials-Atlas-Table-Codex---MAT** | Scientific materials atlas and generated book | kept standalone |

#### Apps (kept standalone)

- **Universal-Bridge** — DAW/device/hardware bridge app.
- **Poietek** — music production suite / DAW app.
- **LedgerLands** — property-trading/practice-currency ledger app; absorbs CryptoMonopoly history.
- **Athena** — app inside `Aetherius-OS/apps/Athena` (no separate repo).
- **football-card-game** — football card game app.
- **IDE-Workspace** — standalone IDE, also part of Aetherius-OS and Aetherius One.

#### Book (kept standalone)

- **THE-ARCHITECTURE-OF-SHADOWS** — PDF/EPUB reference book and build scripts; not merged into app code.

#### Structural changes requested

- **Pi-Agent → Aetherius One:** Pi-Agent is the foundation for Aetherius One; merge Pi-Agent into Aetherius_One, preserve provenance/CI/tests, then retire old Pi-Agent repo.
- **IDE-Workspace → Aetherius-OS + Aetherius One + standalone IDE:** IDE is part of Aetherius OS and Aetherius One, and remains a standalone IDE. Its UI/workspace is shared into both main projects; the standalone IDE repository is not deleted while it remains a standalone product.
- **hive-mind → Genesis + Aetherius-OS + Aetherius One:** merge into Genesis-Model as the **agent communication bridge**, and make the same bridge a shared component in Aetherius-OS and Aetherius One; it supports 5+ agent communication languages/protocols, including Gobble (owner spec required), MCP, A2A, FIPA-ACL/KQML, AgentSpeak/Jason and ATSM. See `AGENT-COMMUNICATION-BRIDGE.md`.
- **Genesis duplicate → Genesis-Model:** Genesis is an older subset; verify remote trees, then delete old Genesis repo.
- **Web-platform, aetherial-platform, Niche, self-building-ai, Veyra, Aetherial:** all absorbed by **Aetherius-OS**.
- **aetherium, QVA-merged, Quantum-OS:** their `ABSORBED.md` material is absorbed/verified into **Aetherius-OS**.
- **All other starred repos:** see `STARRED-REPO-ABSORPTION-MAP.md`; copy unique content into destination, dedupe, test, then delete old repo in a final batch.

#### Deletion gate

No old repository is deleted until its destination contains the merged content, de-duplication is recorded, destination tests/CI pass, and the evidence commit is linked. Deletion is the final step.

See also: `FORK-ABSORPTION-MAP.md` for the 353 forks, `STARRED-REPO-ABSORPTION-MAP.md` for the 28 starred repositories, and `VERIFICATION-SNAPSHOT-2026-12-22.md` for test evidence.

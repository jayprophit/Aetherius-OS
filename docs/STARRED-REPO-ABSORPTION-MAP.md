# Starred Repository Absorption Map (28 starred repos + Athena alias)

**Generated:** 2026-12-23 · Scope: the **28 starred repositories** on `jayprophit` plus the Athena app alias inside Aetherius-OS. Unstarred learning repos are outside this map.

## Target estate structure

**Main projects (keep):**
- **Aetherius-OS** — the OS, shell, apps platform, kernel/cloud/security layers.
- **Aetherius_One** — the umbrella/agent OS; **Pi-Agent is part of its foundation** and is merged into Aetherius_One; IDE-Workspace is also part of Aetherius One.
- **Agent-Bridge** — execution/tool/policy/communication authority.
- **Genesis-Model** — Genesis model/organism; absorbs duplicate `Genesis`; receives `hive-mind-rea-template` as the agent communication bridge, shared with Aetherius-OS and Aetherius One.
- **Materials-Atlas-Table-Codex---MAT** — scientific atlas/data publication.

**Apps (keep standalone):** Universal-Bridge, Poietek, LedgerLands, Athena (inside `Aetherius-OS/apps/Athena`), football-card-game, and **IDE-Workspace as a standalone IDE** (also part of Aetherius-OS and Aetherius_One).

**Book (keep standalone):** THE-ARCHITECTURE-OF-SHADOWS.

## Merge / absorption rules

1. Merge or extract content into the destination; do not delete the old repo before the destination has the content and verification evidence.
2. De-duplicate: newer main project owns code/docs; old repo only supplies unique files/history/notes.
3. Preserve licence and provenance notices; copy licence alongside any code. Unknown/unclear licences are reference-only until reviewed.
4. Run the destination tests/CI; record what was copied and what was dropped as duplicate/stale.
5. Only then delete the old repo. Destructive deletion is the final step, never the first.

## Starred repo routing

| Repo | Role | Target | Action | Status | Analysis | Migration |
|---|---|---|---|---|---|---|
| `Aetherius-OS` | main_project | Aetherius-OS | KEEP_AS_MAIN | ACTIVE | OS shell, estate docs/registries, Athena app, kernel, apps and self-host layers. | Main destination for absorbed web/platform/quantum/engine repos; never deleted. |
| `Aetherius_One` | main_project | Aetherius_One | KEEP_AS_MAIN | ACTIVE | Umbrella programme / agent OS identity. | Receives Pi-Agent as foundation and IDE-Workspace integration; main destination for Aetherius One work. |
| `Agent-Bridge` | main_project | Agent-Bridge | KEEP_AS_MAIN | ACTIVE | Unified runtime, policy/approvals, tool execution, provider and device adapters. | Main execution authority; all agent communication adapters route identity/policy/audit through Agent-Bridge. |
| `Genesis-Model` | main_project | Genesis-Model | KEEP_AS_MAIN | ACTIVE | Genesis model/organism layer: tokenizer, model, tools, training, runtime, agent loop. | Receives duplicate Genesis repo and hive-mind communication bridge; canonical Genesis repository. |
| `Materials-Atlas-Table-Codex---MAT` | main_project | Materials-Atlas-Table-Codex---MAT | KEEP_AS_MAIN | ACTIVE | Scientific materials atlas, generated book/reader, validation suites. | Main scientific data project; keep standalone and linked from estate. |
| `Universal-Bridge` | app | Universal-Bridge | KEEP_AS_APP | ACTIVE | C++ / Windows / DAW / hardware session bridge app; proprietary licence retained. | Keep as app; no absorption into OS core. Cross-links with Poietek for audio workflows. |
| `Poietek` | app | Poietek | KEEP_AS_APP | ACTIVE | Music production suite / Studio DAW Station. | Keep as app; aetherion-engine audio concepts may be referenced but Poietek stays the DAW app. |
| `LedgerLands` | app | LedgerLands | KEEP_AS_APP | ACTIVE | Property-trading strategy / practice-currency ledger app derived from CryptoMonopoly. | Keep as app; absorbs CryptoMonopoly history; then old CryptoMonopoly repo becomes deletable. |
| `Athena` | app | Aetherius-OS/apps/Athena | KEEP_AS_APP_IN_AETHERIUS_OS | ACTIVE | No separate GitHub repo found; lives in Aetherius-OS/apps/Athena with health-related sibling app. | Keep as app inside Aetherius-OS; do not create a duplicate repository. |
| `football-card-game` | app | football-card-game | KEEP_AS_APP | ACTIVE | Football card game with chess-like movement (React/TS + design docs). | Keep as app; MIT licence added; no absorption into OS core. |
| `THE-ARCHITECTURE-OF-SHADOWS` | book | THE-ARCHITECTURE-OF-SHADOWS | KEEP_AS_BOOK | ACTIVE | Encyclopedia/reference book project with PDF/EPUB masters, Python build/verify scripts; not a software runtime. | Keep as standalone PDF/book project; references may be used in research but content stays in its repo. |
| `Pi-Agent` | merge_then_delete | Aetherius_One | MERGE_WHOLE_REPO_INTO_AETHERIUS_ONE | MIGRATION_REQUIRED | Mobile-first multi-agent environment, harness, skills, docs, research; foundation to build Aetherius One on. | 1) Move/merge harness+skills+extensions+docs into Aetherius_One; 2) preserve CI/tests and provenance; 3) verify links, tests, docs; 4) then delete old Pi-Agent repo. |
| `IDE-Workspace` | standalone_ide_and_embedded | Aetherius-OS + Aetherius_One + standalone IDE | KEEP_AS_STANDALONE_IDE_AND_EMBED_IN_TWO_MAINS | ACTIVE | Aetherius IDE UI/prototype, workspace app, bridge integration, references/prototypes. | Keep IDE-Workspace as the standalone IDE; also absorb/share its UI/workspace into Aetherius-OS and Aetherius_One. Do not delete the standalone IDE repository while it remains a standalone product. |
| `Genesis` | merge_then_delete | Genesis-Model | DEDUPE_INTO_GENESIS_MODEL | DEDUPE_READY_PENDING_FINAL_DELETE | Older duplicate of Genesis-Model; local diff showed Genesis files are a subset of Genesis-Model (Model has extra build/handoff/organism/human docs; both now carry same disclosure/licence). | Verify remote tree subset once more, then delete Genesis; keep Genesis-Model canonical. |
| `hive-mind-rea-template` | merge_then_delete | Genesis-Model + Aetherius-OS + Aetherius_One | MERGE_AS_SHARED_COMMUNICATION_BRIDGE | MIGRATION_REQUIRED | REA template, local Hermes/Ollama/OpenClaw stack, Obsidian vault, Grafana, knowledge DB, scripts. | Absorb/shared into Genesis as the agent communication bridge, and integrate the bridge into Aetherius-OS and Aetherius_One; implement 5+ language adapters; dedupe; verify all three destinations; then delete old hive-mind repo. |
| `VirtualAssistant` | absorb_then_delete | Aetherius-OS | ABSORBED_TO_AETHERIUS_OS | ABSORBED_COPY_COMPLETE_DELETE_READY | 5 files / 8.5KB: README, build.yaml, licence, disclosure; seed/placeholder. | Copy README/build intent into Aetherius-OS docs or apps/assistant notes; verify; then delete old repo. |
| `Crossplatform---multiplatform` | absorb_then_delete | Aetherius-OS | ABSORBED_TO_AETHERIUS_OS | ABSORBED_COPY_COMPLETE_DELETE_READY | 4 files / 11KB: README, LICENSE (CC0), build.yaml, disclosure; seed only. | Copy cross-platform architecture note into Aetherius-OS docs; verify; then delete old repo. |
| `Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai` | absorb_then_delete | Aetherius-OS | ABSORB_SELECTIVE_CODE_AND_BLUEPRINTS | MIGRATION_REQUIRED | 134 files / 612KB: 23 TSX + 17 JS + 12 TS + 75 txt blueprints for e-commerce/social/e-learning/jobs/blockchain/AI platform. | Extract useful modules/blueprints into Aetherius-OS apps or docs/legacy; run licence review; verify; then delete old repo. |
| `self-building-ai` | absorb_then_delete | Aetherius-OS | ABSORBED_TO_AETHERIUS_OS | ABSORBED_COPY_COMPLETE_DELETE_READY | 34 files / 50KB Python: public/private scaffold, scripts, devcontainer, CI workflow. | Absorb reusable self-building/autonomy patterns into Aetherius-OS; preserve MIT notice; verify; then delete old repo. |
| `aetherion-engine` | absorb_then_delete | Aetherius-OS | ABSORBED_TO_AETHERIUS_OS | ABSORBED_COPY_COMPLETE_DELETE_READY | 5 files / 54KB: DESIGN_SEED.md, README, licence/disclosure; video/graphics/audio/game engine design seed, NOT_STARTED. | Copy DESIGN_SEED.md into Aetherius-OS docs/media-engine or research; keep as reference only; verify; then delete old repo. |
| `aetherial-platform` | absorb_then_delete | Aetherius-OS | ABSORB_SELECTIVE_CODE_AND_DOCS | MIGRATION_REVIEW | 1249 files / 19.8MB: 307 TSX, 284 TS, 95 JSX, 238 MD, 85 CSS, client/server/docs/k8s/tests. | Audit licence/deps and extract reusable web/platform modules into Aetherius-OS; archive unique docs; verify build/tests; then delete old repo. |
| `Niche_platform` | absorb_then_delete | Aetherius-OS | ABSORB_SELECTIVE_CODE_AND_DOCS | MIGRATION_REVIEW | 279 files / 2.0MB: 58 TSX, 36 TS, 33 JS, 23 JSX, docs, tests, database, .next artefacts. | Audit licence/deps; extract reusable platform modules/docs into Aetherius-OS; avoid copying build artefacts/.next/coverage; verify; then delete old repo. |
| `aetherium` | absorb_then_delete | Aetherius-OS | VERIFY_EXISTING_ABSORPTION | CLAIMED_ABSORBED_NOTES_COPIED_VERIFY_FULL_CODE | 1539 files / 14.8MB Python/MD; ABSORBED.md claims absorption by Aetherius OS and this repo kept for history. | Absorb/verify the ABSORBED.md material into Aetherius-OS research/workspace; rely on ABSORBED.md as a claim that must be validated; then delete old repo. |
| `Veyra` | absorb_then_delete | Aetherius-OS | ABSORB_FINANCE_OPERATIONS_REFERENCE | MIGRATION_REVIEW | 2987 files / 22.1MB Python/TSX; services/tools/apps/docs/tests/infrastructure; modular financial operations intelligence platform. | Audit licence/deps and sensitive/financial content; extract reusable architecture/docs into Aetherius-OS finance/cloud docs; do not enable live trading; verify; then delete old repo. |
| `QVA-merged` | absorb_then_delete | Aetherius-OS | ABSORBED_TO_AETHERIUS_OS | ABSORBED_COPY_COMPLETE_DELETE_READY | 33 files / 136KB Python: quantum/ai/backend/frontend/blockchain seed; ABSORBED.md claims absorption by Aetherius OS. | Absorb/verify ABSORBED.md modules into Aetherius-OS research/workspace; port anything missing; verify; then delete old repo. |
| `Quantum-OS` | absorb_then_delete | Aetherius-OS | VERIFY_EXISTING_ABSORPTION | CLAIMED_ABSORBED_NOTES_COPIED_VERIFY_FULL_CODE | 164 files / 624KB mostly SVG/PNG icons + README/build.yaml; ABSORBED.md claims absorption by Aetherius OS. | Absorb/verify ABSORBED.md icon assets/docs into Aetherius-OS assets/research; port missing assets; verify; then delete old repo. |
| `Aetherial` | absorb_then_delete | Aetherius-OS | ABSORB_SELECTIVE_CODE_AND_DOCS | MIGRATION_REVIEW | 1622 files / 16.5MB Python/TSX/JS/MD/txt in numbered folders; old multi-facet platform/app build. | Audit licence/GPL obligations and stale code; extract unique useful docs/modules into Aetherius-OS research/apps; verify; then delete old repo. |
| `CryptoMonopoly` | absorb_then_delete | LedgerLands | ABSORB_HISTORY_NOTE | READY_FOR_NOTE_THEN_DELETE | 2 files / 1.1KB: README + MIT LICENSE; legacy concept behind LedgerLands. | Add lineage/history note to LedgerLands docs/README; verify; then delete old repo. |
| `GitHub-Markdown-Syntax` | absorb_then_delete | Aetherius-OS | ABSORBED_TO_AETHERIUS_OS | ABSORBED_COPY_COMPLETE_DELETE_READY | 2 files / 9.4KB: Markdown syntax guide and README. | Copy into Aetherius-OS docs/reference (or link), verify; then delete old repo. |

## Starred repos by action
- **KEEP_AS_MAIN** (5): `Aetherius-OS`, `Aetherius_One`, `Agent-Bridge`, `Genesis-Model`, `Materials-Atlas-Table-Codex---MAT`
- **KEEP_AS_APP** (4): `Universal-Bridge`, `Poietek`, `LedgerLands`, `football-card-game`
- **KEEP_AS_APP_IN_AETHERIUS_OS** (1): `Athena`
- **KEEP_AS_BOOK** (1): `THE-ARCHITECTURE-OF-SHADOWS`
- **MERGE_WHOLE_REPO_INTO_AETHERIUS_ONE** (1): `Pi-Agent`
- **KEEP_AS_STANDALONE_IDE_AND_EMBED_IN_TWO_MAINS** (1): `IDE-Workspace`
- **DEDUPE_INTO_GENESIS_MODEL** (1): `Genesis`
- **MERGE_AS_SHARED_COMMUNICATION_BRIDGE** (1): `hive-mind-rea-template`
- **ABSORBED_TO_AETHERIUS_OS** (6): `VirtualAssistant`, `Crossplatform---multiplatform`, `self-building-ai`, `aetherion-engine`, `QVA-merged`, `GitHub-Markdown-Syntax`
- **ABSORB_SELECTIVE_CODE_AND_BLUEPRINTS** (1): `Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai`
- **ABSORB_SELECTIVE_CODE_AND_DOCS** (3): `aetherial-platform`, `Niche_platform`, `Aetherial`
- **VERIFY_EXISTING_ABSORPTION** (2): `aetherium`, `Quantum-OS`
- **ABSORB_FINANCE_OPERATIONS_REFERENCE** (1): `Veyra`
- **ABSORB_HISTORY_NOTE** (1): `CryptoMonopoly`

## Deletion gate (old projects)

An old starred project becomes deletable only when its row above has migration complete, destination tests/CI pass, and the destination commit/evidence is recorded. At present **no repo is deleted by this document**; `DEDUPE_READY_PENDING_FINAL_DELETE` and `READY_FOR_*_THEN_DELETE` are readiness labels for the final deletion batch.

## Special notes for the owner

- **Pi-Agent -> Aetherius One:** Pi-Agent is the foundation; Aetherius_One README now declares this and links the foundation. Old Pi-Agent repo deletion waits for full migration (harness, skills, extensions, docs, tests, CI).
- **IDE-Workspace -> Aetherius-OS + Aetherius One + standalone IDE:** IDE is part of Aetherius OS and Aetherius One, and remains a standalone IDE; do not delete the standalone IDE repo.
- **Genesis duplicate -> Genesis-Model:** local tree diff showed Genesis is a subset of Genesis-Model; verify remote trees once more before final delete.
- **hive-mind -> Genesis + Aetherius-OS + Aetherius One:** becomes the agent communication bridge shared by all three; see `docs/AGENT-COMMUNICATION-BRIDGE.md`. It must support 5+ agent communication languages/protocols including **Gobble** (owner-defined; exact public spec not found in the repos, so do not invent its grammar) plus MCP, A2A, FIPA-ACL/KQML, AgentSpeak/Jason, ACP/AG-UI/external agent APIs and the internal Aetherius typed message contract.
- **Athena:** already an app inside Aetherius-OS (`apps/Athena`); keep it there; no separate repo.
- **aetherium / QVA-merged / Quantum-OS:** absorb their `ABSORBED.md` material into **Aetherius-OS**; verify against Aetherius-OS research/workspace before deletion.
- **Veyra/aetherial/aetherial-platform/Niche/Web-platform/self-building-ai:** all absorbed by **Aetherius-OS**; large codebases need licence/dependency/security review before selective absorption; no live financial or external actions.
- **THE-ARCHITECTURE-OF-SHADOWS:** a PDF/EPUB book project, not an app to merge into code; keep standalone and cite only.

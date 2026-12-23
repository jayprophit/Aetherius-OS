# Fork intake sync status (2026-12-23)

All **353** forks are uniquely assigned across **11** projects in `FORK-INTAKE-INDEX.json`.

Directly pushed into project repositories (9/11):
- Aetherius-OS `16db042` (139 forks; plus index + verifier)
- Genesis `64a0380` (51)
- Genesis-Model `9637eac` (44)
- Materials-Atlas-Table-Codex---MAT `4f3746d` (20)
- Pi-Agent `d4989f2` (13)
- IDE-Workspace `e9ef4fc` (11)
- Agent-Bridge `4a35d26` (8)
- hive-mind-rea-template `a014a7a` (6)
- Aetherius_One `90d1d36` (1)

Pending direct push (2/11, token lacks contents-write on these repos; 403):
- Poietek (36 forks) — manifest copies staged in `docs/project-fork-intake/Poietek/`
- Universal-Bridge (24 forks) — manifest copies staged in `docs/project-fork-intake/Universal-Bridge/`

Routing/intake only: no upstream code imported. Owner must grant the app/GitHub token contents-write for those two repositories (or run the sync workflow) to place `docs/FORK-INTAKE.md` and `docs/FORK-INTAKE.json` there.

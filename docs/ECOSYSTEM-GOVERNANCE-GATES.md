# Ecosystem governance gates — audit coverage

**Date:** 2026-12-23
**Module:** `tools/ecosystem_governance.py` · **Tests:** `tests/test_ecosystem_governance.py` (7 passed locally).

This implements the senior audit's immediate governance deliverables in executable form while preserving the honest gaps.

## Built

### Requirement traceability registry
`RequirementRecord` carries the audit's per-requirement fields:
`id`, `source`, `description`, `acceptance_criteria`, `owner`, `dependencies`, `implementation_files`, `commit_sha`, `test_evidence`, `independent_verification`, `integration_evidence`, `release_status`, `known_limitations`, `maturity`, `status`.

- Permanent IDs required and unique.
- L0–L7 maturity validation.
- L2 requires implementation files + commit SHA.
- L3 requires test evidence.
- L4 requires independent verification evidence.
- L5+ requires integration evidence.
- L6+ requires a release status.
- Dependencies validated (missing and self dependencies rejected).

### Separate completion metrics
`RequirementRegistry.metrics()` returns separate counts for:
- total requirements
- specified (acceptance criteria)
- implemented (files + commit SHA)
- tested
- independently verified
- integrated
- operational
- `completion_ratio` based only on independently verified / total (null if empty)

No combined percentage conflates specs, code and verification.

### Canonical authority registry
`CanonicalAuthorityRegistry` + `default_authority_registry()` enforce one owner per capability:
- OS/system apps → Aetherius-OS
- AI orchestration → Aetherius-One
- transitional harness → Pi-Agent
- persistent AI identity → Genesis-Organism
- training/inference → Genesis-Model
- personality/embodiment → Genesis-Human
- external actions/permissions → Agent-Bridge
- agent communication → Hive-Mind
- development interface → IDE-Workspace
- scientific materials → MAT
- music hardware → Universal-Bridge
- distribution → Aetherius-Store

Overlapping ownership raises `GovernanceError`; non-owner authorization is denied.

### Release gate
`RequirementRegistry.release_gate(required_ids, minimum_maturity)` fails closed:
- missing IDs block
- maturity below minimum blocks
- missing independent verification at L4+ blocks
- empty requirement list is not release-ready

## Honest scope

- This builds the **governance/evidence machinery**, not all 620 canonical requirements or the full OS/application ecosystem.
- It does not prove any existing module is L4+ unless real independent evidence is entered.
- Historical audit figures (19/620 mapped, 379 reported tests) remain historical and are not re-verified here.
- Remaining critical/high gaps and engineering order remain in `docs/audit/UNIFIED-ECOSYSTEM-GAP-REGISTER.md` and `docs/MASTER-AETHERIUS-ARCHITECTURE-REGISTRY.md`.

## Architecture crosswalk module

`tools/architecture_registry.py` (tests `tests/test_architecture_registry.py`, 5 passed) encodes the 17 architecture layers, 9 deployment profiles and 29 proposed requirement namespaces; maps requirement IDs to layers; reports per-namespace/per-layer counts separately; and lists uncovered namespaces without claiming absent work elsewhere. Crosswalk rows flag owners not present in the canonical authority map.

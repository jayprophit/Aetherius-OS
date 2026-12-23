"""Ecosystem governance gates: requirement traceability, separate completion metrics,
canonical authority ownership and release readiness (stdlib only).

Addresses the audit's next deliverable without inflating completion: specifications,
implementation, tests, independent verification, integration and operation are counted
separately. No live deployments or external services are used.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any

MATURITY_LEVELS = ("L0", "L1", "L2", "L3", "L4", "L5", "L6", "L7")
LEVEL_MEANING = {
    "L0": "Proposed", "L1": "Specified", "L2": "Implemented", "L3": "Tested",
    "L4": "Independently verified", "L5": "Integrated", "L6": "Release-ready", "L7": "Operational",
}
STATUS_VALUES = ("proposed", "specified", "implemented", "tested", "verified", "integrated", "release_ready", "operational", "blocked")


class GovernanceError(ValueError):
    pass


@dataclass
class RequirementRecord:
    id: str
    source: str
    description: str
    acceptance_criteria: list[str]
    owner: str
    maturity: str = "L0"
    status: str = "proposed"
    dependencies: list[str] = field(default_factory=list)
    implementation_files: list[str] = field(default_factory=list)
    commit_sha: str = ""
    test_evidence: list[str] = field(default_factory=list)
    independent_verification: list[str] = field(default_factory=list)
    integration_evidence: list[str] = field(default_factory=list)
    release_status: str = "unreleased"
    known_limitations: list[str] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class CanonicalAuthorityRegistry:
    """One capability has exactly one authoritative project."""
    def __init__(self, initial: dict[str, str] | None = None):
        self.capabilities: dict[str, str] = {}
        for cap, owner in (initial or {}).items():
            self.assign(cap, owner)

    def assign(self, capability: str, owner: str) -> None:
        if not capability.strip() or not owner.strip():
            raise GovernanceError("capability and owner required")
        if capability in self.capabilities and self.capabilities[capability] != owner:
            raise GovernanceError(f"capability already owned by {self.capabilities[capability]}")
        self.capabilities[capability] = owner

    def authorize(self, requester: str, capability: str) -> bool:
        return requester == self.capabilities.get(capability)

    def require_owner(self, requester: str, capability: str) -> None:
        if not self.authorize(requester, capability):
            raise PermissionError(f"{requester} is not canonical owner for {capability}")

    def conflicts(self, proposed: dict[str, str]) -> list[str]:
        return [f"{cap}: {self.capabilities.get(cap)} vs {owner}"
                for cap, owner in sorted(proposed.items())
                if cap in self.capabilities and self.capabilities[cap] != owner]


class RequirementRegistry:
    def __init__(self, allowed_owners: set[str] | None = None):
        self.records: dict[str, RequirementRecord] = {}
        self.allowed_owners = set(allowed_owners or [])

    def add(self, rec: RequirementRecord) -> RequirementRecord:
        if not rec.id.strip() or rec.id in self.records:
            raise GovernanceError("permanent requirement id required and unique")
        if rec.maturity not in MATURITY_LEVELS:
            raise GovernanceError("invalid maturity level")
        if rec.status not in STATUS_VALUES:
            raise GovernanceError("invalid status")
        if not rec.source.strip() or not rec.description.strip() or not rec.owner.strip() or not rec.acceptance_criteria:
            raise GovernanceError("source, description, owner and acceptance criteria required")
        if any(not a.strip() for a in rec.acceptance_criteria):
            raise GovernanceError("empty acceptance criterion")
        if self.allowed_owners and rec.owner not in self.allowed_owners:
            raise GovernanceError("owner not in canonical projects")
        self.records[rec.id] = rec
        return rec

    def validate(self) -> list[str]:
        problems: list[str] = []
        for rid, r in sorted(self.records.items()):
            if r.maturity not in MATURITY_LEVELS:
                problems.append(f"{rid}: invalid maturity")
                continue
            if r.maturity == "L4" and not r.independent_verification:
                problems.append(f"{rid}: L4 requires independent verification evidence")
            if r.maturity >= "L5" and not r.integration_evidence:
                problems.append(f"{rid}: {r.maturity} requires integration evidence")
            if r.maturity >= "L6" and r.release_status in ("unreleased", ""):
                problems.append(f"{rid}: {r.maturity} requires release status")
            if r.maturity >= "L3" and not r.test_evidence:
                problems.append(f"{rid}: {r.maturity} requires test evidence")
            if r.maturity >= "L2" and (not r.implementation_files or not r.commit_sha):
                problems.append(f"{rid}: {r.maturity} requires implementation files and commit SHA")
            for dep in r.dependencies:
                if dep == rid:
                    problems.append(f"{rid}: self dependency")
                elif dep not in self.records:
                    problems.append(f"{rid}: missing dependency {dep}")
        return problems

    def metrics(self) -> dict[str, Any]:
        n = len(self.records)
        def count(pred: Any) -> int:
            return sum(1 for r in self.records.values() if pred(r))
        out = {
            "total_requirements": n,
            "specified": count(lambda r: bool(r.acceptance_criteria)),
            "implemented": count(lambda r: bool(r.implementation_files) and bool(r.commit_sha)),
            "tested": count(lambda r: bool(r.test_evidence)),
            "independently_verified": count(lambda r: bool(r.independent_verification)),
            "integrated": count(lambda r: bool(r.integration_evidence)),
            "operational": count(lambda r: r.maturity == "L7" and r.status == "operational"),
        }
        out["completion_ratio"] = (out["independently_verified"] / n) if n else None
        return out

    def release_gate(self, required_ids: list[str], minimum_maturity: str = "L4") -> dict[str, Any]:
        if minimum_maturity not in MATURITY_LEVELS:
            raise GovernanceError("invalid minimum maturity")
        blockers: list[str] = []
        level = MATURITY_LEVELS.index(minimum_maturity)
        for rid in required_ids:
            r = self.records.get(rid)
            if not r:
                blockers.append(f"{rid}: not registered")
                continue
            if MATURITY_LEVELS.index(r.maturity) < level:
                blockers.append(f"{rid}: maturity {r.maturity} below {minimum_maturity}")
            if minimum_maturity >= "L4" and not r.independent_verification:
                blockers.append(f"{rid}: missing independent verification")
        return {"ready": bool(required_ids) and not blockers, "required": list(required_ids),
                "minimum_maturity": minimum_maturity, "blockers": blockers}


def default_authority_registry() -> CanonicalAuthorityRegistry:
    return CanonicalAuthorityRegistry({
        "operating_system_and_system_apps": "Aetherius-OS",
        "ai_orchestration": "Aetherius-One",
        "transitional_harness": "Pi-Agent",
        "persistent_ai_identity": "Genesis-Organism",
        "model_training_inference": "Genesis-Model",
        "personality_embodiment": "Genesis-Human",
        "external_actions_permissions": "Agent-Bridge",
        "agent_communication": "Hive-Mind",
        "development_interface": "IDE-Workspace",
        "scientific_materials_knowledge": "MAT",
        "music_hardware_interoperability": "Universal-Bridge",
        "application_distribution": "Aetherius-Store",
    })


__all__ = ["GovernanceError", "MATURITY_LEVELS", "LEVEL_MEANING", "STATUS_VALUES", "RequirementRecord",
           "CanonicalAuthorityRegistry", "RequirementRegistry", "default_authority_registry"]

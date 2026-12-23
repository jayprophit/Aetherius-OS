"""Unified Resource Fabric — simulated deterministic allocation of compute, memory,
storage, energy, time, budget, tools/knowledge and permissions.

SIMULATION ONLY: no real hardware control, cloud spending, wallet or scheduling
of external processes. Provides accounting, capability/owner gates and rollback
mechanics for Genesis/Aetherius ONE planning.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


class FabricError(ValueError):
    pass


@dataclass
class AgentGrant:
    agent_id: str
    capabilities: set[str]
    permissions: set[str]


@dataclass
class TaskRequest:
    id: str
    name: str
    needs: dict[str, float]
    capabilities: list[str] = field(default_factory=list)
    priority: int = 0
    agent_id: str = "genesis"
    status: str = "queued"
    allocation_id: str | None = None


class UnifiedResourceFabric:
    RESOURCES = ("compute", "memory_mb", "storage_gb", "energy_wh", "time_min", "budget_practice")

    def __init__(self, initial: dict[str, float] | None = None):
        self.pool = {k: float((initial or {}).get(k, 0.0)) for k in self.RESOURCES}
        self.total = dict(self.pool)
        self.agents: dict[str, AgentGrant] = {}
        self.tasks: dict[str, TaskRequest] = {}
        self.allocations: list[dict[str, Any]] = []
        self.audit: list[dict[str, Any]] = []
        self._snapshots: list[dict[str, Any]] = []

    def grant_agent(self, agent_id: str, capabilities: list[str] | None = None, permissions: list[str] | None = None) -> None:
        if not agent_id.strip():
            raise FabricError("agent_id required")
        self.agents[agent_id] = AgentGrant(agent_id, set(capabilities or []), set(permissions or []))

    def submit(self, task: TaskRequest) -> TaskRequest:
        if not task.id.strip() or task.id in self.tasks:
            raise FabricError("task id required and unique")
        for k, v in task.needs.items():
            if k not in self.RESOURCES:
                raise FabricError("unknown resource " + k)
            if v < 0:
                raise FabricError("negative resource request")
        self.tasks[task.id] = task
        return task

    def snapshot(self) -> str:
        snap = {"pool": dict(self.pool), "tasks": {k: v.status for k, v in self.tasks.items()},
                "allocations": len(self.allocations)}
        self._snapshots.append(snap)
        return json.dumps(snap, sort_keys=True)[:16]

    def rollback(self) -> bool:
        if not self._snapshots:
            return False
        snap = self._snapshots.pop()
        self.pool = dict(snap["pool"])
        for tid, st in snap["tasks"].items():
            if tid in self.tasks:
                self.tasks[tid].status = st
        self.allocations = self.allocations[:snap["allocations"]]
        self.audit.append({"event": "rollback", "restored": True})
        return True

    def schedule(self) -> list[TaskRequest]:
        queued = [t for t in self.tasks.values() if t.status == "queued"]
        queued.sort(key=lambda t: (-t.priority, t.id))
        results = []
        for task in queued:
            grant = self.agents.get(task.agent_id)
            if grant is None:
                task.status = "denied_no_agent"; results.append(task); continue
            missing_caps = [c for c in task.capabilities if c not in grant.capabilities]
            if missing_caps:
                task.status = "denied_capability"; results.append(task); continue
            # permission naming convention: task needs resource permission if requested
            needed_perm = {"compute"} & set(task.needs)
            if needed_perm and not (grant.permissions & {"compute.use", "owner", "admin"}):
                task.status = "denied_permission"; results.append(task); continue
            if any(task.needs.get(k, 0.0) > self.pool.get(k, 0.0) + 1e-9 for k in task.needs):
                task.status = "blocked_resources"; results.append(task); continue
            for k, v in task.needs.items():
                self.pool[k] -= float(v)
            a = {"allocation_id": f"alloc-{len(self.allocations)+1}", "task_id": task.id,
                 "agent_id": task.agent_id, "reserved": dict(task.needs), "state": "allocated",
                 "hash": hashlib.sha256(json.dumps([task.id, task.needs, task.agent_id], sort_keys=True).encode()).hexdigest()}
            self.allocations.append(a)
            task.allocation_id = a["allocation_id"]; task.status = "allocated"
            self.audit.append({"event": "allocated", "task_id": task.id, "allocation_id": a["allocation_id"]})
            results.append(task)
        return results

    def complete(self, task_id: str) -> dict[str, Any]:
        task = self.tasks.get(task_id)
        if not task or task.status != "allocated":
            raise FabricError("task not allocated")
        for k, v in task.needs.items():
            self.pool[k] += float(v)
        task.status = "completed"
        for a in reversed(self.allocations):
            if a["allocation_id"] == task.allocation_id:
                a["state"] = "released"; break
        self.audit.append({"event": "completed", "task_id": task_id})
        return {"task_id": task_id, "pool": dict(self.pool)}

    def accounting(self) -> dict[str, Any]:
        return {"pool_remaining": dict(self.pool), "pool_total": dict(self.total),
                "allocated_tasks": sum(1 for a in self.allocations if a["state"] == "allocated"),
                "audit_events": len(self.audit)}


__all__ = ["FabricError", "AgentGrant", "TaskRequest", "UnifiedResourceFabric"]

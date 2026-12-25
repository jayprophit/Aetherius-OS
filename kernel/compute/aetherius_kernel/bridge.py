"""Tri-Compute Middle Bridge (binary / ternary / quantum) — Stage 33 foundation.

This module adds a typed intermediate representation, backend discovery,
deterministic validation, security policy enforcement, budget accounting and
execution provenance around the existing compute kernels. It does not claim
physical ternary or quantum hardware: execution scope is recorded per backend
and simulated results are always labelled simulated. AI recommendations are
advisory only and can never override deterministic security policy.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import json
import math
import time
from typing import Any, Callable

DOMAINS = ("binary", "ternary", "quantum")
SCOPES = ("native_host", "simulated", "emulated", "hardware")


class BridgeError(RuntimeError):
    pass


class NoEligibleBackend(BridgeError):
    pass


class BudgetExceeded(BridgeError):
    pass


class SecurityViolation(BridgeError):
    pass


class ExecutionFailed(BridgeError):
    pass


def _canonical(obj: Any) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str).encode("utf-8")


def _digest(obj: Any) -> str:
    return "sha256:" + hashlib.sha256(_canonical(obj)).hexdigest()


@dataclass(frozen=True)
class BackendSpec:
    backend_id: str
    domain: str
    operations: tuple[str, ...]
    scope: str
    available: bool = True
    deterministic: bool = True
    requires_network: bool = False
    cost_units: float = 1.0
    hardware_claim: bool = False
    notes: str = ""

    def __post_init__(self):
        if not isinstance(self.backend_id, str) or not self.backend_id:
            raise ValueError("backend_id required")
        if self.domain not in DOMAINS:
            raise ValueError("domain must be one of %s" % (DOMAINS,))
        if self.scope not in SCOPES:
            raise ValueError("invalid scope")
        if not self.operations or any(not isinstance(o, str) or not o for o in self.operations):
            raise ValueError("operations required")
        if isinstance(self.cost_units, bool) or not isinstance(self.cost_units, (int, float)) or not math.isfinite(float(self.cost_units)) or float(self.cost_units) < 0:
            raise ValueError("cost_units must be finite and non-negative")
        if self.scope != "hardware" and self.hardware_claim:
            raise ValueError("hardware_claim requires scope=hardware")


@dataclass(frozen=True)
class ComputeTask:
    task_id: str
    domain: str
    operation: str
    payload: dict[str, Any]
    constraints: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.task_id, str) or not self.task_id:
            raise ValueError("task_id required")
        if self.domain not in DOMAINS:
            raise ValueError("domain must be one of %s" % (DOMAINS,))
        if not isinstance(self.operation, str) or not self.operation:
            raise ValueError("operation required")
        if not isinstance(self.payload, dict):
            raise ValueError("payload must be object")
        if not isinstance(self.constraints, dict):
            raise ValueError("constraints must be object")


@dataclass
class BridgeResult:
    task_id: str
    backend_id: str
    domain: str
    operation: str
    scope: str
    result: Any
    validated: bool
    advisory_used: bool
    advisory_rejected_reason: str | None
    provenance_digest: str
    cost_units: float
    elapsed_s: float
    metadata: dict[str, Any] = field(default_factory=dict)


@dataclass
class SecurityPolicy:
    allowed_backends: tuple[str, ...] | None = None
    denied_backends: tuple[str, ...] = ()
    allow_simulated: bool = True
    allow_emulated: bool = True
    allow_network: bool = False
    require_deterministic: bool = False
    max_tasks: int = 1000
    max_cost_units: float = 1000.0


class TriComputeBridge:
    """Deterministic execution router enforcing policy around domain backends."""

    def __init__(self, policy: SecurityPolicy | None = None):
        self.policy = policy or SecurityPolicy()
        self._backends: dict[str, tuple[BackendSpec, Callable[[ComputeTask], Any], Callable[[ComputeTask, Any], bool]]] = {}
        self.tasks_submitted = 0
        self.cost_spent = 0.0
        self.history: list[BridgeResult] = []

    def register_backend(self, spec: BackendSpec, executor: Callable[[ComputeTask], Any],
                         validator: Callable[[ComputeTask, Any], bool] | None = None) -> None:
        if not isinstance(spec, BackendSpec):
            raise ValueError("BackendSpec required")
        if not callable(executor):
            raise ValueError("executor callable required")
        if spec.backend_id in self._backends:
            raise ValueError("duplicate backend: " + spec.backend_id)
        if validator is not None and not callable(validator):
            raise ValueError("validator must be callable or None")
        self._backends[spec.backend_id] = (spec, executor, validator or (lambda task, result: result is not None))

    def discover(self, domain: str | None = None) -> list[BackendSpec]:
        if domain is not None and domain not in DOMAINS:
            raise ValueError("invalid domain")
        specs = [entry[0] for entry in self._backends.values() if domain is None or entry[0].domain == domain]
        specs.sort(key=lambda s: (DOMAINS.index(s.domain), s.backend_id))
        return specs

    def capability_report(self) -> dict[str, Any]:
        out = []
        for spec in self.discover():
            out.append({"backend_id": spec.backend_id, "domain": spec.domain, "operations": list(spec.operations),
                        "scope": spec.scope, "available": spec.available, "deterministic": spec.deterministic,
                        "requires_network": spec.requires_network, "cost_units": spec.cost_units,
                        "hardware_claim": spec.hardware_claim})
        return {"schema": "aetherius.tri-compute-bridge/v1",
                "domains": {d: [b for b in out if b["domain"] == d] for d in DOMAINS},
                "hardware_claims": {"physical_ternary": any(b["hardware_claim"] and b["domain"] == "ternary" and b["available"] for b in out),
                                    "physical_quantum": any(b["hardware_claim"] and b["domain"] == "quantum" and b["available"] for b in out)},
                "note": "No physical ternary/quantum hardware is claimed unless a registered backend has scope=hardware with evidence."}

    def _policy_check(self, spec: BackendSpec) -> str | None:
        p = self.policy
        if spec.backend_id in p.denied_backends:
            return "backend denied by policy"
        if p.allowed_backends is not None and spec.backend_id not in p.allowed_backends:
            return "backend not in allowlist"
        if spec.scope == "simulated" and not p.allow_simulated:
            return "simulated backends disabled by policy"
        if spec.scope == "emulated" and not p.allow_emulated:
            return "emulated backends disabled by policy"
        if spec.requires_network and not p.allow_network:
            return "network backends disabled by policy"
        if p.require_deterministic and not spec.deterministic:
            return "non-deterministic backend disallowed"
        return None

    def _eligible(self, task: ComputeTask) -> list[BackendSpec]:
        out = []
        for spec, _, _ in self._backends.values():
            if not spec.available:
                continue
            if spec.domain != task.domain or task.operation not in spec.operations:
                continue
            reason = self._policy_check(spec)
            if reason is not None:
                continue
            out.append(spec)
        out.sort(key=lambda s: (0 if s.scope == "hardware" else 1, s.cost_units, s.backend_id))
        return out

    def select_backend(self, task: ComputeTask, *, advisory_recommendation: str | None = None) -> tuple[BackendSpec, bool, str | None]:
        if task.domain not in DOMAINS:
            raise NoEligibleBackend("invalid domain")
        candidates = self._eligible(task)
        if not candidates:
            raise NoEligibleBackend("no eligible backend for %s/%s" % (task.domain, task.operation))
        rejected_reason = None
        if advisory_recommendation is not None:
            for spec in candidates:
                if spec.backend_id == advisory_recommendation:
                    return spec, True, None
            # Advisory must never override policy/availability/domain constraints.
            rejected_reason = "advisory recommendation ineligible under deterministic policy or unavailable"
        return candidates[0], False, rejected_reason

    def execute(self, task: ComputeTask, *, advisory_recommendation: str | None = None) -> BridgeResult:
        if not isinstance(task, ComputeTask):
            raise ValueError("ComputeTask required")
        if self.tasks_submitted >= self.policy.max_tasks:
            raise BudgetExceeded("task budget exceeded")
        spec, advisory_used, advisory_rejected = self.select_backend(task, advisory_recommendation=advisory_recommendation)
        if self.cost_spent + spec.cost_units > self.policy.max_cost_units + 1e-12:
            raise BudgetExceeded("cost budget exceeded for backend " + spec.backend_id)
        entry = self._backends[spec.backend_id]
        executor, validator = entry[1], entry[2]
        started = time.time()
        try:
            result = executor(task)
        except Exception as exc:
            raise ExecutionFailed("backend %s failed: %s: %s" % (spec.backend_id, type(exc).__name__, str(exc)[:200]))
        try:
            valid = validator(task, result) is True
        except Exception:
            valid = False
        if not valid:
            raise ExecutionFailed("deterministic validation failed for backend %s" % spec.backend_id)
        elapsed = time.time() - started
        self.tasks_submitted += 1
        self.cost_spent += spec.cost_units
        provenance = _digest({"task": {"task_id": task.task_id, "domain": task.domain, "operation": task.operation,
                                       "payload": task.payload, "constraints": task.constraints},
                              "backend_id": spec.backend_id, "scope": spec.scope, "result": result,
                              "validated": True, "advisory_used": advisory_used})
        record = BridgeResult(task_id=task.task_id, backend_id=spec.backend_id, domain=spec.domain,
                              operation=task.operation, scope=spec.scope, result=result, validated=True,
                              advisory_used=advisory_used, advisory_rejected_reason=advisory_rejected,
                              provenance_digest=provenance, cost_units=spec.cost_units, elapsed_s=elapsed,
                              metadata={"hardware_claim": spec.hardware_claim, "deterministic": spec.deterministic})
        self.history.append(record)
        return record

    def budget_report(self) -> dict[str, Any]:
        return {"tasks_submitted": self.tasks_submitted, "tasks_remaining": max(0, self.policy.max_tasks - self.tasks_submitted),
                "cost_spent": self.cost_spent, "cost_remaining": max(0.0, self.policy.max_cost_units - self.cost_spent)}


def default_backends() -> list[tuple[BackendSpec, Callable[[ComputeTask], Any], Callable[[ComputeTask, Any], bool]]]:
    """Wire the existing compute kernels into the bridge without overstating scope.

    All locally available paths are labelled simulated/native_host. No physical
    ternary or quantum hardware backend is registered by default.
    """
    from .dispatch import ComputeKernel  # lazy import (requires numpy)

    kernel = ComputeKernel()

    def binary_exec(task: ComputeTask):
        return kernel.execute("BINARY", task.operation, **task.payload)

    def ternary_exec(task: ComputeTask):
        return kernel.execute("TERNARY", task.operation, **task.payload)

    def quantum_exec(task: ComputeTask):
        payload = dict(task.payload)
        if "program" not in payload:
            from .quantum import QuantumProgram
            payload["program"] = QuantumProgram(2).h(0).cnot(0, 1)
        return kernel.execute("QUANTUM", task.operation, **payload)

    def binary_valid(task, result):
        if task.operation == "dot":
            w = task.payload["weights"]; a = task.payload["activations"]
            # binary kernel maps bit 1 -> +1, bit 0 -> -1 (pack_bits/to_pm1 contract)
            expected = sum((1 if int(x) else -1) * (1 if int(y) else -1) for x, y in zip(w, a))
            return int(result) == expected
        return result is not None

    def ternary_valid(task, result):
        if task.operation == "dot":
            w = task.payload["weights"]; a = task.payload["activations"]
            return int(result) == sum(int(x) * int(y) for x, y in zip(w, a))
        return result is not None

    def quantum_valid(task, result):
        return result is not None and hasattr(result, "counts")

    return [
        (BackendSpec("binary.generic-host", "binary", ("dot", "linear"), "native_host", cost_units=1.0,
                     notes="Existing binary kernel host operations"), binary_exec, binary_valid),
        (BackendSpec("ternary.simulated-bitpack", "ternary", ("dot", "linear"), "simulated", cost_units=1.0,
                     notes="Balanced ternary executed over bit-masks; not physical ternary CPU"), ternary_exec, ternary_valid),
        (BackendSpec("quantum.local-statevector", "quantum", ("run",), "simulated", cost_units=2.0,
                     notes="Local statevector simulator; not physical QPU"), quantum_exec, quantum_valid),
    ]

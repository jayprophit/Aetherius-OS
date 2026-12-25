"""Tri-Compute Middle Bridge (binary / ternary / quantum) — Stage 34 hardened.

Implements the Stage 33 bridge foundation with Stage 34 remediations for
TCB-F001..TCB-F025: strict policy validation, atomic budget reservations with
conservative failure charging, authenticated backend registration, verified
hardware evidence, enforced task constraints, mandatory validators, immutable
tasks/receipts, canonical strict provenance bound to version/executable/policy,
idempotent task IDs, deadlines, sanitised errors, monotonic timing, dynamic
health probes, durable state, ledger hook, bounded payloads/results/history and
explicit quantum-program requirements.

This is still a host-side software foundation. It does not claim native kernel
or physical ternary/quantum hardware execution.
"""
from __future__ import annotations

import copy
import dataclasses
import hashlib
import inspect
import json
import math
import os
import tempfile
import threading
import time
from dataclasses import dataclass, field
from contextlib import contextmanager
try:
    import fcntl  # type: ignore
except Exception:  # pragma: no cover
    fcntl = None  # type: ignore
from typing import Any, Callable

DOMAINS = ("binary", "ternary", "quantum")
SCOPES = ("native_host", "simulated", "emulated", "hardware")
STATE_SCHEMA = "aetherius.tri-compute-bridge-state/v1"
CONSTRAINT_KEYS = frozenset({"backend_id", "allowed_backends", "denied_backends", "require_deterministic",
                             "max_cost_units", "required_scope", "allow_network", "timeout_s"})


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


class ResourceLimit(BridgeError):
    pass


class DuplicateTask(BridgeError):
    pass


class ValidationError(ValueError):
    pass


class FrozenDict(dict):
    def _immutable(self, *a, **k):
        raise TypeError("value is immutable")

    __setitem__ = __delitem__ = clear = pop = popitem = setdefault = update = __ior__ = _immutable

    def __deepcopy__(self, memo):
        return self

    def __copy__(self):
        return self


class FrozenList(list):
    def _immutable(self, *a, **k):
        raise TypeError("value is immutable")

    __setitem__ = __delitem__ = __iadd__ = __imul__ = append = clear = extend = insert = pop = remove = reverse = sort = _immutable

    def __deepcopy__(self, memo):
        return self

    def __copy__(self):
        return self


def _freeze(value: Any) -> Any:
    if isinstance(value, dict):
        return FrozenDict({k: _freeze(v) for k, v in value.items()})
    if isinstance(value, (list, tuple)):
        return FrozenList(_freeze(v) for v in value)
    if dataclasses.is_dataclass(value) and not isinstance(value, type):
        return FrozenDict({f.name: _freeze(getattr(value, f.name)) for f in dataclasses.fields(value)})
    return value


def _json_value(value: Any) -> Any:
    """Convert values to strict JSON-compatible data; no default=str."""
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float):
        if not math.isfinite(value):
            raise BridgeError("non-finite float in serialisable value")
        return value
    if isinstance(value, complex):
        return {"real": float(value.real), "imag": float(value.imag)}
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            if not isinstance(k, str):
                raise BridgeError("object keys must be strings")
            out[k] = _json_value(v)
        return out
    if isinstance(value, (list, tuple)):
        return [_json_value(v) for v in value]
    if dataclasses.is_dataclass(value):
        return {f.name: _json_value(getattr(value, f.name)) for f in dataclasses.fields(value)}
    raise BridgeError("value is not canonically serialisable: " + type(value).__name__)


def _canonical(obj: Any) -> bytes:
    return json.dumps(_json_value(obj), sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8")


def _digest(obj: Any) -> str:
    return "sha256:" + hashlib.sha256(_canonical(obj)).hexdigest()


def _callable_digest(fn: Callable[..., Any]) -> str:
    try:
        code = getattr(fn, "__code__", None)
        if code is not None:
            payload = code.co_code + repr(code.co_consts).encode("utf-8")
        else:
            payload = repr(fn).encode("utf-8")
    except Exception:
        payload = repr(fn).encode("utf-8")
    return "sha256:" + hashlib.sha256(payload).hexdigest()


def _atomic_write(path: str, payload: Any) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".tcb-", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(payload, fh, sort_keys=True, separators=(",", ":"), allow_nan=False)
            fh.flush(); os.fsync(fh.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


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
    hardware_evidence: str | None = None
    version: str = "1"
    notes: str = ""

    def __post_init__(self):
        if not isinstance(self.backend_id, str) or not self.backend_id:
            raise ValidationError("backend_id required")
        if self.domain not in DOMAINS:
            raise ValidationError("domain must be one of %s" % (DOMAINS,))
        if self.scope not in SCOPES:
            raise ValidationError("invalid scope")
        if not isinstance(self.operations, (tuple, list)) or not self.operations or any(not isinstance(o, str) or not o for o in self.operations):
            raise ValidationError("operations required")
        object.__setattr__(self, "operations", tuple(self.operations))
        for name in ("available", "deterministic", "requires_network", "hardware_claim"):
            if not isinstance(getattr(self, name), bool):
                raise ValidationError("%s must be boolean" % name)
        if isinstance(self.cost_units, bool) or not isinstance(self.cost_units, (int, float)) or not math.isfinite(float(self.cost_units)) or float(self.cost_units) < 0:
            raise ValidationError("cost_units must be finite and non-negative")
        if not isinstance(self.version, str) or not self.version:
            raise ValidationError("version required")
        if self.hardware_claim:
            if self.scope != "hardware":
                raise ValidationError("hardware_claim requires scope=hardware")
            if not isinstance(self.hardware_evidence, str) or len(self.hardware_evidence.strip()) < 8:
                raise ValidationError("hardware_claim requires verified hardware_evidence reference")


@dataclass(frozen=True)
class ComputeTask:
    task_id: str
    domain: str
    operation: str
    payload: dict[str, Any]
    constraints: dict[str, Any] = field(default_factory=dict)

    def __post_init__(self):
        if not isinstance(self.task_id, str) or not self.task_id:
            raise ValidationError("task_id required")
        if self.domain not in DOMAINS:
            raise ValidationError("domain must be one of %s" % (DOMAINS,))
        if not isinstance(self.operation, str) or not self.operation:
            raise ValidationError("operation required")
        if not isinstance(self.payload, dict) or not isinstance(self.constraints, dict):
            raise ValidationError("payload and constraints must be objects")
        unknown = set(self.constraints) - CONSTRAINT_KEYS
        if unknown:
            raise ValidationError("unknown task constraint keys: %s" % sorted(unknown))
        for bkey in ("require_deterministic", "allow_network"):
            if bkey in self.constraints and not isinstance(self.constraints[bkey], bool):
                raise ValidationError("constraint %s must be boolean" % bkey)
        for lkey in ("allowed_backends", "denied_backends"):
            if lkey in self.constraints:
                val = self.constraints[lkey]
                if not isinstance(val, (list, tuple)) or any(not isinstance(x, str) or not x for x in val):
                    raise ValidationError("constraint %s must be list of non-empty strings" % lkey)
        if "backend_id" in self.constraints and (not isinstance(self.constraints["backend_id"], str) or not self.constraints["backend_id"]):
            raise ValidationError("constraint backend_id must be non-empty string")
        if "required_scope" in self.constraints and self.constraints["required_scope"] not in SCOPES:
            raise ValidationError("constraint required_scope invalid")
        if "max_cost_units" in self.constraints:
            v = self.constraints["max_cost_units"]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) < 0:
                raise ValidationError("constraint max_cost_units must be finite non-negative")
        if "timeout_s" in self.constraints:
            v = self.constraints["timeout_s"]
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) <= 0:
                raise ValidationError("constraint timeout_s must be positive finite")
        try:
            _json_value(self.payload)       # validate canonical serialisability/size contract
            _json_value(self.constraints)
        except BridgeError as exc:
            raise ValidationError(str(exc))
        object.__setattr__(self, "payload", _freeze(copy.deepcopy(self.payload)))
        object.__setattr__(self, "constraints", _freeze(copy.deepcopy(self.constraints)))


@dataclass(frozen=True)
class BridgeResult:
    task_id: str
    backend_id: str
    backend_version: str
    backend_executable_digest: str
    policy_digest: str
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
    metadata: tuple[tuple[str, Any], ...] = ()
    task_signature: str = ""


@dataclass(frozen=True)
class SecurityPolicy:
    allowed_backends: tuple[str, ...] | None = None
    denied_backends: tuple[str, ...] = ()
    allow_simulated: bool = True
    allow_emulated: bool = True
    allow_network: bool = False
    require_deterministic: bool = False
    require_authenticated_registration: bool = True
    max_tasks: int = 1000
    max_cost_units: float = 1000.0
    max_payload_bytes: int = 65536
    max_result_bytes: int = 262144
    max_history: int = 1000
    task_timeout_s: float = 30.0

    def __post_init__(self):
        if self.allowed_backends is not None:
            if not isinstance(self.allowed_backends, tuple) or any(not isinstance(x, str) or not x for x in self.allowed_backends):
                raise ValidationError("allowed_backends must be tuple of strings or None")
        if not isinstance(self.denied_backends, tuple) or any(not isinstance(x, str) or not x for x in self.denied_backends):
            raise ValidationError("denied_backends must be tuple of strings")
        for name in ("allow_simulated", "allow_emulated", "allow_network", "require_deterministic",
                     "require_authenticated_registration"):
            if not isinstance(getattr(self, name), bool):
                raise ValidationError(name + " must be boolean")
        for name in ("max_tasks", "max_payload_bytes", "max_result_bytes", "max_history"):
            v = getattr(self, name)
            if isinstance(v, bool) or not isinstance(v, int) or v < 1:
                raise ValidationError(name + " must be a positive integer")
        if isinstance(self.max_cost_units, bool) or not isinstance(self.max_cost_units, (int, float)) or not math.isfinite(float(self.max_cost_units)) or float(self.max_cost_units) < 0:
            raise ValidationError("max_cost_units must be finite and non-negative")
        if isinstance(self.task_timeout_s, bool) or not isinstance(self.task_timeout_s, (int, float)) or not math.isfinite(float(self.task_timeout_s)) or float(self.task_timeout_s) <= 0:
            raise ValidationError("task_timeout_s must be positive and finite")

    def digest(self) -> str:
        return _digest({"allowed_backends": self.allowed_backends, "denied_backends": self.denied_backends,
                        "allow_simulated": self.allow_simulated, "allow_emulated": self.allow_emulated,
                        "allow_network": self.allow_network, "require_deterministic": self.require_deterministic,
                        "require_authenticated_registration": self.require_authenticated_registration,
                        "max_tasks": self.max_tasks, "max_cost_units": float(self.max_cost_units),
                        "max_payload_bytes": self.max_payload_bytes, "max_result_bytes": self.max_result_bytes,
                        "max_history": self.max_history, "task_timeout_s": float(self.task_timeout_s)})


class TriComputeBridge:
    def __init__(self, policy: SecurityPolicy | None = None, *, state_path: str | None = None,
                 ledger_sink: Callable[[dict[str, Any]], None] | None = None,
                 registration_authority: Callable[[BackendSpec], bool] | None = None,
                 hardware_verifier: Callable[[BackendSpec], bool] | None = None):
        self.policy = policy if policy is not None else SecurityPolicy()
        if not isinstance(self.policy, SecurityPolicy):
            raise ValidationError("SecurityPolicy required")
        if ledger_sink is not None and not callable(ledger_sink):
            raise ValidationError("ledger_sink must be callable")
        if registration_authority is not None and not callable(registration_authority):
            raise ValidationError("registration_authority must be callable")
        if hardware_verifier is not None and not callable(hardware_verifier):
            raise ValidationError("hardware_verifier must be callable")
        self.state_path = state_path
        self.ledger_sink = ledger_sink
        self.registration_authority = registration_authority
        self.hardware_verifier = hardware_verifier
        self._lock = threading.RLock()
        self._backends: dict[str, dict[str, Any]] = {}
        self._history: list[BridgeResult] = []
        self._seen: dict[str, tuple[str, BridgeResult | None]] = {}
        self._inflight: dict[str, dict[str, Any]] = {}
        self._outbox: list[dict[str, Any]] = []
        self.tasks_submitted = 0
        self.cost_spent = 0.0
        self._reserved_tasks = 0
        self._reserved_cost = 0.0
        if state_path and os.path.exists(state_path):
            with self._state_tx():
                self._load_locked()

    @contextmanager
    def _state_tx(self):
        with self._lock:
            fd = None
            try:
                if self.state_path and fcntl is not None:
                    os.makedirs(os.path.dirname(os.path.abspath(self.state_path)), exist_ok=True)
                    fd = os.open(self.state_path + ".lock", os.O_CREAT | os.O_RDWR, 0o600)
                    fcntl.flock(fd, fcntl.LOCK_EX)
                yield
            finally:
                if fd is not None:
                    try:
                        fcntl.flock(fd, fcntl.LOCK_UN)
                    finally:
                        os.close(fd)

    # ----- persistence (TCB-F021) -----

    def _state_payload(self) -> dict[str, Any]:
        return {"schema": STATE_SCHEMA, "policy_digest": self.policy.digest(),
                "tasks_submitted": self.tasks_submitted, "cost_spent": self.cost_spent,
                "seen": [{"task_id": k, "signature": v[0]} for k, v in sorted(self._seen.items()) if v[1] is not None],
                "inflight": self._inflight,
                "outbox": self._outbox,
                "history": [dataclasses.asdict(r) for r in self._history]}

    def _load_locked(self, *, recover: bool = True) -> None:
        if not self.state_path or not os.path.exists(self.state_path):
            return
        with open(self.state_path, encoding="utf-8") as fh:
            data = json.load(fh)
        if not isinstance(data, dict) or data.get("schema") != STATE_SCHEMA:
            raise BridgeError("malformed bridge state schema")
        if data.get("policy_digest") != self.policy.digest():
            raise SecurityViolation("durable state policy digest mismatch")
        self.tasks_submitted = max(self.tasks_submitted, int(data.get("tasks_submitted", 0)))
        self.cost_spent = max(self.cost_spent, float(data.get("cost_spent", 0.0)))
        if self.tasks_submitted > self.policy.max_tasks or self.cost_spent > self.policy.max_cost_units + 1e-9:
            raise BudgetExceeded("durable state exceeds current policy budget")
        disk_seen = {}
        for item in data.get("seen", []):
            if isinstance(item, dict) and isinstance(item.get("task_id"), str):
                disk_seen[item["task_id"]] = item.get("signature", "")
        for k, sig in disk_seen.items():
            existing = self._seen.get(k)
            if existing is None or (existing[1] is None and existing[0] == sig):
                self._seen[k] = (sig, existing[1] if existing else None)
        disk_inflight = data.get("inflight", {})
        if isinstance(disk_inflight, dict):
            for k, v in disk_inflight.items():
                if k not in self._inflight:
                    self._inflight[k] = v
        disk_outbox = data.get("outbox", [])
        if isinstance(disk_outbox, list):
            known = {json.dumps(x, sort_keys=True) for x in self._outbox}
            for ev in disk_outbox:
                key = json.dumps(ev, sort_keys=True)
                if key not in known:
                    self._outbox.append(ev); known.add(key)
        existing_history = {r.task_id + ":" + r.provenance_digest for r in self._history}
        loaded_history = []
        for item in data.get("history", []):
            if isinstance(item, dict):
                fields = dict(item)
                fields["metadata"] = tuple(tuple(x) for x in fields.get("metadata", []))
                fields["result"] = _freeze(copy.deepcopy(fields.get("result")))
                loaded_history.append(BridgeResult(**fields))
        for receipt in loaded_history:
            if receipt.task_id + ":" + receipt.provenance_digest not in existing_history:
                self._history.append(receipt)
                existing_history.add(receipt.task_id + ":" + receipt.provenance_digest)
        for receipt in self._history:
            if receipt.task_signature and receipt.task_id not in self._seen:
                self._seen[receipt.task_id] = (receipt.task_signature, receipt)
        if recover and self._inflight:
            crashed = []
            for tid, record in sorted(self._inflight.items()):
                cost = float(record.get("cost_units", 0.0))
                self.tasks_submitted += 1
                self.cost_spent += cost
                crashed.append({"event": "failed_recovered", "task_id": tid,
                                "backend_id": record.get("backend_id"), "cost_units": cost,
                                "scope": record.get("scope"), "reason": "crash_recovery_inflight"})
            self._inflight = {}
            for ev in crashed:
                self._outbox.append(ev)
            self._save_locked()

    def _save_locked(self) -> None:
        if not self.state_path:
            return
        _atomic_write(self.state_path, self._state_payload())

    def _save_state(self) -> None:
        with self._state_tx():
            self._save_locked()

    def _flush_ledger(self) -> None:
        if not callable(self.ledger_sink) or not self._outbox:
            return
        with self._lock:
            pending = list(self._outbox)
        delivered = []
        for ev in pending:
            try:
                self.ledger_sink(copy.deepcopy(ev))
                delivered.append(ev)
            except Exception:
                break
        if delivered:
            with self._state_tx():
                self._load_locked(recover=False)
                for ev in delivered:
                    try:
                        self._outbox.remove(ev)
                    except ValueError:
                        pass
                self._save_locked()

    # ----- registration / discovery -----

    def register_backend(self, spec: BackendSpec, executor: Callable[[ComputeTask], Any],
                         validator: Callable[[ComputeTask, Any], bool], *,
                         health_probe: Callable[[], bool] | None = None) -> None:
        if not isinstance(spec, BackendSpec):
            raise ValidationError("BackendSpec required")
        if not callable(executor):
            raise ValidationError("executor callable required")
        if not callable(validator):
            raise ValidationError("mandatory validator callable required")
        if health_probe is not None and not callable(health_probe):
            raise ValidationError("health_probe must be callable")
        hardware_verified = False
        if spec.hardware_claim:
            if not callable(self.hardware_verifier):
                raise SecurityViolation("hardware claim requires runtime hardware_verifier")
            try:
                hardware_verified = self.hardware_verifier(spec) is True
            except Exception:
                hardware_verified = False
            if not hardware_verified:
                raise SecurityViolation("hardware qualification not verified for " + spec.backend_id)
        if self.policy.require_authenticated_registration:
            if not callable(self.registration_authority):
                raise SecurityViolation("runtime registration authority not configured")
            try:
                allowed = self.registration_authority(spec) is True
            except Exception:
                allowed = False
            if not allowed:
                raise SecurityViolation("backend registration not authorised")
        with self._lock:
            if spec.backend_id in self._backends:
                raise ValidationError("duplicate backend: " + spec.backend_id)
            executor_digest = _callable_digest(executor)
            validator_digest = _callable_digest(validator)
            chain = _digest({"executor": executor_digest, "validator": validator_digest,
                             "version": spec.version, "domain": spec.domain,
                             "operations": sorted(spec.operations), "scope": spec.scope})
            self._backends[spec.backend_id] = {"spec": spec, "executor": executor, "validator": validator,
                                               "health_probe": health_probe,
                                               "executor_digest": chain,
                                               "validator_digest": validator_digest,
                                               "hardware_verified": hardware_verified}

    def _probe(self, entry: dict[str, Any]) -> bool:
        spec = entry["spec"]
        if not spec.available:
            return False
        probe = entry.get("health_probe")
        if probe is None:
            return True
        try:
            return probe() is True
        except Exception:
            return False

    def discover(self, domain: str | None = None, *, probe_health: bool = False) -> list[BackendSpec]:
        if domain is not None and domain not in DOMAINS:
            raise ValidationError("invalid domain")
        with self._lock:
            specs = []
            for entry in self._backends.values():
                spec = entry["spec"]
                if domain is not None and spec.domain != domain:
                    continue
                if probe_health and not self._probe(entry):
                    continue
                specs.append(spec)
        specs.sort(key=lambda s: (DOMAINS.index(s.domain), s.backend_id))
        return specs

    def capability_report(self) -> dict[str, Any]:
        with self._lock:
            out = []
            for entry in self._backends.values():
                spec = entry["spec"]
                healthy = self._probe(entry)
                out.append({"backend_id": spec.backend_id, "domain": spec.domain, "operations": list(spec.operations),
                            "scope": spec.scope, "available": healthy, "deterministic": spec.deterministic,
                            "requires_network": spec.requires_network, "cost_units": spec.cost_units,
                            "hardware_claim": spec.hardware_claim,
                            "hardware_evidence": spec.hardware_evidence,
                            "hardware_verified": entry.get("hardware_verified", False),
                            "version": spec.version, "executor_digest": entry["executor_digest"]})
        out.sort(key=lambda b: (DOMAINS.index(b["domain"]), b["backend_id"]))
        return {"schema": "aetherius.tri-compute-bridge/v2",
                "policy_digest": self.policy.digest(),
                "domains": {d: [b for b in out if b["domain"] == d] for d in DOMAINS},
                "hardware_claims": {
                    "physical_ternary": any(b["hardware_claim"] and b["domain"] == "ternary" and b["available"] and b["hardware_verified"] for b in out),
                    "physical_quantum": any(b["hardware_claim"] and b["domain"] == "quantum" and b["available"] and b["hardware_verified"] for b in out)},
                "note": "Physical hardware is claimed only for available scope=hardware backends with verified evidence references."}

    # ----- selection -----

    def _policy_block_reason(self, spec: BackendSpec, task_constraints: dict[str, Any]) -> str | None:
        p = self.policy
        if spec.backend_id in p.denied_backends:
            return "backend denied by policy"
        if spec.backend_id in task_constraints.get("denied_backends", ()):
            return "backend denied by task constraint"
        if p.allowed_backends is not None and spec.backend_id not in p.allowed_backends:
            return "backend not in allowlist"
        if "allowed_backends" in task_constraints and spec.backend_id not in task_constraints["allowed_backends"]:
            return "backend not in task allowed_backends"
        if "backend_id" in task_constraints and spec.backend_id != task_constraints["backend_id"]:
            return "backend does not match task backend_id"
        if "required_scope" in task_constraints and spec.scope != task_constraints["required_scope"]:
            return "backend scope does not match task required_scope"
        if spec.scope == "simulated" and not p.allow_simulated:
            return "simulated backends disabled by policy"
        if spec.scope == "emulated" and not p.allow_emulated:
            return "emulated backends disabled by policy"
        # Task constraints may only narrow global network permission (TCB-F006)
        task_allow_network = task_constraints.get("allow_network", True)
        if not isinstance(task_allow_network, bool):
            return "invalid allow_network constraint"
        allow_network = bool(p.allow_network) and task_allow_network
        if spec.requires_network and not allow_network:
            return "network backends disabled by policy"
        if (p.require_deterministic or task_constraints.get("require_deterministic")) and not spec.deterministic:
            return "non-deterministic backend disallowed"
        return None

    def _eligible(self, task: ComputeTask) -> list[BackendSpec]:
        constraints = dict(task.constraints)
        with self._lock:
            entries = list(self._backends.values())
        out = []
        for entry in entries:
            spec = entry["spec"]
            if spec.domain != task.domain or task.operation not in spec.operations:
                continue
            if not self._probe(entry):
                continue
            if self._policy_block_reason(spec, constraints) is not None:
                continue
            out.append(spec)
        out.sort(key=lambda s: (s.cost_units, s.backend_id))  # no automatic hardware preference (TCB-F025)
        return out

    def _remaining_budget(self) -> tuple[int, float]:
        with self._lock:
            return (self.policy.max_tasks - self.tasks_submitted - self._reserved_tasks,
                    self.policy.max_cost_units - self.cost_spent - self._reserved_cost)

    def select_backend(self, task: ComputeTask, *, advisory_recommendation: str | None = None) -> tuple[BackendSpec, bool, str | None]:
        if not isinstance(task, ComputeTask):
            raise ValidationError("ComputeTask required")
        candidates = self._eligible(task)
        if not candidates:
            raise NoEligibleBackend("no eligible backend for %s/%s" % (task.domain, task.operation))
        rem_tasks, rem_cost = self._remaining_budget()
        constraint_cost = task.constraints.get("max_cost_units")
        if constraint_cost is not None:
            if isinstance(constraint_cost, bool) or not isinstance(constraint_cost, (int, float)) or not math.isfinite(float(constraint_cost)) or float(constraint_cost) < 0:
                raise ValidationError("max_cost_units constraint must be finite non-negative")
            rem_cost = min(rem_cost, float(constraint_cost))
        if rem_tasks <= 0:
            raise BudgetExceeded("task budget exhausted")
        affordable = [s for s in candidates if s.cost_units <= rem_cost + 1e-12]
        if not affordable:
            raise BudgetExceeded("no affordable backend within budget")
        rejected_reason = None
        if advisory_recommendation is not None:
            for spec in affordable:
                if spec.backend_id == advisory_recommendation:
                    return spec, True, None
            rejected_reason = "advisory recommendation ineligible, unavailable or unaffordable under deterministic policy"
        return affordable[0], False, rejected_reason

    # ----- execution -----

    @staticmethod
    def _task_signature(task: ComputeTask) -> str:
        return _digest({"task_id": task.task_id, "domain": task.domain, "operation": task.operation,
                        "payload": task.payload, "constraints": task.constraints})

    def _run_with_timeout(self, entry: dict[str, Any], task: ComputeTask, timeout_s: float):
        box: dict[str, Any] = {}

        def target():
            try:
                box["result"] = entry["executor"](task)
            except Exception as exc:
                box["error"] = exc

        thread = threading.Thread(target=target, daemon=True)
        thread.start()
        thread.join(timeout_s)
        if thread.is_alive():
            raise ExecutionFailed("backend execution timed out")
        if "error" in box:
            exc = box["error"]
            raise ExecutionFailed("backend %s failed (%s)" % (entry["spec"].backend_id, type(exc).__name__))
        return box.get("result")

    def execute(self, task: ComputeTask, *, advisory_recommendation: str | None = None,
                cancel_event: threading.Event | None = None) -> BridgeResult:
        if not isinstance(task, ComputeTask):
            raise ValidationError("ComputeTask required")
        if cancel_event is not None and not hasattr(cancel_event, "is_set"):
            raise ValidationError("cancel_event must provide is_set()")
        try:
            payload_size = len(_canonical(task.payload))
        except BridgeError as exc:
            raise ValidationError(str(exc))
        if payload_size > self.policy.max_payload_bytes:
            raise ResourceLimit("task payload exceeds max_payload_bytes")
        signature = self._task_signature(task)
        with self._state_tx():
            self._load_locked(recover=False)
            with self._lock:
                if task.task_id in self._inflight:
                    raise DuplicateTask("task_id already in flight: " + task.task_id)
                if len(self._history) + len(self._inflight) >= self.policy.max_history:
                    raise ResourceLimit("execution history capacity exceeded")
                previous = self._seen.get(task.task_id)
                if previous is not None:
                    prev_sig, prev_result = previous
                    if prev_sig != signature:
                        raise DuplicateTask("duplicate task_id with different content: " + task.task_id)
                    if prev_result is not None:
                        return prev_result
                    raise DuplicateTask("task_id already attempted: " + task.task_id)
                if self.tasks_submitted + len(self._inflight) >= self.policy.max_tasks:
                    raise BudgetExceeded("task budget exceeded")
                spec, advisory_used, advisory_rejected = self.select_backend(task, advisory_recommendation=advisory_recommendation)
                if self.cost_spent + sum(float(v.get("cost_units", 0.0)) for v in self._inflight.values()) + spec.cost_units > self.policy.max_cost_units + 1e-12:
                    raise BudgetExceeded("cost budget exceeded for backend " + spec.backend_id)
                entry = self._backends[spec.backend_id]
                timeout_s = min(float(self.policy.task_timeout_s), float(task.constraints.get("timeout_s", self.policy.task_timeout_s)))
                if timeout_s <= 0 or not math.isfinite(timeout_s):
                    raise ValidationError("timeout_s must be positive and finite")
                reservation = {"task_id": task.task_id, "signature": signature, "backend_id": spec.backend_id,
                               "cost_units": float(spec.cost_units), "scope": spec.scope,
                               "reserved_at": time.time()}
                self._inflight[task.task_id] = reservation
                self._reserved_tasks += 1
                self._reserved_cost += float(spec.cost_units)
                try:
                    self._save_locked()
                except Exception:
                    self._inflight.pop(task.task_id, None)
                    self._reserved_tasks = max(0, self._reserved_tasks - 1)
                    self._reserved_cost = max(0.0, self._reserved_cost - float(spec.cost_units))
                    raise BridgeError("failed to persist execution reservation")
        started = time.monotonic()
        settled = False

        def settle(success: bool, receipt: BridgeResult | None = None, reason: str | None = None):
            nonlocal settled
            if settled:
                return
            with self._state_tx():
                self._load_locked(recover=False)
                with self._lock:
                    if task.task_id not in self._inflight:
                        settled = True
                        return
                    self._inflight.pop(task.task_id, None)
                    self._reserved_tasks = max(0, self._reserved_tasks - 1)
                    self._reserved_cost = max(0.0, self._reserved_cost - float(spec.cost_units))
                    self.tasks_submitted += 1
                    self.cost_spent += float(spec.cost_units)
                    if success and receipt is not None:
                        self._history.append(receipt)
                        self._seen[task.task_id] = (signature, receipt)
                        self._outbox.append({"event": "executed", "task_id": task.task_id,
                                             "backend_id": spec.backend_id, "cost_units": float(spec.cost_units),
                                             "provenance_digest": receipt.provenance_digest,
                                             "scope": spec.scope, "validated": True})
                    else:
                        self._seen.pop(task.task_id, None)
                        self._outbox.append({"event": "failed", "task_id": task.task_id,
                                             "backend_id": spec.backend_id, "cost_units": float(spec.cost_units),
                                             "scope": spec.scope, "reason": reason or "execution_failed"})
                    self._save_locked()
                    settled = True

        try:
            if cancel_event is not None and cancel_event.is_set():
                raise ExecutionFailed("execution cancelled before start")
            raw_result = self._run_with_timeout(entry, task, timeout_s)
            try:
                valid = entry["validator"](task, raw_result) is True
            except Exception:
                valid = False
            if not valid:
                raise ExecutionFailed("deterministic validation failed for backend " + spec.backend_id)
            result_json = _json_value(raw_result)
            result_bytes = len(json.dumps(result_json, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode("utf-8"))
            if result_bytes > self.policy.max_result_bytes:
                raise ResourceLimit("result exceeds max_result_bytes")
            frozen_result = _freeze(copy.deepcopy(result_json))
            elapsed = time.monotonic() - started
            metadata = (("hardware_claim", spec.hardware_claim), ("deterministic", spec.deterministic))
            policy_digest = self.policy.digest()
            provenance = _digest({"task": {"task_id": task.task_id, "domain": task.domain, "operation": task.operation,
                                           "payload": task.payload, "constraints": task.constraints},
                                  "task_signature": signature,
                                  "backend_id": spec.backend_id, "backend_version": spec.version,
                                  "backend_executable_digest": entry["executor_digest"],
                                  "backend_validator_digest": entry["validator_digest"],
                                  "policy_digest": policy_digest, "scope": spec.scope,
                                  "result": result_json, "validated": True, "advisory_used": advisory_used})
            receipt = BridgeResult(task_id=task.task_id, backend_id=spec.backend_id, backend_version=spec.version,
                                   backend_executable_digest=entry["executor_digest"], policy_digest=policy_digest,
                                   domain=spec.domain, operation=task.operation, scope=spec.scope,
                                   result=frozen_result, validated=True, advisory_used=advisory_used,
                                   advisory_rejected_reason=advisory_rejected, provenance_digest=provenance,
                                   cost_units=float(spec.cost_units), elapsed_s=elapsed, metadata=metadata,
                                   task_signature=signature)
            settle(True, receipt)
        except Exception as exc:
            try:
                settle(False, reason=type(exc).__name__)
            except Exception:
                pass
            raise
        finally:
            self._flush_ledger()
        return receipt

    @property
    def history(self) -> tuple[BridgeResult, ...]:
        with self._lock:
            return tuple(self._history)

    def budget_report(self) -> dict[str, Any]:
        with self._lock:
            return {"tasks_submitted": self.tasks_submitted,
                    "tasks_remaining": max(0, self.policy.max_tasks - self.tasks_submitted - self._reserved_tasks),
                    "cost_spent": self.cost_spent,
                    "cost_remaining": max(0.0, self.policy.max_cost_units - self.cost_spent - self._reserved_cost),
                    "in_flight_tasks": self._reserved_tasks, "in_flight_cost": self._reserved_cost,
                    "history_size": len(self._history)}


# ----- strict oracle validators (TCB-F007/F008/F009/F023) -----

def _is_int(x):
    return isinstance(x, int) and not isinstance(x, bool)


def validate_binary_operation(task: ComputeTask, result: Any) -> bool:
    weights = task.payload.get("weights")
    activations = task.payload.get("activations")
    if not isinstance(weights, (list, tuple)) or not isinstance(activations, (list, tuple)):
        return False
    if not weights or len(weights) == 0:
        return False
    if any(not _is_int(x) or x not in (0, 1) for x in activations):
        return False
    if task.operation == "dot":
        if len(weights) != len(activations) or any(not _is_int(x) or x not in (0, 1) for x in weights):
            return False
        expected = sum((1 if int(w) else -1) * (1 if int(a) else -1) for w, a in zip(weights, activations))
        return _is_int(result) and int(result) == expected
    if task.operation == "linear":
        if not isinstance(weights[0], (list, tuple)) or len(weights[0]) != len(activations):
            return False
        if any(not isinstance(row, (list, tuple)) or len(row) != len(activations) for row in weights):
            return False
        if any(not _is_int(x) or x not in (0, 1) for row in weights for x in row):
            return False
        expected = [sum((1 if int(w) else -1) * (1 if int(a) else -1) for w, a in zip(row, activations)) for row in weights]
        if not isinstance(result, (list, tuple)) or len(result) != len(expected):
            return False
        return all(_is_int(x) and x == e for x, e in zip(result, expected))
    return False


def validate_ternary_operation(task: ComputeTask, result: Any) -> bool:
    weights = task.payload.get("weights")
    activations = task.payload.get("activations")
    if not isinstance(weights, (list, tuple)) or not isinstance(activations, (list, tuple)):
        return False
    if not activations or any(not _is_int(x) or x not in (-1, 0, 1) for x in activations):
        return False
    if task.operation == "dot":
        if len(weights) != len(activations) or any(not _is_int(x) or x not in (-1, 0, 1) for x in weights):
            return False
        expected = sum(int(w) * int(a) for w, a in zip(weights, activations))
        return _is_int(result) and int(result) == expected
    if task.operation == "linear":
        if not weights or any(not isinstance(row, (list, tuple)) or len(row) != len(activations) for row in weights):
            return False
        if any(not _is_int(x) or x not in (-1, 0, 1) for row in weights for x in row):
            return False
        expected = [sum(int(w) * int(a) for w, a in zip(row, activations)) for row in weights]
        if not isinstance(result, (list, tuple)) or len(result) != len(expected):
            return False
        return all(_is_int(x) and x == e for x, e in zip(result, expected))
    return False


def _get_field(obj, name, default=None):
    if isinstance(obj, dict):
        return obj.get(name, default)
    return getattr(obj, name, default)


def _reference_program_fields(program):
    n_qubits = _get_field(program, "n_qubits")
    gates_raw = _get_field(program, "gates", [])
    gates = []
    for g in gates_raw:
        gates.append((_get_field(g, "name"), tuple(_get_field(g, "targets", ())), tuple(_get_field(g, "params", ()) or ())))
    return n_qubits, gates


_SINGLE = {
    "h": ((1, 1), (1, -1)),
    "x": ((0, 1), (1, 0)),
    "y": ((0, -1j), (1j, 0)),
    "z": ((1, 0), (0, -1)),
    "s": ((1, 0), (0, 1j)),
    "t": ((1, 0), (0, 2 ** -0.5 + 1j * 2 ** -0.5)),
}


def _single_matrix(name, params):
    import cmath
    if name in _SINGLE:
        return _SINGLE[name]
    if name == "rx":
        th = params[0] / 2.0
        return ((cmath.cos(th), -1j * cmath.sin(th)), (-1j * cmath.sin(th), cmath.cos(th)))
    if name == "ry":
        th = params[0] / 2.0
        return ((cmath.cos(th), -cmath.sin(th)), (cmath.sin(th), cmath.cos(th)))
    if name == "rz":
        th = params[0] / 2.0
        return ((cmath.exp(-1j * th), 0), (0, cmath.exp(1j * th)))
    raise ValueError("unknown single-qubit gate " + str(name))


def _reference_statevector(program):
    """Independent pure-Python statevector simulator for small circuits."""
    import cmath
    n_qubits, gates = _reference_program_fields(program)
    if not _is_int(n_qubits) or not (1 <= n_qubits <= 10):
        raise ValueError("reference simulator supports 1..10 qubits")
    size = 1 << n_qubits
    state = [1.0 + 0j] + [0j] * (size - 1)
    H = 2 ** -0.5
    for name, targets, params in gates:
        if name in ("h", "x", "y", "z", "s", "t", "rx", "ry", "rz"):
            if len(targets) != 1:
                raise ValueError("bad arity")
            q = targets[0]
            m = _single_matrix(name, params)
            bit = 1 << q
            new = [0j] * size
            for i in range(size):
                j = i ^ bit
                a = state[i] if (i & bit) == 0 else state[j]
                b = state[j] if (i & bit) == 0 else state[i]
                # write using pairs instead below
            for i in range(size):
                if i & bit:
                    continue
                a0, a1 = state[i], state[i | bit]
                new[i] = m[0][0] * a0 + m[0][1] * a1
                new[i | bit] = m[1][0] * a0 + m[1][1] * a1
            state = new
        elif name == "cnot":
            c, t = targets
            new = list(state)
            for i in range(size):
                if (i & (1 << c)) and not (i & (1 << t)):
                    j = i | (1 << t)
                    new[i], new[j] = state[j], state[i]
            state = new
        elif name == "cz":
            c, t = targets
            for i in range(size):
                if (i & (1 << c)) and (i & (1 << t)):
                    state[i] = -state[i]
        elif name == "swap":
            a, b = targets
            new = list(state)
            for i in range(size):
                ba, bb = (i >> a) & 1, (i >> b) & 1
                if ba != bb:
                    j = i ^ (1 << a) ^ (1 << b)
                    new[i] = state[j]
            state = new
        elif name == "toffoli":
            c1, c2, t = targets
            new = list(state)
            for i in range(size):
                if (i & (1 << c1)) and (i & (1 << c2)) and not (i & (1 << t)):
                    j = i | (1 << t)
                    new[i], new[j] = state[j], state[i]
            state = new
        else:
            raise ValueError("unknown gate " + str(name))
    return state


def validate_quantum_operation(task: ComputeTask, result: Any) -> bool:
    program = task.payload.get("program") if isinstance(task.payload, dict) else None
    if program is None:
        return False
    try:
        n_qubits, _gates = _reference_program_fields(program)
        reference = _reference_statevector(program)
    except Exception:
        return False
    shots = task.payload.get("shots", 0)
    if not _is_int(shots) or shots < 0:
        return False
    if getattr(result, "n_qubits", None) != n_qubits or getattr(result, "shots", None) != shots:
        return False
    counts = getattr(result, "counts", None)
    if shots > 0:
        if not isinstance(counts, dict) or not counts:
            return False
        total = 0
        for key, value in counts.items():
            if not isinstance(key, str) or len(key) != n_qubits or any(c not in "01" for c in key):
                return False
            if not _is_int(value) or value < 0:
                return False
            total += value
            idx = int(key[::-1], 2)  # kernel little-endian q0 -> least significant bit
            if abs(reference[idx]) ** 2 <= 1e-12 and abs(reference[int(key, 2)]) ** 2 <= 1e-12:
                return False  # observed outcome has zero reference probability
        return total == shots
    state = getattr(result, "statevector", None)
    if state is None or len(state) != len(reference):
        return False
    # compare up to global phase
    pivot = next((i for i, a in enumerate(reference) if abs(a) > 1e-9), None)
    if pivot is None:
        return False
    phase = state[pivot] / reference[pivot]
    if abs(abs(phase) - 1.0) > 1e-6:
        return False
    for a, b in zip(state, reference):
        if abs(a - phase * b) > 1e-5:
            return False
    return True


def default_backends():
    """Existing kernels wrapped with strict validators and explicit scope labels."""
    from .dispatch import ComputeKernel
    from .quantum import Gate, QuantumProgram

    kernel = ComputeKernel()

    def reconstruct_program(prog):
        if isinstance(prog, QuantumProgram):
            return prog
        n_qubits, gates = _reference_program_fields(prog)
        qp = QuantumProgram(int(n_qubits))
        for name, targets, params in gates:
            qp.gates.append(Gate(name, targets, params))
        return qp

    def binary_exec(task: ComputeTask):
        return kernel.execute("BINARY", task.operation, **task.payload)

    def ternary_exec(task: ComputeTask):
        return kernel.execute("TERNARY", task.operation, **task.payload)

    def quantum_exec(task: ComputeTask):
        if "program" not in task.payload:
            raise ValueError("quantum task requires explicit program (TCB-F019)")
        payload = dict(task.payload)
        payload["program"] = reconstruct_program(payload["program"])
        return kernel.execute("QUANTUM", task.operation, **payload)

    return [
        (BackendSpec("binary.generic-host", "binary", ("dot", "linear"), "native_host", version="3.0",
                     notes="Existing binary kernel host operations"), binary_exec, validate_binary_operation),
        (BackendSpec("ternary.simulated-bitpack", "ternary", ("dot", "linear"), "simulated", version="3.0",
                     notes="Balanced ternary over bit masks; not physical ternary CPU"), ternary_exec, validate_ternary_operation),
        (BackendSpec("quantum.local-statevector", "quantum", ("run",), "simulated", version="3.0",
                     notes="Local statevector simulator; not physical QPU"), quantum_exec, validate_quantum_operation),
    ]

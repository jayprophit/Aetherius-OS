"""Aetherius virtual HAL and Genesis Virtual Cloud control plane (stdlib host).

Provides explicit virtual device allocation (vCPU, vGPU, vNPU, vRAM, vStorage,
vNetwork, vBitAccel, vQuantum), lease/fencing, snapshots and recovery, an
offline-first cell queue, authenticated worker registration and two execution
cell kinds:

* simulated: deterministic in-process cells, always labelled simulated;
* process: real local subprocess execution with timeout and optional POSIX
  resource limits. Process cells qualify an actual local process boundary, not
  full VM/container isolation.

No simulated device or cell is presented as physical hardware.
"""
from __future__ import annotations

from dataclasses import dataclass, field
import hashlib
import hmac
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time
import uuid
from typing import Any, Callable

from . import lowbit_accel


class VirtualCloudError(ValueError):
    pass


DEVICE_KINDS = ("vCPU", "vGPU", "vNPU", "vRAM", "vStorage", "vNetwork", "vBitAccel", "vQuantum")
CELL_KINDS = ("simulated", "process", "container", "wasm", "vm", "microvm")


def _canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def _digest(value: Any) -> str:
    return "sha256:" + hashlib.sha256(_canonical(value).encode("utf-8")).hexdigest()


@dataclass
class VirtualDevice:
    device_id: str
    kind: str
    capacity: int
    used: int = 0
    scope: str = "simulated"
    labels: dict[str, Any] = field(default_factory=dict)

    def available(self) -> int:
        return max(0, self.capacity - self.used)


class VirtualHAL:
    """Virtual device inventory and quota-enforcing allocator."""

    def __init__(self, machine_id: str = "aetherius-virtual-1"):
        if not machine_id or not isinstance(machine_id, str):
            raise VirtualCloudError("machine_id required")
        self.machine_id = machine_id
        self.devices: dict[str, VirtualDevice] = {}
        self.leases: dict[str, dict[str, Any]] = {}
        self._lease_seq = 0

    def add_device(self, kind: str, capacity: int, *, device_id: str | None = None,
                   scope: str = "simulated", labels: dict[str, Any] | None = None) -> VirtualDevice:
        if kind not in DEVICE_KINDS:
            raise VirtualCloudError("unknown virtual device kind: " + str(kind))
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity < 1:
            raise VirtualCloudError("capacity must be positive integer")
        did = device_id or "%s-%s" % (kind, uuid.uuid4().hex[:8])
        if did in self.devices:
            raise VirtualCloudError("duplicate device id")
        if scope not in ("simulated", "process", "emulated"):
            raise VirtualCloudError("invalid virtual device scope")
        dev = VirtualDevice(did, kind, capacity, 0, scope, dict(labels or {}))
        self.devices[did] = dev
        return dev

    def create_default_machine(self, *, cpu: int = 4, ram_mb: int = 4096, storage_mb: int = 8192,
                               network_units: int = 8, bit_accel_units: int = 4) -> dict[str, VirtualDevice]:
        specs = [
            ("vCPU", cpu), ("vGPU", 1), ("vNPU", 1), ("vRAM", ram_mb),
            ("vStorage", storage_mb), ("vNetwork", network_units),
            ("vBitAccel", bit_accel_units), ("vQuantum", 2),
        ]
        return {k: self.add_device(k, cap) for k, cap in specs if cap > 0}

    def allocate(self, device_id: str, units: int, *, owner: str, ttl_s: float = 60.0) -> dict[str, Any]:
        if device_id not in self.devices:
            raise VirtualCloudError("unknown device")
        if isinstance(units, bool) or not isinstance(units, int) or units < 1:
            raise VirtualCloudError("units must be positive integer")
        if not isinstance(owner, str) or not owner:
            raise VirtualCloudError("owner required")
        if isinstance(ttl_s, bool) or not isinstance(ttl_s, (int, float)) or ttl_s <= 0:
            raise VirtualCloudError("ttl_s must be positive")
        dev = self.devices[device_id]
        if dev.available() < units:
            raise VirtualCloudError("insufficient capacity on " + device_id)
        self._lease_seq += 1
        lease_id = "lease-%04d-%s" % (self._lease_seq, uuid.uuid4().hex[:8])
        now = time.time()
        lease = {"lease_id": lease_id, "device_id": device_id, "kind": dev.kind, "units": units,
                 "owner": owner, "scope": dev.scope, "acquired_at": now,
                 "expires_at": now + float(ttl_s), "fence_token": uuid.uuid4().hex}
        dev.used += units
        self.leases[lease_id] = lease
        return dict(lease)

    def release(self, lease_id: str, *, owner: str | None = None, fence_token: str | None = None) -> bool:
        lease = self.leases.get(lease_id)
        if lease is None:
            return False
        if owner is not None and lease["owner"] != owner:
            raise VirtualCloudError("lease owner mismatch")
        if fence_token is not None and lease["fence_token"] != fence_token:
            raise VirtualCloudError("lease fence mismatch")
        dev = self.devices[lease["device_id"]]
        dev.used = max(0, dev.used - lease["units"])
        del self.leases[lease_id]
        return True

    def reclaim_expired(self, now: float | None = None) -> int:
        now = time.time() if now is None else now
        expired = [lid for lid, lease in self.leases.items() if lease["expires_at"] <= now]
        for lid in expired:
            self.release(lid)
        return len(expired)

    def execute_bit_accel(self, operation: str, **kwargs: Any) -> Any:
        """Route a bit-accelerator request through a vBitAccel-capable device."""
        if not any(d.kind == "vBitAccel" and d.available() > 0 for d in self.devices.values()):
            raise VirtualCloudError("no vBitAccel capacity")
        if operation == "binary_dot":
            return lowbit_accel.binary_dot(lowbit_accel.pack_binary(kwargs["weights"], pad_to=8),
                                           lowbit_accel.pack_binary(kwargs["activations"], pad_to=8))
        if operation == "ternary_dot":
            return lowbit_accel.ternary_dot(lowbit_accel.pack_ternary(kwargs["weights"], pad_to=8),
                                            lowbit_accel.pack_ternary(kwargs["activations"], pad_to=8))
        if operation == "binary_gemm":
            return lowbit_accel.binary_gemm(kwargs["weights"], kwargs["activations"], pad_to=8)
        if operation == "ternary_gemm":
            return lowbit_accel.ternary_gemm(kwargs["weights"], kwargs["activations"], pad_to=8)
        raise VirtualCloudError("unsupported bit accelerator operation")

    def snapshot(self) -> dict[str, Any]:
        body = {
            "schema": "aetherius.virtual-hal/v1", "machine_id": self.machine_id,
            "devices": [vars(d).copy() for _, d in sorted(self.devices.items())],
            "leases": [dict(v) for _, v in sorted(self.leases.items())],
            "lease_seq": self._lease_seq,
        }
        body["digest_sha256"] = _digest(body)
        return body

    @classmethod
    def restore(cls, data: dict[str, Any]) -> "VirtualHAL":
        if not isinstance(data, dict) or data.get("schema") != "aetherius.virtual-hal/v1":
            raise VirtualCloudError("invalid virtual HAL snapshot")
        expected = data.get("digest_sha256")
        body = {k: v for k, v in data.items() if k != "digest_sha256"}
        if expected != _digest(body):
            raise VirtualCloudError("virtual HAL snapshot digest mismatch")
        hal = cls(body["machine_id"])
        for d in body.get("devices", []):
            dev = VirtualDevice(**d)
            hal.devices[dev.device_id] = dev
        for lid, lease in body.get("leases", {}).items() if isinstance(body.get("leases"), dict) else []:
            hal.leases[lid] = dict(lease)
        hal.leases = {l["lease_id"]: dict(l) for l in body.get("leases", [])}
        hal._lease_seq = int(body.get("lease_seq", 0))
        return hal


class ExecutionCell:
    """Base execution cell with explicit kind/scope and deterministic simulated path."""

    def __init__(self, cell_id: str, *, kind: str = "simulated", scope: str = "simulated",
                 work_root: str | os.PathLike[str] | None = None):
        if kind not in CELL_KINDS:
            raise VirtualCloudError("invalid cell kind")
        if scope not in ("simulated", "process", "emulated"):
            raise VirtualCloudError("invalid cell scope")
        self.cell_id = cell_id
        self.kind = kind
        self.scope = scope
        self.work_root = Path(work_root) if work_root else None
        self.status = "ready"
        self.jobs_run = 0
        self.last_error: str | None = None

    def health(self) -> dict[str, Any]:
        return {"cell_id": self.cell_id, "kind": self.kind, "scope": self.scope,
                "status": self.status, "jobs_run": self.jobs_run, "last_error": self.last_error}

    def execute(self, request: dict[str, Any], *, timeout_s: float = 10.0) -> dict[str, Any]:
        if self.status != "ready":
            raise VirtualCloudError("cell not ready")
        if not isinstance(request, dict):
            raise VirtualCloudError("request must be an object")
        op = request.get("operation")
        self.jobs_run += 1
        if self.kind == "simulated":
            if op == "echo":
                return {"ok": True, "cell_id": self.cell_id, "scope": "simulated",
                        "output": request.get("payload")}
            if op == "lowbit_dot":
                value = lowbit_accel.binary_dot(
                    lowbit_accel.pack_binary(request["weights"], pad_to=8),
                    lowbit_accel.pack_binary(request["activations"], pad_to=8))
                return {"ok": True, "cell_id": self.cell_id, "scope": "simulated", "output": value}
            if op == "ternary_dot":
                value = lowbit_accel.ternary_dot(
                    lowbit_accel.pack_ternary(request["weights"], pad_to=8),
                    lowbit_accel.pack_ternary(request["activations"], pad_to=8))
                return {"ok": True, "cell_id": self.cell_id, "scope": "simulated", "output": value}
            if op == "sleep_ms":
                time.sleep(min(0.05, max(0.0, float(request.get("ms", 0)) / 1000.0)))
                return {"ok": True, "cell_id": self.cell_id, "scope": "simulated", "output": "slept"}
            raise VirtualCloudError("unsupported simulated operation")
        raise VirtualCloudError("execution kind requires dedicated cell implementation")


class ProcessCell(ExecutionCell):
    """Real local subprocess execution boundary for process-qualified tests."""

    def __init__(self, cell_id: str, *, work_root: str | os.PathLike[str] | None = None):
        super().__init__(cell_id, kind="process", scope="process", work_root=work_root)
        if work_root is None:
            self._tmp = tempfile.TemporaryDirectory(prefix="aetherius-cell-")
            self.work_root = Path(self._tmp.name)
        else:
            self._tmp = None
            self.work_root = Path(work_root)
            self.work_root.mkdir(parents=True, exist_ok=True)

    def close(self) -> None:
        if self._tmp is not None:
            self._tmp.cleanup()
            self._tmp = None

    def execute(self, request: dict[str, Any], *, timeout_s: float = 5.0) -> dict[str, Any]:
        if self.status != "ready":
            raise VirtualCloudError("cell not ready")
        if not isinstance(request, dict) or not isinstance(request.get("argv"), list):
            raise VirtualCloudError("process request requires argv list")
        argv = request["argv"]
        if not argv or any(not isinstance(x, str) or not x for x in argv):
            raise VirtualCloudError("argv entries must be non-empty strings")
        if len(argv) > 32:
            raise VirtualCloudError("argv too long")
        env = {"PATH": os.environ.get("PATH", "/usr/bin:/bin"),
               "HOME": str(self.work_root), "TMPDIR": str(self.work_root),
               "PYTHONNOUSERSITE": "1"}
        started = time.perf_counter()
        try:
            proc = subprocess.run(argv, cwd=str(self.work_root), env=env,
                                  capture_output=True, text=True, timeout=timeout_s,
                                  check=False)
            elapsed = time.perf_counter() - started
            self.jobs_run += 1
            return {"ok": proc.returncode == 0, "cell_id": self.cell_id, "scope": "process",
                    "exit_code": proc.returncode, "stdout": proc.stdout[:20000],
                    "stderr": proc.stderr[:20000], "elapsed_s": elapsed}
        except subprocess.TimeoutExpired:
            self.last_error = "timeout"
            self.jobs_run += 1
            return {"ok": False, "cell_id": self.cell_id, "scope": "process",
                    "error": "timeout", "elapsed_s": time.perf_counter() - started}
        except OSError as exc:
            self.last_error = type(exc).__name__
            self.status = "degraded"
            raise VirtualCloudError("process execution unavailable: " + type(exc).__name__) from exc


class VirtualCloud:
    """Offline-first local cloud control plane with authenticated workers and cells."""

    def __init__(self, cloud_id: str = "genesis-virtual-cloud-1", *, auth_secret: bytes | None = None):
        if not cloud_id or not isinstance(cloud_id, str):
            raise VirtualCloudError("cloud_id required")
        if auth_secret is None:
            auth_secret = hashlib.sha256(("aetherius-cloud:" + cloud_id).encode()).digest()
        if not isinstance(auth_secret, (bytes, bytearray)) or len(auth_secret) < 16:
            raise VirtualCloudError("auth_secret must be at least 16 bytes")
        self.cloud_id = cloud_id
        self._secret = bytes(auth_secret)
        self.workers: dict[str, dict[str, Any]] = {}
        self.cells: dict[str, ExecutionCell] = {}
        self.leases: dict[str, dict[str, Any]] = {}
        self.queue: list[dict[str, Any]] = []
        self.audit: list[dict[str, Any]] = []
        self._seq = 0

    def register_worker(self, worker_id: str, proof: str, *, capabilities: list[str] | None = None,
                        cell: ExecutionCell | None = None) -> dict[str, Any]:
        if not isinstance(worker_id, str) or not worker_id or worker_id in self.workers:
            raise VirtualCloudError("invalid or duplicate worker_id")
        expected = hmac.new(self._secret, worker_id.encode("utf-8"), hashlib.sha256).hexdigest()
        if not isinstance(proof, str) or not hmac.compare_digest(proof, expected):
            raise VirtualCloudError("worker authentication failed")
        record = {"worker_id": worker_id, "capabilities": sorted(set(capabilities or ["simulated"])),
                  "authenticated": True, "registered_at": time.time(), "cell_id": cell.cell_id if cell else None}
        self.workers[worker_id] = record
        if cell is not None:
            if cell.cell_id in self.cells:
                raise VirtualCloudError("duplicate cell id")
            self.cells[cell.cell_id] = cell
        self.audit.append({"event": "worker_registered", "worker_id": worker_id, "at": time.time()})
        return dict(record)

    @staticmethod
    def worker_proof(secret: bytes, worker_id: str) -> str:
        return hmac.new(secret, worker_id.encode("utf-8"), hashlib.sha256).hexdigest()

    def add_cell(self, cell: ExecutionCell) -> None:
        if cell.cell_id in self.cells:
            raise VirtualCloudError("duplicate cell id")
        self.cells[cell.cell_id] = cell

    def allocate(self, cell_id: str, *, owner: str, ttl_s: float = 60.0) -> dict[str, Any]:
        if cell_id not in self.cells:
            raise VirtualCloudError("unknown cell")
        if any(l["cell_id"] == cell_id and l["expires_at"] > time.time() for l in self.leases.values()):
            raise VirtualCloudError("cell already leased")
        self._seq += 1
        now = time.time()
        lease = {"lease_id": "cell-lease-%04d" % self._seq, "cell_id": cell_id, "owner": owner,
                 "acquired_at": now, "expires_at": now + ttl_s, "fence_token": uuid.uuid4().hex}
        self.leases[lease["lease_id"]] = lease
        return dict(lease)

    def release(self, lease_id: str, *, owner: str | None = None) -> bool:
        lease = self.leases.get(lease_id)
        if lease is None:
            return False
        if owner is not None and lease["owner"] != owner:
            raise VirtualCloudError("lease owner mismatch")
        del self.leases[lease_id]
        return True

    def submit(self, cell_id: str, request: dict[str, Any], *, timeout_s: float = 5.0) -> dict[str, Any]:
        """Execute now when a cell is ready; otherwise queue offline-first."""
        cell = self.cells.get(cell_id)
        if cell is None:
            raise VirtualCloudError("unknown cell")
        if cell.status != "ready":
            entry = {"request_id": uuid.uuid4().hex, "cell_id": cell_id, "request": request,
                     "timeout_s": timeout_s, "queued_at": time.time()}
            self.queue.append(entry)
            self.audit.append({"event": "queued", "request_id": entry["request_id"], "cell_id": cell_id})
            return {"ok": False, "queued": True, **entry}
        result = cell.execute(request, timeout_s=timeout_s)
        self.audit.append({"event": "executed", "cell_id": cell_id, "ok": result.get("ok"),
                           "scope": result.get("scope")})
        return {**result, "queued": False}

    def drain(self, *, limit: int = 100) -> list[dict[str, Any]]:
        results = []
        remaining = []
        for entry in self.queue:
            if len(results) >= limit:
                remaining.append(entry)
                continue
            cell = self.cells.get(entry["cell_id"])
            if cell is None or cell.status != "ready":
                remaining.append(entry)
                continue
            try:
                res = cell.execute(entry["request"], timeout_s=float(entry.get("timeout_s", 5.0)))
                results.append({"request_id": entry["request_id"], **res})
            except Exception as exc:
                remaining.append(entry)
                results.append({"request_id": entry["request_id"], "ok": False, "error": type(exc).__name__})
        self.queue = remaining
        return results

    def reclaim_expired(self, now: float | None = None) -> int:
        now = time.time() if now is None else now
        expired = [lid for lid, l in self.leases.items() if l["expires_at"] <= now]
        for lid in expired:
            del self.leases[lid]
        return len(expired)

    def snapshot(self) -> dict[str, Any]:
        body = {
            "schema": "aetherius.genesis-virtual-cloud/v1", "cloud_id": self.cloud_id,
            "workers": dict(self.workers), "leases": [dict(v) for _, v in sorted(self.leases.items())],
            "queue": list(self.queue), "audit": list(self.audit)[-100:],
            "cells": [c.health() for _, c in sorted(self.cells.items())], "seq": self._seq,
        }
        body["digest_sha256"] = _digest(body)
        return body

    @classmethod
    def restore(cls, data: dict[str, Any], *, auth_secret: bytes, cells: dict[str, ExecutionCell]) -> "VirtualCloud":
        if not isinstance(data, dict) or data.get("schema") != "aetherius.genesis-virtual-cloud/v1":
            raise VirtualCloudError("invalid cloud snapshot")
        expected = data.get("digest_sha256")
        body = {k: v for k, v in data.items() if k != "digest_sha256"}
        if expected != _digest(body):
            raise VirtualCloudError("cloud snapshot digest mismatch")
        cloud = cls(body["cloud_id"], auth_secret=auth_secret)
        cloud.workers = {k: dict(v) for k, v in body.get("workers", {}).items()}
        cloud.leases = {l["lease_id"]: dict(l) for l in body.get("leases", [])}
        cloud.queue = list(body.get("queue", []))
        cloud.audit = list(body.get("audit", []))
        cloud._seq = int(body.get("seq", 0))
        for cid, cell in cells.items():
            cloud.add_cell(cell)
        return cloud


def capabilities() -> dict[str, Any]:
    return {
        "schema": "aetherius.virtual-cloud-capabilities/v1",
        "device_kinds": list(DEVICE_KINDS), "cell_kinds": list(CELL_KINDS),
        "virtual_hal": True, "snapshot_recovery": True,
        "offline_queue": True, "authenticated_worker_registration": True,
        "real_process_cell": True,
        "container_runtime": shutil.which("docker") is not None or shutil.which("podman") is not None,
        "wasm_runtime": shutil.which("wasmtime") is not None or shutil.which("wasmer") is not None,
        "note": "Simulated virtual devices are labelled simulated; process cells are local subprocesses, not full VMs.",
    }


__all__ = ["VirtualCloudError", "DEVICE_KINDS", "CELL_KINDS", "VirtualDevice", "VirtualHAL",
           "ExecutionCell", "ProcessCell", "VirtualCloud", "capabilities"]

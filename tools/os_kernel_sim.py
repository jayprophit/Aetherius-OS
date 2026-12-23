"""Microkernel / OS mechanism simulation (SIMULATION ONLY).

Models capability-gated syscalls, paged memory, round-robin/priority scheduling,
IPC mailboxes, in-memory filesystem, process lifecycle and snapshot/restore.
No host kernel, hardware drivers, virtualisation or privileged syscalls are used.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


class KernelError(PermissionError):
    pass


@dataclass
class Process:
    pid: int
    name: str
    caps: set[str]
    priority: int = 1
    state: str = "ready"
    pages: list[int] = field(default_factory=list)
    inbox: list[str] = field(default_factory=list)


class MicroKernelSim:
    PAGE_COUNT = 64
    PAGE_SIZE = 4096

    def __init__(self):
        self.next_pid = 1
        self.processes: dict[int, Process] = {}
        self.frames: set[int] = set()
        self.files: dict[str, bytes] = {}
        self.audit: list[dict[str, Any]] = []
        self.rr_cursor = 0

    def _log(self, event: str, **kw: Any) -> None:
        self.audit.append({"event": event, **kw})

    def spawn(self, name: str, caps: list[str], priority: int = 1) -> Process:
        if not name.strip():
            raise KernelError("name required")
        pid = self.next_pid; self.next_pid += 1
        p = Process(pid, name, set(caps), priority)
        self.processes[pid] = p; self._log("spawn", pid=pid, name=name)
        return p

    def _require(self, pid: int, cap: str) -> Process:
        p = self.processes.get(pid)
        if not p or p.state == "terminated":
            raise KernelError("no such active process")
        if cap not in p.caps and "admin" not in p.caps:
            self._log("capability_denied", pid=pid, cap=cap)
            raise KernelError("missing capability " + cap)
        return p

    def alloc_pages(self, pid: int, count: int) -> list[int]:
        p = self._require(pid, "memory.alloc")
        if count <= 0:
            raise KernelError("count must be positive")
        free = [i for i in range(self.PAGE_COUNT) if i not in self.frames][:count]
        if len(free) < count:
            raise KernelError("out of memory")
        self.frames.update(free); p.pages.extend(free)
        self._log("pages_allocated", pid=pid, frames=free)
        return free

    def free_pages(self, pid: int, count: int) -> None:
        p = self._require(pid, "memory.free")
        if count <= 0 or count > len(p.pages):
            raise KernelError("invalid free count")
        frames = p.pages[-count:]
        p.pages = p.pages[:-count]
        for f in frames: self.frames.discard(f)
        self._log("pages_freed", pid=pid, frames=frames)

    def fs_write(self, pid: int, path: str, data: bytes) -> None:
        if not path.startswith("/") or ".." in path.split("/"):
            raise KernelError("invalid path")
        self._require(pid, "fs.write")
        if isinstance(data, str): data = data.encode()
        self.files[path] = bytes(data)
        self._log("fs_write", pid=pid, path=path, sha256=hashlib.sha256(bytes(data)).hexdigest())

    def fs_read(self, pid: int, path: str) -> bytes:
        self._require(pid, "fs.read")
        try: return self.files[path]
        except KeyError: raise KernelError("file not found") from None

    def send_ipc(self, pid: int, target: int, message: str) -> None:
        self._require(pid, "ipc.send")
        tp = self.processes.get(target)
        if not tp or tp.state == "terminated" or "ipc.receive" not in tp.caps and "admin" not in tp.caps:
            raise KernelError("target unavailable or lacks ipc.receive")
        tp.inbox.append(message); self._log("ipc_send", pid=pid, target=target)

    def recv_ipc(self, pid: int) -> str:
        p = self._require(pid, "ipc.receive")
        if not p.inbox: raise KernelError("inbox empty")
        return p.inbox.pop(0)

    def schedule(self, steps: int = 1) -> list[int]:
        order = []
        for _ in range(steps):
            ready = sorted((p for p in self.processes.values() if p.state == "ready"),
                           key=lambda p: (-p.priority, p.pid))
            if not ready: break
            p = ready[0]
            p.state = "running"; order.append(p.pid)
            self._log("scheduled", pid=p.pid)
            p.state = "ready"
        return order

    def terminate(self, pid: int, actor_pid: int | None = None) -> None:
        if actor_pid is not None:
            self._require(actor_pid, "proc.kill")
        p = self.processes.get(pid)
        if not p or p.state == "terminated":
            raise KernelError("no such active process")
        for f in p.pages: self.frames.discard(f)
        p.pages = []; p.state = "terminated"
        self._log("terminated", pid=pid)

    def checkpoint(self) -> dict[str, Any]:
        data = {"next_pid": self.next_pid, "frames": sorted(self.frames), "files": {k: v.hex() for k, v in sorted(self.files.items())},
                "processes": [{"pid": p.pid, "name": p.name, "caps": sorted(p.caps), "priority": p.priority, "state": p.state, "pages": p.pages, "inbox": p.inbox} for p in sorted(self.processes.values(), key=lambda x: x.pid)]}
        raw = json.dumps(data, sort_keys=True).encode()
        return {"state": data, "hash": hashlib.sha256(raw).hexdigest()}

    @classmethod
    def restore(cls, cp: dict[str, Any]) -> "MicroKernelSim":
        raw = json.dumps(cp["state"], sort_keys=True).encode()
        if hashlib.sha256(raw).hexdigest() != cp.get("hash"):
            raise KernelError("checkpoint hash mismatch")
        k = cls(); st = cp["state"]; k.next_pid = st["next_pid"]; k.frames = set(st["frames"])
        k.files = {p: bytes.fromhex(h) for p, h in st["files"].items()}
        for p in st["processes"]:
            k.processes[p["pid"]] = Process(p["pid"], p["name"], set(p["caps"]), p["priority"], p["state"], list(p["pages"]), list(p["inbox"]))
        return k


__all__ = ["KernelError", "Process", "MicroKernelSim"]

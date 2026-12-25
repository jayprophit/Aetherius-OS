#!/usr/bin/env python3
"""Aetherius Universal Decentralised Fabric (AUDF) local-first foundation.

Hardened local coordination primitives (Stage 21 remediation of AUDF-F001..AUDF-F028):

* immutable canonical event records with deterministic content IDs, size bounds
  and replay rejection (AUDF-F012, F023);
* transactional, lock-protected local event store that survives concurrent
  writers and failed persistence (AUDF-F013, F014, F023);
* pluggable protocol adapter registry with capability-enforced routing, mode
  enforcement, authenticated delivery receipts and bounded exponential-backoff
  outbox (AUDF-F003, F004, F005, F006, F011, F021, F022, F023, F026, F027);
* durable outbox/dead-letter state with crash recovery (AUDF-F011);
* fail-closed signature verification by default, including remote imports;
* LWW-map CRDT with clock bounds, tombstones and deterministic merge
  (AUDF-F018, F025);
* capability grants whose attenuation verifies the parent grant and complete
  delegation chain (AUDF-F017).

Stdlib-only. This module does not provide real network transports, production
cryptography, DID resolution, consensus or wallet execution. Adapters,
signature verifiers, receipt verifiers, authorizers and authority callbacks must
be supplied and independently qualified before such claims can be made.
"""
from __future__ import annotations
from dataclasses import dataclass
import copy
import hashlib
import hmac
import json
import math
import os
import re
import tempfile
import threading
import time
from typing import Any, Callable

try:  # POSIX advisory file locking; absent on some sandboxed platforms.
    import fcntl  # type: ignore
except Exception:  # pragma: no cover - platform dependent
    fcntl = None  # type: ignore

try:  # Windows advisory locking
    import msvcrt  # type: ignore
except Exception:  # pragma: no cover - platform dependent
    msvcrt = None  # type: ignore

_PATH_LOCKS: dict[str, threading.RLock] = {}
_PATH_LOCKS_GUARD = threading.Lock()


def _path_thread_lock(path: str | None) -> threading.RLock | None:
    if not path:
        return None
    key = os.path.abspath(path)
    with _PATH_LOCKS_GUARD:
        lock = _PATH_LOCKS.get(key)
        if lock is None:
            lock = threading.RLock()
            _PATH_LOCKS[key] = lock
        return lock

ADAPTER_ID_RE = re.compile(r"^[a-z][a-z0-9_.-]{1,63}$")
MODES = frozenset({"local_only", "offline", "federated", "hybrid", "centralised"})
REMOTE_MODES = frozenset({"federated", "hybrid", "centralised"})
CAPABILITIES = frozenset({"communication", "storage", "identity", "compute", "ledger", "relay", "discovery"})
FABRIC_PROTOCOLS = (
    {"id": "nostr", "category": "communication", "status": "adapter_interface_only"},
    {"id": "activitypub", "category": "communication", "status": "adapter_interface_only"},
    {"id": "at_protocol", "category": "communication", "status": "adapter_interface_only"},
    {"id": "matrix", "category": "communication", "status": "adapter_interface_only"},
    {"id": "libp2p", "category": "networking", "status": "adapter_interface_only"},
    {"id": "ipfs", "category": "storage", "status": "adapter_interface_only"},
    {"id": "crdt_local", "category": "storage", "status": "local_primitive_implemented"},
    {"id": "blockchain", "category": "ledger", "status": "optional_adapter_interface_only"},
    {"id": "local_file", "category": "storage", "status": "local_primitive_implemented"},
)
EVENT_MAX_BYTES = 1024 * 1024
DEFAULT_MAX_EVENT_BYTES = 64 * 1024
DEFAULT_MAX_QUEUE_DEPTH = 1000
DEFAULT_MAX_DEAD_LETTERS = 1000
DEFAULT_MAX_ATTEMPTS = 5
DEFAULT_RETRY_BASE_DELAY = 1.0
DEFAULT_RETRY_MAX_DELAY = 3600.0
DEFAULT_MAX_EVENTS = 100000
STATE_SCHEMA = "audf.fabricstate/v1"
EVENTLOG_SCHEMA = "audf.eventlog/v1"


class FabricError(ValueError):
    pass


class FrozenDict(dict):
    """Immutable dict used to freeze event payloads (AUDF-F012)."""

    def _immutable(self, *args: Any, **kwargs: Any) -> None:
        raise TypeError("event payload is immutable")

    __setitem__ = _immutable
    __delitem__ = _immutable
    clear = _immutable
    pop = _immutable
    popitem = _immutable
    setdefault = _immutable
    update = _immutable
    __ior__ = _immutable

    def __deepcopy__(self, memo: dict[int, Any]) -> "FrozenDict":
        return self

    def __copy__(self) -> "FrozenDict":
        return self


class FrozenList(list):
    """Immutable list used to freeze event payloads (AUDF-F012)."""

    def _immutable(self, *args: Any, **kwargs: Any) -> None:
        raise TypeError("event payload is immutable")

    __setitem__ = _immutable
    __delitem__ = _immutable
    __iadd__ = _immutable
    __imul__ = _immutable
    append = _immutable
    clear = _immutable
    extend = _immutable
    insert = _immutable
    pop = _immutable
    remove = _immutable
    reverse = _immutable
    sort = _immutable

    def __deepcopy__(self, memo: dict[int, Any]) -> "FrozenList":
        return self

    def __copy__(self) -> "FrozenList":
        return self


def _freeze(value: Any) -> Any:
    if isinstance(value, dict):
        return FrozenDict({k: _freeze(v) for k, v in value.items()})
    if isinstance(value, list):
        return FrozenList(_freeze(v) for v in value)
    return value


def _finite_json(value: Any, depth: int = 0) -> bool:
    if depth > 32:
        return False
    if value is None or isinstance(value, (str, bool, int)):
        return True
    if isinstance(value, float):
        return math.isfinite(value)
    if isinstance(value, list):
        return len(value) <= 10000 and all(_finite_json(v, depth + 1) for v in value)
    if isinstance(value, dict):
        return len(value) <= 10000 and all(isinstance(k, str) and _finite_json(v, depth + 1) for k, v in value.items())
    return False


def _canonical(obj: Any) -> bytes:
    if not _finite_json(obj):
        raise FabricError("value must be finite JSON")
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), allow_nan=False, ensure_ascii=False).encode("utf-8")


def _sha256(obj: Any) -> str:
    return "sha256:" + hashlib.sha256(_canonical(obj)).hexdigest()


def _atomic_write(path: str, payload: Any) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".audf-", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, sort_keys=True, separators=(",", ":"), allow_nan=False)
            f.flush()
            os.fsync(f.fileno())
        for attempt in range(50):
            try:
                os.replace(tmp, path)
                break
            except PermissionError:
                if attempt == 49:
                    raise
                time.sleep(0.02)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


class _FileLock:
    """Thread + inter-process advisory lock around state files (AUDF-F014, F033/F034)."""

    def __init__(self, path: str | None):
        self.path = path
        self.lock_path = (path + ".lock") if path else None
        self._fd: int | None = None
        self._thread_lock = _path_thread_lock(path)
        self._thread_held = False

    def __enter__(self) -> "_FileLock":
        if self._thread_lock is not None:
            self._thread_lock.acquire()
            self._thread_held = True
        if self.lock_path:
            directory = os.path.dirname(os.path.abspath(self.lock_path))
            os.makedirs(directory, exist_ok=True)
            self._fd = os.open(self.lock_path, os.O_CREAT | os.O_RDWR, 0o600)
            try:
                if fcntl is not None:
                    fcntl.flock(self._fd, fcntl.LOCK_EX)
                elif msvcrt is not None:
                    if os.fstat(self._fd).st_size == 0:
                        os.write(self._fd, b"\0")
                    os.lseek(self._fd, 0, 0)
                    msvcrt.locking(self._fd, msvcrt.LK_LOCK, 1)
            except OSError:
                os.close(self._fd)
                self._fd = None
        return self

    def __exit__(self, exc_type, exc, tb) -> None:
        try:
            if self._fd is not None:
                try:
                    if fcntl is not None:
                        fcntl.flock(self._fd, fcntl.LOCK_UN)
                    elif msvcrt is not None:
                        os.lseek(self._fd, 0, 0)
                        msvcrt.locking(self._fd, msvcrt.LK_UNLCK, 1)
                finally:
                    os.close(self._fd)
                    self._fd = None
        finally:
            if self._thread_held and self._thread_lock is not None:
                self._thread_lock.release()
                self._thread_held = False


@dataclass(frozen=True)
class Event:
    author: str
    kind: str
    created_at: int
    payload: dict[str, Any]
    tags: tuple[str, ...] = ()

    def __post_init__(self):
        if not isinstance(self.author, str) or not self.author.strip() or len(self.author) > 256:
            raise FabricError("event author required (bounded non-empty string)")
        if not isinstance(self.kind, str) or not self.kind.strip() or len(self.kind) > 256:
            raise FabricError("event kind required (bounded non-empty string)")
        if isinstance(self.created_at, bool) or not isinstance(self.created_at, int) or self.created_at < 0:
            raise FabricError("created_at must be non-negative integer")
        if not isinstance(self.payload, dict) or not _finite_json(self.payload):
            raise FabricError("event payload must be finite JSON object")
        if not isinstance(self.tags, tuple) or len(self.tags) > 64:
            raise FabricError("event tags must be a bounded tuple of strings")
        if any(not isinstance(t, str) or not t or len(t) > 256 for t in self.tags):
            raise FabricError("event tags must be bounded non-empty strings")
        # Freeze payload deeply so a frozen dataclass cannot be mutated (AUDF-F012).
        frozen = _freeze(copy.deepcopy(self.payload))
        object.__setattr__(self, "payload", frozen)
        if len(_canonical(self.body())) > EVENT_MAX_BYTES:
            raise FabricError("event exceeds maximum canonical size")

    def body(self) -> dict[str, Any]:
        return {"author": self.author, "kind": self.kind, "created_at": self.created_at,
                "payload": self.payload, "tags": list(self.tags)}

    @property
    def event_id(self) -> str:
        return _sha256(self.body())

    def to_dict(self) -> dict[str, Any]:
        return {"event_id": self.event_id, **self.body()}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Event":
        if not isinstance(data, dict):
            raise FabricError("event must be object")
        if set(data) - {"event_id", "author", "kind", "created_at", "payload", "tags"}:
            raise FabricError("event contains unknown fields")
        tags = data.get("tags", [])
        if not isinstance(tags, (list, tuple)):
            raise FabricError("event tags must be a list")
        ev = cls(author=data.get("author"), kind=data.get("kind"),
                 created_at=data.get("created_at"), payload=data.get("payload", {}),
                 tags=tuple(tags))
        if "event_id" in data and data["event_id"] != ev.event_id:
            raise FabricError("event_id does not match canonical content")
        return ev


class LocalEventStore:
    """Transactional append-only local event log.

    Appends are serialised by a thread lock and (where available) an advisory
    file lock; persistence happens before in-memory state is committed so a
    failed write cannot leave phantom events (AUDF-F013, F014).
    """

    def __init__(self, path: str | None = None, *, max_events: int = DEFAULT_MAX_EVENTS):
        if isinstance(max_events, bool) or not isinstance(max_events, int) or max_events < 1:
            raise FabricError("max_events must be a positive integer")
        self.path = path
        self.max_events = max_events
        self._lock = threading.RLock()
        self._file_sig: tuple[int, int, int] | None = None
        self.events: list[dict[str, Any]] = []
        self.seen: set[str] = set()
        if path and os.path.exists(path):
            self._load()

    def _stat(self) -> tuple[int, int, int] | None:
        if not self.path or not os.path.exists(self.path):
            return None
        st = os.stat(self.path)
        return (st.st_ino, st.st_size, st.st_mtime_ns)

    def _read_file(self) -> tuple[list[dict[str, Any]], set[str]]:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("schema") != EVENTLOG_SCHEMA:
            raise FabricError("malformed event log schema")
        raw_events = data.get("events")
        if not isinstance(raw_events, list):
            raise FabricError("malformed event log events")
        events: list[dict[str, Any]] = []
        seen: set[str] = set()
        for raw in raw_events:
            ev = Event.from_dict(raw)
            if ev.event_id in seen:
                raise FabricError("duplicate event in persisted log")
            seen.add(ev.event_id)
            events.append(ev.to_dict())
        return events, seen

    def _load(self) -> None:
        before = self._stat()
        events, seen = self._read_file()
        self.events, self.seen, self._file_sig = events, seen, before

    def _refresh_if_changed(self) -> None:
        if not self.path:
            return
        before = self._stat()
        if before is None or before == self._file_sig:
            return
        events, seen = self._read_file()
        self.events, self.seen, self._file_sig = events, seen, before

    def _write_events(self, events: list[dict[str, Any]]) -> None:
        if not self.path:
            return
        _atomic_write(self.path, {"schema": EVENTLOG_SCHEMA, "events": events})
        self._file_sig = self._stat()

    def persist(self) -> None:
        with self._lock, _FileLock(self.path):
            self._write_events(self.events)

    def append(self, event: Event) -> bool:
        if not isinstance(event, Event):
            raise FabricError("event object required")
        with self._lock, _FileLock(self.path):
            self._refresh_if_changed()
            if event.event_id in self.seen:
                raise FabricError("duplicate/replayed event")
            if len(self.events) >= self.max_events:
                raise FabricError("event store capacity exceeded")
            candidate = self.events + [event.to_dict()]
            # Persist first; only commit memory if persistence succeeds (AUDF-F013).
            self._write_events(candidate)
            self.events = candidate
            self.seen = self.seen | {event.event_id}
            return True

    def all(self) -> list[dict[str, Any]]:
        with self._lock:
            return copy.deepcopy(self.events)

    def __len__(self) -> int:
        with self._lock:
            return len(self.events)


class ProtocolAdapter:
    """Minimal adapter contract. Subclasses implement real, qualified transports."""
    def __init__(self, adapter_id: str, capabilities: set[str], *, available: bool = True,
                 requires_network: bool = False):
        if not isinstance(adapter_id, str) or not ADAPTER_ID_RE.fullmatch(adapter_id):
            raise FabricError("invalid adapter id")
        if not capabilities or not capabilities.issubset(CAPABILITIES):
            raise FabricError("adapter capabilities must be subset of known capabilities")
        self.adapter_id = adapter_id
        self.capabilities = frozenset(capabilities)
        self.available = bool(available)
        self.requires_network = bool(requires_network)
        self.deliveries = 0

    def send(self, event: Event) -> dict[str, Any]:
        raise NotImplementedError("adapter must implement a qualified transport")

    def health(self) -> dict[str, Any]:
        return {"adapter_id": self.adapter_id, "available": self.available,
                "capabilities": sorted(self.capabilities),
                "requires_network": self.requires_network, "deliveries": self.deliveries}


class FunctionAdapter(ProtocolAdapter):
    """In-process test/local adapter; explicitly not a network or blockchain transport."""
    def __init__(self, adapter_id: str, capabilities: set[str], sender: Callable[[Event], dict[str, Any]] | None = None,
                 *, available: bool = True, requires_network: bool = False):
        super().__init__(adapter_id, capabilities, available=available, requires_network=requires_network)
        self.sender = sender
        self.sent: list[str] = []

    def send(self, event: Event) -> dict[str, Any]:
        if not self.available:
            raise FabricError("adapter unavailable: " + self.adapter_id)
        if self.sender is None:
            raise FabricError("no qualified transport callback for adapter: " + self.adapter_id)
        result = self.sender(event)
        if not isinstance(result, dict) or result.get("ok") is not True:
            raise FabricError("adapter send failed")
        self.deliveries += 1
        self.sent.append(event.event_id)
        return {"ok": True, "adapter_id": self.adapter_id, "receipt": result.get("receipt")}


class FabricRouter:
    """Protocol-agnostic routing with local-first store, durable offline queue,
    capability enforcement, authenticated receipts and exponential-backoff retry."""

    def __init__(self, mode: str = "hybrid", *, store: LocalEventStore | None = None,
                 verify_signature: Callable[[Event], bool] | None = None,
                 require_signature: bool = True,
                 authorizer: Callable[[Event], bool] | None = None,
                 receipt_verifier: Callable[[Event, str, Any], bool] | None = None,
                 require_receipts: bool = False,
                 max_event_bytes: int = DEFAULT_MAX_EVENT_BYTES,
                 max_queue_depth: int = DEFAULT_MAX_QUEUE_DEPTH,
                 max_dead_letters: int = DEFAULT_MAX_DEAD_LETTERS,
                 max_attempts: int = DEFAULT_MAX_ATTEMPTS,
                 retry_base_delay: float = DEFAULT_RETRY_BASE_DELAY,
                 retry_max_delay: float = DEFAULT_RETRY_MAX_DELAY,
                 state_path: str | None = None,
                 clock: Callable[[], float] = time.time):
        if mode not in MODES:
            raise FabricError("unknown fabric mode")
        for name, value in (("max_event_bytes", max_event_bytes), ("max_queue_depth", max_queue_depth),
                            ("max_dead_letters", max_dead_letters)):
            if isinstance(value, bool) or not isinstance(value, int) or value < 1:
                raise FabricError(name + " must be a positive integer")
        if isinstance(max_attempts, bool) or not isinstance(max_attempts, int) or max_attempts < 1:
            raise FabricError("max_attempts must be a positive integer")
        if any(isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(float(v)) or float(v) < 0
               for v in (retry_base_delay, retry_max_delay)):
            raise FabricError("retry delays must be non-negative finite numbers")
        if float(retry_max_delay) < float(retry_base_delay):
            raise FabricError("retry_max_delay must be >= retry_base_delay")
        if not callable(clock):
            raise FabricError("clock callable required")
        for name, cb in (("authorizer", authorizer), ("verify_signature", verify_signature),
                         ("receipt_verifier", receipt_verifier)):
            if cb is not None and not callable(cb):
                raise FabricError(name + " must be callable")
        self.mode = mode
        self.store = store if store is not None else LocalEventStore()
        self.verify_signature = verify_signature
        self.require_signature = bool(require_signature)
        self.authorizer = authorizer
        self.receipt_verifier = receipt_verifier
        self.require_receipts = bool(require_receipts)
        self.max_event_bytes = max_event_bytes
        self.max_queue_depth = max_queue_depth
        self.max_dead_letters = max_dead_letters
        self.max_attempts = max_attempts
        self.retry_base_delay = float(retry_base_delay)
        self.retry_max_delay = float(retry_max_delay)
        self.state_path = state_path
        self.clock = clock
        self._lock = threading.RLock()
        self.adapters: dict[str, ProtocolAdapter] = {}
        self.outbox: list[dict[str, Any]] = []
        self.dead_letter: list[dict[str, Any]] = []
        if state_path and os.path.exists(state_path):
            self._load_state()

    # ----- durable queue state (AUDF-F011) -----

    def _load_state(self) -> None:
        with open(self.state_path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("schema") != STATE_SCHEMA:
            raise FabricError("malformed fabric state schema")
        outbox = data.get("outbox", [])
        dead = data.get("dead_letter", [])
        if not isinstance(outbox, list) or not isinstance(dead, list):
            raise FabricError("malformed fabric state queues")
        if len(outbox) > self.max_queue_depth or len(dead) > self.max_dead_letters:
            raise FabricError("persisted queues exceed configured capacity")
        for item in outbox:
            if not isinstance(item, dict) or "event" not in item:
                raise FabricError("malformed outbox item")
            Event.from_dict(item["event"])  # validates structure/content hash
        for item in dead:
            if not isinstance(item, dict) or "event" not in item:
                raise FabricError("malformed dead-letter item")
        self.outbox = outbox
        self.dead_letter = dead

    def _save_state(self) -> None:
        if not self.state_path:
            return
        _atomic_write(self.state_path, {"schema": STATE_SCHEMA,
                                        "outbox": self.outbox, "dead_letter": self.dead_letter})

    # ----- adapters and policy helpers -----

    def register_adapter(self, adapter: ProtocolAdapter) -> None:
        if not isinstance(adapter, ProtocolAdapter):
            raise FabricError("adapter must implement ProtocolAdapter")
        if adapter.adapter_id in self.adapters:
            raise FabricError("duplicate adapter id")
        self.adapters[adapter.adapter_id] = adapter

    def _mode_allows_remote(self) -> bool:
        return self.mode in REMOTE_MODES

    def _verify(self, event: Event) -> None:
        if self.require_signature and self.verify_signature is None:
            raise FabricError("signature verification required but no verifier configured")
        if self.verify_signature is not None and self.verify_signature(event) is not True:
            raise FabricError("event signature verification failed")

    def _authorise(self, event: Event, authorizer: Callable[[Event], bool] | None) -> None:
        cb = authorizer or self.authorizer
        if not callable(cb):
            raise FabricError("event authorisation required for routing")
        try:
            decision = cb(event)
        except Exception as exc:
            raise FabricError("event authoriser failed: " + type(exc).__name__)
        if decision is not True:
            raise FabricError("event authorisation denied")

    def _candidates(self, required_capability: str | None, prefer_adapter: str | None) -> list[ProtocolAdapter]:
        if not self._mode_allows_remote():
            return []  # offline/local-only never route externally (AUDF-F003)
        if prefer_adapter is not None:
            adapter = self.adapters.get(prefer_adapter)
            if adapter is None:
                return []
            if required_capability is not None and required_capability not in adapter.capabilities:
                return []  # never bypass capability matching (AUDF-F004)
            return [adapter] if adapter.available else []
        if required_capability is not None:
            return [a for a in self.adapters.values()
                    if a.available and required_capability in a.capabilities]
        return [a for a in self.adapters.values() if a.available]

    def _attempt_send(self, adapter: ProtocolAdapter, event: Event) -> dict[str, Any]:
        if not adapter.available:
            raise FabricError("adapter unavailable")
        result = adapter.send(event)
        if not isinstance(result, dict) or result.get("ok") is not True:
            raise FabricError("adapter send failed")
        receipt = result.get("receipt")
        if self.require_receipts and self.receipt_verifier is None:
            # AUDF-F045: requiring receipts without a verifier would accept any
            # non-null receipt string; fail closed instead.
            raise FabricError("require_receipts requires a configured receipt_verifier (AUDF-F045)")
        if self.require_receipts and receipt is None:
            raise FabricError("delivery receipt required (AUDF-F026)")
        verified = False
        if self.receipt_verifier is not None:
            try:
                verified = self.receipt_verifier(event, adapter.adapter_id, receipt) is True
            except Exception:
                verified = False
            if not verified:
                raise FabricError("delivery receipt verification failed (AUDF-F026)")
        return {"ok": True, "adapter_id": adapter.adapter_id, "receipt": receipt,
                "receipt_verified": verified}

    def _backoff(self, attempts: int) -> float:
        delay = self.retry_base_delay * (2 ** max(0, attempts - 1))
        return float(min(self.retry_max_delay, delay))

    def _auth_record(self, authorizer: Callable[[Event], bool] | None) -> dict[str, Any]:
        cb = authorizer or self.authorizer
        return {"required": True, "authorizer_id": getattr(cb, "__name__", "callable"),
                "granted_at": float(self.clock())}

    def _enqueue(self, event: Event, capability: str | None, preferred: str | None,
                 attempts: int, authz: dict[str, Any]) -> None:
        if len(self.outbox) >= self.max_queue_depth:
            raise FabricError("outbox capacity exceeded (AUDF-F023)")
        self.outbox.append({"event": event.to_dict(), "capability": capability,
                            "adapter": preferred, "attempts": attempts,
                            "next_attempt_at": float(self.clock()) + self._backoff(attempts),
                            "authorization": authz})
        self._save_state()

    def _dead_letter(self, item: dict[str, Any], reason: str, at: float) -> None:
        if len(self.dead_letter) >= self.max_dead_letters:
            raise FabricError("dead-letter capacity exceeded (AUDF-F023)")
        entry = dict(item)
        entry["reason"] = reason
        entry["dead_lettered_at"] = at
        self.dead_letter.append(entry)

    # ----- publish / deliver / import -----

    def publish(self, event: Event, *, required_capability: str | None = None,
                prefer_adapter: str | None = None,
                authorizer: Callable[[Event], bool] | None = None) -> dict[str, Any]:
        if not isinstance(event, Event):
            raise FabricError("event object required")
        # Validate routing inputs BEFORE any storage (AUDF-F021).
        if required_capability is not None and required_capability not in CAPABILITIES:
            raise FabricError("unknown required capability")
        if prefer_adapter is not None and (not isinstance(prefer_adapter, str) or not prefer_adapter):
            raise FabricError("prefer_adapter must be a non-empty adapter id")
        if len(_canonical(event.body())) > self.max_event_bytes:
            raise FabricError("event exceeds max_event_bytes (AUDF-F023)")
        if prefer_adapter is not None and required_capability is not None:
            preferred = self.adapters.get(prefer_adapter)
            if preferred is not None and required_capability not in preferred.capabilities:
                raise FabricError("preferred adapter does not provide required capability (AUDF-F004)")
        self._verify(event)
        routing_intent = required_capability is not None or prefer_adapter is not None
        if routing_intent or self._mode_allows_remote():
            self._authorise(event, authorizer)
        if routing_intent and len(self.outbox) >= self.max_queue_depth:
            raise FabricError("outbox capacity exceeded (AUDF-F023)")
        self.store.append(event)

        if not self._mode_allows_remote():
            if routing_intent:
                self._enqueue(event, required_capability, prefer_adapter, 0, self._auth_record(authorizer))
                return {"status": "queued_local", "event_id": event.event_id, "delivered_to": [], "queued": True}
            return {"status": "stored_local", "event_id": event.event_id, "delivered_to": [], "queued": False}

        candidates = self._candidates(required_capability, prefer_adapter)
        if not candidates:
            if routing_intent:
                self._enqueue(event, required_capability, prefer_adapter, 0, self._auth_record(authorizer))
                return {"status": "queued_no_adapter", "event_id": event.event_id, "delivered_to": [], "queued": True}
            return {"status": "stored_local", "event_id": event.event_id, "delivered_to": [], "queued": False}
        errors = []
        for adapter in candidates:
            try:
                sent = self._attempt_send(adapter, event)
                return {"status": "delivered", "event_id": event.event_id,
                        "delivered_to": [adapter.adapter_id], "receipt": sent, "queued": False}
            except Exception as e:
                errors.append({"adapter_id": adapter.adapter_id, "error": type(e).__name__})
        self._enqueue(event, required_capability, prefer_adapter, 1, self._auth_record(authorizer))
        return {"status": "queued_delivery_failed", "event_id": event.event_id,
                "delivered_to": [], "queued": True, "errors": errors}

    def deliver_outbox(self, *, authorizer: Callable[[Event], bool] | None = None,
                       now: float | None = None) -> dict[str, Any]:
        with self._lock:
            if not self._mode_allows_remote():
                # Offline/local-only: queued events must not leave the device (AUDF-F003).
                return {"delivered": [], "remaining": len(self.outbox), "dead_lettered": 0,
                        "deferred": len(self.outbox), "blocked": "mode:" + self.mode}
            current = float(self.clock()) if now is None else float(now)
            if not math.isfinite(current):
                raise FabricError("delivery time must be finite")
            auth = authorizer or self.authorizer
            remaining: list[dict[str, Any]] = []
            delivered: list[dict[str, Any]] = []
            deferred = 0
            dead_before = len(self.dead_letter)
            changed = False
            for item in self.outbox:
                ev = Event.from_dict(item["event"])
                # Queued events are re-verified and re-authorised before delivery (AUDF-F005, F006).
                try:
                    self._verify(ev)
                except FabricError:
                    self._dead_letter(item, "signature_verification_failed", current)
                    changed = True
                    continue
                authz = item.get("authorization") or {}
                if authz.get("required"):
                    if not callable(auth):
                        remaining.append(item); deferred += 1
                        continue
                    try:
                        allowed = auth(ev) is True
                    except Exception:
                        allowed = False
                    if not allowed:
                        self._dead_letter(item, "reauthorisation_denied", current)
                        changed = True
                        continue
                next_at = float(item.get("next_attempt_at", 0.0))
                if current < next_at:
                    remaining.append(item); deferred += 1
                    continue
                cap = item.get("capability")
                preferred = item.get("adapter")
                cand = self._candidates(cap, preferred)
                ok = False
                for a in cand:
                    try:
                        sent = self._attempt_send(a, ev)
                        delivered.append({"event_id": ev.event_id, "adapter_id": a.adapter_id,
                                          "receipt": sent})
                        ok = True
                        changed = True
                        break
                    except Exception:
                        continue
                if ok:
                    continue
                item["attempts"] = int(item.get("attempts", 0)) + 1
                item["next_attempt_at"] = current + self._backoff(item["attempts"])
                changed = True
                if item["attempts"] >= self.max_attempts:
                    self._dead_letter(item, "delivery_attempts_exhausted", current)
                else:
                    remaining.append(item)
            self.outbox = remaining
            if changed:
                self._save_state()
            return {"delivered": delivered, "remaining": len(self.outbox),
                    "dead_lettered": len(self.dead_letter) - dead_before, "deferred": deferred}

    def adapter_health(self) -> list[dict[str, Any]]:
        return [a.health() for a in sorted(self.adapters.values(), key=lambda x: x.adapter_id)]

    def import_remote(self, data: dict[str, Any], *, authorizer: Callable[[Event], bool] | None = None) -> Event:
        """Import a remote event. Signature verification is mandatory (AUDF-F006)."""
        if self.verify_signature is None:
            raise FabricError("remote import requires a configured signature verifier (AUDF-F006)")
        ev = Event.from_dict(data)
        if len(_canonical(ev.body())) > self.max_event_bytes:
            raise FabricError("event exceeds max_event_bytes (AUDF-F023)")
        if self.verify_signature(ev) is not True:
            raise FabricError("remote event signature verification failed (AUDF-F006)")
        cb = authorizer or self.authorizer
        if cb is not None:
            try:
                decision = cb(ev)
            except Exception:
                decision = False
            if decision is not True:
                raise FabricError("remote event import not authorised")
        self.store.append(ev)
        return ev


class LWWMap:
    """Last-writer-wins map CRDT with replica-id tie-break, clock bounds and tombstones.

    Clock bounds use a caller-supplied trusted clock; timestamps beyond
    clock()+max_future_skew are rejected (AUDF-F018). Deletions are recorded as
    tombstones so they survive merge and synchronisation (AUDF-F025).
    """

    def __init__(self, replica_id: str, *, clock: Callable[[], float] = time.time,
                 max_future_skew: float = 300.0, max_entries: int = 100000):
        if not isinstance(replica_id, str) or not replica_id:
            raise FabricError("replica_id required")
        if not callable(clock):
            raise FabricError("trusted clock callable required")
        if isinstance(max_future_skew, bool) or not isinstance(max_future_skew, (int, float)) or not math.isfinite(float(max_future_skew)) or float(max_future_skew) < 0:
            raise FabricError("max_future_skew must be non-negative and finite")
        if isinstance(max_entries, bool) or not isinstance(max_entries, int) or max_entries < 1:
            raise FabricError("max_entries must be a positive integer")
        self.replica_id = replica_id
        self.clock = clock
        self.max_future_skew = float(max_future_skew)
        self.max_entries = max_entries
        self.entries: dict[str, dict[str, Any]] = {}

    def _validate_ts(self, timestamp: Any) -> float:
        if isinstance(timestamp, bool) or not isinstance(timestamp, (int, float)) or not math.isfinite(float(timestamp)) or timestamp < 0:
            raise FabricError("timestamp must be non-negative finite number")
        ts = float(timestamp)
        bound = float(self.clock()) + self.max_future_skew
        if ts > bound:
            raise FabricError("timestamp exceeds trusted clock bound (AUDF-F018)")
        return ts

    def set(self, key: str, value: Any, timestamp: int | float) -> None:
        if not isinstance(key, str) or not key:
            raise FabricError("key required")
        ts = self._validate_ts(timestamp)
        candidate = {"value": _freeze(copy.deepcopy(value)), "ts": ts,
                     "replica": self.replica_id, "deleted": False}
        self._apply(key, candidate)

    def delete(self, key: str, timestamp: int | float) -> None:
        if not isinstance(key, str) or not key:
            raise FabricError("key required")
        ts = self._validate_ts(timestamp)
        candidate = {"value": None, "ts": ts, "replica": self.replica_id, "deleted": True}
        self._apply(key, candidate)

    def _apply(self, key: str, candidate: dict[str, Any]) -> None:
        current = self.entries.get(key)
        if current is None:
            if len(self.entries) >= self.max_entries:
                raise FabricError("CRDT entry capacity exceeded")
            self.entries[key] = candidate
            return
        if self._wins(candidate, current):
            self.entries[key] = candidate

    @staticmethod
    def _wins(a: dict[str, Any], b: dict[str, Any]) -> bool:
        if a["ts"] != b["ts"]:
            return a["ts"] > b["ts"]
        if a["replica"] != b["replica"]:
            return a["replica"] > b["replica"]
        if bool(a.get("deleted")) != bool(b.get("deleted")):
            return bool(a.get("deleted"))  # deterministic: tombstone wins same ts/replica
        return _canonical(a.get("value")) > _canonical(b.get("value"))

    def get(self, key: str, default: Any = None) -> Any:
        entry = self.entries.get(key)
        if not entry or entry.get("deleted"):
            return default
        return copy.deepcopy(entry["value"])

    def keys(self) -> list[str]:
        return sorted(k for k, e in self.entries.items() if not e.get("deleted"))

    def merge(self, other: "LWWMap") -> "LWWMap":
        if not isinstance(other, LWWMap):
            raise FabricError("merge requires LWWMap")
        for key, entry in other.entries.items():
            current = self.entries.get(key)
            if current is None:
                if len(self.entries) >= self.max_entries:
                    raise FabricError("CRDT entry capacity exceeded")
                self.entries[key] = copy.deepcopy(entry)
            elif self._wins(entry, current):
                self.entries[key] = copy.deepcopy(entry)
        return self

    def to_dict(self) -> dict[str, Any]:
        return copy.deepcopy(self.entries)


@dataclass(frozen=True)
class CapabilityGrant:
    grant_id: str
    issuer: str
    subject: str
    abilities: tuple[str, ...]
    caveats: tuple[str, ...] = ()
    proof_ref: str | None = None

    def __post_init__(self):
        for name in ("grant_id", "issuer", "subject"):
            if not isinstance(getattr(self, name), str) or not getattr(self, name).strip():
                raise FabricError(name + " required")
        if not isinstance(self.abilities, tuple) or not self.abilities or any(not isinstance(a, str) or not a for a in self.abilities):
            raise FabricError("abilities must be non-empty tuple")
        if not isinstance(self.caveats, tuple) or any(not isinstance(c, str) for c in self.caveats):
            raise FabricError("caveats must be tuple")

    def canonical_id(self) -> str:
        return _sha256({"issuer": self.issuer, "subject": self.subject,
                        "abilities": sorted(self.abilities), "caveats": sorted(self.caveats),
                        "proof_ref": self.proof_ref})


def _check_parent_verified(parent: CapabilityGrant, verifier: Callable[[CapabilityGrant], bool]) -> None:
    if not callable(verifier):
        raise FabricError("grant verifier callback required")
    try:
        ok = verifier(parent) is True
    except Exception as exc:
        raise FabricError("parent grant verification failed: " + type(exc).__name__)
    if not ok:
        raise FabricError("parent grant verification failed")


def attenuate_grant(parent: CapabilityGrant, *, grant_id: str, subject: str,
                    abilities: list[str] | tuple[str, ...], caveats: tuple[str, ...] = (),
                    verifier: Callable[[CapabilityGrant], bool]) -> CapabilityGrant:
    """Issue a restricted child grant only after verifying the parent (AUDF-F017)."""
    if not isinstance(parent, CapabilityGrant):
        raise FabricError("parent grant required")
    _check_parent_verified(parent, verifier)
    if not isinstance(subject, str) or not subject.strip():
        raise FabricError("subject required")
    wanted = tuple(sorted(set(abilities)))
    if not wanted or not set(wanted).issubset(set(parent.abilities)):
        raise FabricError("attenuated abilities must be a non-empty subset of parent abilities")
    parent_caveats = set(parent.caveats)
    if not set(caveats).issuperset(parent_caveats):
        raise FabricError("child caveats must preserve/restrict parent caveats")
    return CapabilityGrant(grant_id, parent.subject, subject, wanted, tuple(sorted(set(caveats))), parent.grant_id)


def verify_delegation_chain(grants: list[CapabilityGrant] | tuple[CapabilityGrant, ...],
                            verifier: Callable[[CapabilityGrant], bool], *,
                            subject: str | None = None,
                            root_subject: str | None = None) -> bool:
    """Verify an ordered root-to-leaf delegation chain (AUDF-F017)."""
    if not callable(verifier):
        raise FabricError("grant verifier callback required")
    if not isinstance(grants, (list, tuple)) or not grants:
        raise FabricError("delegation chain must be a non-empty ordered sequence")
    seen_ids: set[str] = set()
    previous: CapabilityGrant | None = None
    for grant in grants:
        if not isinstance(grant, CapabilityGrant):
            raise FabricError("delegation chain contains a non-grant entry")
        if grant.grant_id in seen_ids:
            raise FabricError("duplicate grant_id in chain")
        seen_ids.add(grant.grant_id)
        try:
            ok = verifier(grant) is True
        except Exception:
            ok = False
        if not ok:
            raise FabricError("delegation chain grant verification failed: " + grant.grant_id)
        if previous is None:
            if grant.proof_ref is not None:
                raise FabricError("root grant must not reference a parent")
            if root_subject is not None and grant.issuer != root_subject:
                raise FabricError("root grant issuer does not match trusted root")
        else:
            if grant.proof_ref != previous.grant_id:
                raise FabricError("grant proof_ref does not reference its parent grant")
            if grant.issuer != previous.subject:
                raise FabricError("grant issuer is not the parent grant subject")
            if not set(grant.abilities).issubset(set(previous.abilities)):
                raise FabricError("grant abilities exceed parent grant")
            if not set(grant.caveats).issuperset(set(previous.caveats)):
                raise FabricError("grant caveats do not preserve parent caveats")
        previous = grant
    if subject is not None and previous is not None and previous.subject != subject:
        raise FabricError("leaf grant subject does not match requested subject")
    return True


def verify_grant(grant: CapabilityGrant, verifier: Callable[[CapabilityGrant], bool]) -> bool:
    if not isinstance(grant, CapabilityGrant):
        raise FabricError("grant required")
    if not callable(verifier):
        raise FabricError("verifier callback required")
    if verifier(grant) is not True:
        raise FabricError("grant verification failed")
    return True


# ---------------------------------------------------------------------------
# Local symmetric authentication primitives (AUDF-F041)
#
# These are stdlib HMAC-SHA256 verification callbacks for local/in-process
# qualification only. They are NOT a substitute for independently qualified
# production public-key signatures or remote receipt infrastructure; those
# remain caller-supplied external dependencies. Secrets must be supplied by the
# host and never embedded in events, logs or receipts.
# ---------------------------------------------------------------------------

AUTH_FIELD = "_auth"
HMAC_RECEIPT_SCHEMA = "audf.hmac-receipt/v1"


def _unsigned_event_body(event: "Event") -> dict[str, Any]:
    payload = {k: v for k, v in event.payload.items() if k != AUTH_FIELD}
    return {"author": event.author, "kind": event.kind, "created_at": event.created_at,
            "payload": payload, "tags": list(event.tags)}


class HmacEventAuthenticator:
    """HMAC-SHA256 event signing/verification over the canonical unsigned body."""

    def __init__(self, keys: dict[str, bytes]):
        if not isinstance(keys, dict) or not keys:
            raise FabricError("at least one HMAC key is required")
        checked: dict[str, bytes] = {}
        for key_id, secret in keys.items():
            if not isinstance(key_id, str) or not key_id.strip():
                raise FabricError("HMAC key_id required")
            if not isinstance(secret, (bytes, bytearray)) or len(secret) < 16:
                raise FabricError("HMAC secrets must be at least 16 bytes")
            checked[key_id] = bytes(secret)
        self._keys = checked
        self.active_key_id = sorted(checked)[0]

    def _mac(self, key_id: str, event: "Event") -> str:
        return hmac.new(self._keys[key_id], _canonical(_unsigned_event_body(event)), hashlib.sha256).hexdigest()

    def sign(self, event: "Event") -> "Event":
        """Return a new Event carrying an HMAC authentication envelope in its payload."""
        if not isinstance(event, Event):
            raise FabricError("event required")
        clean = {k: copy.deepcopy(v) for k, v in event.payload.items() if k != AUTH_FIELD}
        unsigned = Event(author=event.author, kind=event.kind, created_at=event.created_at,
                         payload=clean, tags=event.tags)
        mac = self._mac(self.active_key_id, unsigned)
        signed_payload = dict(clean)
        signed_payload[AUTH_FIELD] = {"alg": "hmac-sha256", "key_id": self.active_key_id, "mac": mac}
        return Event(author=event.author, kind=event.kind, created_at=event.created_at,
                     payload=signed_payload, tags=event.tags)

    def verify(self, event: "Event") -> bool:
        if not isinstance(event, Event):
            return False
        envelope = event.payload.get(AUTH_FIELD)
        if not isinstance(envelope, dict) or envelope.get("alg") != "hmac-sha256":
            return False
        key_id = envelope.get("key_id")
        mac = envelope.get("mac")
        if not isinstance(key_id, str) or key_id not in self._keys:
            return False
        if not isinstance(mac, str) or len(mac) != 64:
            return False
        try:
            expected = self._mac(key_id, event)
        except Exception:
            return False
        return hmac.compare_digest(expected, mac)


class HmacReceiptVerifier:
    """Issue and verify HMAC-SHA256 delivery receipts (local qualification only)."""

    def __init__(self, keys: dict[str, bytes], *, expected_claim: str = "delivered"):
        if not isinstance(keys, dict) or not keys:
            raise FabricError("at least one HMAC key is required")
        checked: dict[str, bytes] = {}
        for key_id, secret in keys.items():
            if not isinstance(key_id, str) or not key_id.strip():
                raise FabricError("HMAC key_id required")
            if not isinstance(secret, (bytes, bytearray)) or len(secret) < 16:
                raise FabricError("HMAC secrets must be at least 16 bytes")
            checked[key_id] = bytes(secret)
        if not isinstance(expected_claim, str) or not expected_claim:
            raise FabricError("expected_claim required")
        self._keys = checked
        self.issuer_key_id = sorted(checked)[0]
        self.expected_claim = expected_claim

    @staticmethod
    def _receipt_body(event: "Event", adapter_id: str, claim: str) -> dict[str, Any]:
        return {"schema": HMAC_RECEIPT_SCHEMA, "event_id": event.event_id,
                "adapter_id": adapter_id, "claim": claim}

    def issue(self, event: "Event", adapter_id: str, claim: str = "delivered") -> dict[str, Any]:
        if not isinstance(event, Event) or not isinstance(adapter_id, str) or not adapter_id:
            raise FabricError("event and adapter_id required")
        if not isinstance(claim, str) or not claim or len(claim) > 256:
            raise FabricError("claim must be a bounded non-empty string")
        key_id = self.issuer_key_id
        mac = hmac.new(self._keys[key_id], _canonical(self._receipt_body(event, adapter_id, claim)), hashlib.sha256).hexdigest()
        return {"alg": "hmac-sha256", "key_id": key_id, "claim": claim, "mac": mac}

    def verify_receipt(self, event: "Event", adapter_id: str, receipt: Any) -> bool:
        if not isinstance(event, Event) or not isinstance(adapter_id, str) or not isinstance(receipt, dict):
            return False
        if receipt.get("alg") != "hmac-sha256" or receipt.get("schema") not in (None, HMAC_RECEIPT_SCHEMA):
            return False
        key_id = receipt.get("key_id")
        mac = receipt.get("mac")
        claim = receipt.get("claim")
        if not isinstance(key_id, str) or key_id not in self._keys:
            return False
        if not isinstance(mac, str) or len(mac) != 64 or not isinstance(claim, str):
            return False
        # AUDF-F046: a valid MAC over a non-delivery claim (e.g. "rejected")
        # must not count as a successful delivery receipt.
        if claim != self.expected_claim:
            return False
        expected = hmac.new(self._keys[key_id], _canonical(self._receipt_body(event, adapter_id, claim)), hashlib.sha256).hexdigest()
        return hmac.compare_digest(expected, mac)

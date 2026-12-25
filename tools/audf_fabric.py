#!/usr/bin/env python3
"""Aetherius Universal Decentralised Fabric (AUDF) local-first foundation.

Stdlib-only, transport-agnostic coordination primitives:
* canonical event records with deterministic content IDs and replay rejection;
* local-first event store and outbox queue;
* pluggable protocol adapter registry with capability routing/fallback;
* operating-mode policy (local-only/offline/federated/hybrid/centralised) with
  blockchain optional and never mandatory;
* LWW-map CRDT with deterministic merge;
* attenuated capability-grant structure with caller-supplied verification hook.

This module does not provide real network transports, production cryptography,
DID resolution, consensus or wallet execution. Adapters and verifiers must be
supplied and independently qualified before such claims can be made.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import copy
import json
import math
import os
import re
import tempfile
import time
from typing import Any, Callable

ADAPTER_ID_RE = re.compile(r"^[a-z][a-z0-9_.-]{1,63}$")
MODES = frozenset({"local_only", "offline", "federated", "hybrid", "centralised"})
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


class FabricError(ValueError):
    pass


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
    import hashlib
    return "sha256:" + hashlib.sha256(_canonical(obj)).hexdigest()


@dataclass(frozen=True)
class Event:
    author: str
    kind: str
    created_at: int
    payload: dict[str, Any]
    tags: tuple[str, ...] = ()

    def __post_init__(self):
        if not isinstance(self.author, str) or not self.author.strip():
            raise FabricError("event author required")
        if not isinstance(self.kind, str) or not self.kind.strip():
            raise FabricError("event kind required")
        if isinstance(self.created_at, bool) or not isinstance(self.created_at, int) or self.created_at < 0:
            raise FabricError("created_at must be non-negative integer")
        if not isinstance(self.payload, dict) or not _finite_json(self.payload):
            raise FabricError("event payload must be finite JSON object")
        if not isinstance(self.tags, tuple) or any(not isinstance(t, str) for t in self.tags):
            raise FabricError("event tags must be tuple of strings")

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
        ev = cls(author=data.get("author"), kind=data.get("kind"),
                 created_at=data.get("created_at"), payload=data.get("payload", {}),
                 tags=tuple(data.get("tags", [])))
        if "event_id" in data and data["event_id"] != ev.event_id:
            raise FabricError("event_id does not match canonical content")
        return ev


class LocalEventStore:
    """Local-first append-only event log; duplicate/replay event IDs are rejected."""
    def __init__(self, path: str | None = None):
        self.path = path
        self.events: list[dict[str, Any]] = []
        self.seen: set[str] = set()
        if path and os.path.exists(path):
            self._load()

    def _load(self):
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("schema") != "audf.eventlog/v1":
            raise FabricError("malformed event log schema")
        for raw in data.get("events", []):
            ev = Event.from_dict(raw)
            if ev.event_id in self.seen:
                raise FabricError("duplicate event in persisted log")
            self.seen.add(ev.event_id)
            self.events.append(ev.to_dict())

    def append(self, event: Event) -> bool:
        if event.event_id in self.seen:
            raise FabricError("duplicate/replayed event")
        self.seen.add(event.event_id)
        self.events.append(event.to_dict())
        self.persist()
        return True

    def persist(self):
        if not self.path:
            return
        directory = os.path.dirname(os.path.abspath(self.path))
        os.makedirs(directory, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".audf-", dir=directory)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump({"schema": "audf.eventlog/v1", "events": self.events}, f,
                          sort_keys=True, separators=(",", ":"), allow_nan=False)
                f.flush(); os.fsync(f.fileno())
            os.replace(tmp, self.path)
        except Exception:
            try: os.unlink(tmp)
            except OSError: pass
            raise

    def all(self) -> list[dict[str, Any]]:
        return copy.deepcopy(self.events)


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
    """Protocol-agnostic routing with local-first store, offline queue and fallback."""
    def __init__(self, mode: str = "hybrid", *, store: LocalEventStore | None = None,
                 verify_signature: Callable[[Event], bool] | None = None,
                 require_signature: bool = False):
        if mode not in MODES:
            raise FabricError("unknown fabric mode")
        self.mode = mode
        self.store = store or LocalEventStore()
        self.verify_signature = verify_signature
        self.require_signature = require_signature
        self.adapters: dict[str, ProtocolAdapter] = {}
        self.outbox: list[dict[str, Any]] = []
        self.dead_letter: list[dict[str, Any]] = []

    def register_adapter(self, adapter: ProtocolAdapter) -> None:
        if not isinstance(adapter, ProtocolAdapter):
            raise FabricError("adapter must implement ProtocolAdapter")
        if adapter.adapter_id in self.adapters:
            raise FabricError("duplicate adapter id")
        self.adapters[adapter.adapter_id] = adapter

    def _verify(self, event: Event):
        if self.require_signature and self.verify_signature is None:
            raise FabricError("signature verification required but no verifier configured")
        if self.verify_signature is not None and self.verify_signature(event) is not True:
            raise FabricError("event signature verification failed")

    def publish(self, event: Event, *, required_capability: str | None = None,
                prefer_adapter: str | None = None, authorizer: Callable[[Event], bool] | None = None) -> dict[str, Any]:
        if not isinstance(event, Event):
            raise FabricError("event object required")
        if self.mode == "offline" and (prefer_adapter or required_capability):
            # local-first: persist even while offline; queue external route
            pass
        self._verify(event)
        if authorizer is not None and authorizer(event) is not True:
            raise FabricError("event authorisation denied")
        self.store.append(event)
        if self.mode == "local_only" or self.mode == "offline":
            if required_capability or prefer_adapter:
                self.outbox.append({"event": event.to_dict(), "capability": required_capability,
                                    "adapter": prefer_adapter, "attempts": 0})
                return {"status": "queued_local", "event_id": event.event_id, "delivered_to": [], "queued": True}
            return {"status": "stored_local", "event_id": event.event_id, "delivered_to": [], "queued": False}
        if required_capability is not None and required_capability not in CAPABILITIES:
            raise FabricError("unknown required capability")
        if prefer_adapter is not None:
            candidates = [self.adapters[prefer_adapter]] if prefer_adapter in self.adapters else []
        elif required_capability is not None:
            candidates = [a for a in self.adapters.values()
                          if required_capability in a.capabilities and a.available
                          and not (self.mode == "federated" and a.requires_network and False)]
        else:
            candidates = [a for a in self.adapters.values() if a.available]
        if not candidates:
            if required_capability or prefer_adapter:
                self.outbox.append({"event": event.to_dict(), "capability": required_capability,
                                    "adapter": prefer_adapter, "attempts": 0})
                return {"status": "queued_no_adapter", "event_id": event.event_id, "delivered_to": [], "queued": True}
            return {"status": "stored_local", "event_id": event.event_id, "delivered_to": [], "queued": False}
        errors = []
        for adapter in candidates:
            if not adapter.available:
                errors.append({"adapter_id": adapter.adapter_id, "error": "unavailable"})
                continue
            try:
                receipt = adapter.send(event)
                return {"status": "delivered", "event_id": event.event_id,
                        "delivered_to": [adapter.adapter_id], "receipt": receipt, "queued": False}
            except Exception as e:
                errors.append({"adapter_id": adapter.adapter_id, "error": type(e).__name__})
        self.outbox.append({"event": event.to_dict(), "capability": required_capability,
                            "adapter": prefer_adapter, "attempts": 1})
        return {"status": "queued_delivery_failed", "event_id": event.event_id,
                "delivered_to": [], "queued": True, "errors": errors}

    def deliver_outbox(self) -> dict[str, Any]:
        remaining, delivered = [], []
        for item in self.outbox:
            ev = Event.from_dict(item["event"])
            cap = item.get("capability")
            preferred = item.get("adapter")
            if preferred:
                cand = [self.adapters[preferred]] if preferred in self.adapters else []
            else:
                cand = [a for a in self.adapters.values() if a.available and
                        (cap is None or cap in a.capabilities)]
            ok = False
            for a in cand:
                try:
                    a.send(ev); delivered.append({"event_id": ev.event_id, "adapter_id": a.adapter_id}); ok = True; break
                except Exception:
                    continue
            if not ok:
                item["attempts"] = int(item.get("attempts", 0)) + 1
                if item["attempts"] >= 5:
                    self.dead_letter.append(item)
                else:
                    remaining.append(item)
        self.outbox = remaining
        return {"delivered": delivered, "remaining": len(self.outbox),
                "dead_lettered": len(self.dead_letter)}

    def adapter_health(self) -> list[dict[str, Any]]:
        return [a.health() for a in sorted(self.adapters.values(), key=lambda x: x.adapter_id)]

    def import_remote(self, data: dict[str, Any]) -> Event:
        ev = Event.from_dict(data)
        self._verify(ev)
        self.store.append(ev)
        return ev


class LWWMap:
    """Last-writer-wins map CRDT with deterministic replica-id tie-break."""
    def __init__(self, replica_id: str):
        if not isinstance(replica_id, str) or not replica_id:
            raise FabricError("replica_id required")
        self.replica_id = replica_id
        self.entries: dict[str, dict[str, Any]] = {}

    def set(self, key: str, value: Any, timestamp: int | float) -> None:
        if not isinstance(key, str) or not key:
            raise FabricError("key required")
        if isinstance(timestamp, bool) or not isinstance(timestamp, (int, float)) or not math.isfinite(float(timestamp)) or timestamp < 0:
            raise FabricError("timestamp must be non-negative finite number")
        current = self.entries.get(key)
        candidate = {"value": copy.deepcopy(value), "ts": float(timestamp), "replica": self.replica_id}
        if current is None or self._wins(candidate, current):
            self.entries[key] = candidate

    @staticmethod
    def _wins(a: dict[str, Any], b: dict[str, Any]) -> bool:
        if a["ts"] != b["ts"]:
            return a["ts"] > b["ts"]
        if a["replica"] != b["replica"]:
            return a["replica"] > b["replica"]
        return _canonical(a["value"]) > _canonical(b["value"])

    def get(self, key: str, default: Any = None) -> Any:
        entry = self.entries.get(key)
        return copy.deepcopy(entry["value"]) if entry else default

    def merge(self, other: "LWWMap") -> "LWWMap":
        if not isinstance(other, LWWMap):
            raise FabricError("merge requires LWWMap")
        for key, entry in other.entries.items():
            current = self.entries.get(key)
            if current is None or self._wins(entry, current):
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


def attenuate_grant(parent: CapabilityGrant, *, grant_id: str, subject: str,
                    abilities: list[str] | tuple[str, ...], caveats: tuple[str, ...] = ()) -> CapabilityGrant:
    if not isinstance(parent, CapabilityGrant):
        raise FabricError("parent grant required")
    if not isinstance(subject, str) or not subject.strip():
        raise FabricError("subject required")
    wanted = tuple(sorted(set(abilities)))
    if not wanted or not set(wanted).issubset(set(parent.abilities)):
        raise FabricError("attenuated abilities must be a non-empty subset of parent abilities")
    parent_caveats = set(parent.caveats)
    if not set(caveats).issuperset(parent_caveats):
        raise FabricError("child caveats must preserve/restrict parent caveats")
    return CapabilityGrant(grant_id, parent.subject, subject, wanted, tuple(sorted(set(caveats))), parent.grant_id)


def verify_grant(grant: CapabilityGrant, verifier: Callable[[CapabilityGrant], bool]) -> bool:
    if not isinstance(grant, CapabilityGrant):
        raise FabricError("grant required")
    if not callable(verifier):
        raise FabricError("verifier callback required")
    if verifier(grant) is not True:
        raise FabricError("grant verification failed")
    return True

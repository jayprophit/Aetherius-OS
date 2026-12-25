#!/usr/bin/env python3
"""AUDF protocol negotiation, service discovery, trust and update verification.

Hardened local foundation. Stage 21 remediated AUDF-F001..AUDF-F028.
Stage 22 remediates AUDF-F029..AUDF-F041:

* descriptor version-capability maps are frozen (F029);
* service state is private and read-only externally (F030);
* registry and directory persistence are transactional with rollback on save
  failure (F031, F032);
* mutations take a thread lock plus POSIX advisory file lock and reload remote
  state before writing; a genuine multi-process regression test runs where the
  platform supports processes (F033, F034);
* clock and lease values are validated as finite non-negative numbers (F035);
* endpoint policy rejects private, loopback, link-local, metadata and reserved
  destinations in addition to scheme/credential checks (F036);
* lease renewal authorises the proposed new lease (F037);
* maximum service lease duration is enforced (F038);
* persisted registry/directory files carry a SHA-256 integrity digest and are
  strictly validated on reload (F039).

Stdlib-only. No live network, blockchain, production public-key trust or
qualified remote receipt infrastructure is implemented here. Verification and
authority decisions are delegated to caller-supplied callbacks; a concrete
HMAC-SHA256 symmetric primitive is provided in audf_fabric for local
qualification only (AUDF-F041 boundary remains explicit).
"""
from __future__ import annotations
from dataclasses import dataclass, replace
import hashlib
import hmac
import ipaddress
import json
import math
import os
import re
import tempfile
import threading
import time
import urllib.parse
from types import MappingProxyType
from typing import Any, Callable, Mapping

try:
    import fcntl  # type: ignore
except Exception:  # pragma: no cover - platform dependent
    fcntl = None  # type: ignore

try:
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

PROTOCOL_ID_RE = re.compile(r"^[a-z][a-z0-9_.-]{1,63}$")
SEMVER_RE = re.compile(r"^(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})$")
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
TRUST_STATES = frozenset({"unverified", "reviewed", "trusted", "revoked"})
TRUST_RANK = {"unverified": 0, "reviewed": 1, "trusted": 2, "revoked": 3}
ENDPOINT_SCHEMES = frozenset({"local", "https", "http", "ws", "wss", "nostr", "matrix",
                              "ipfs", "libp2p", "at", "activitypub", "unix"})
LOCAL_ONLY_SCHEMES = frozenset({"local", "unix"})
MAX_ENDPOINT_LENGTH = 2048
MAX_SIGNATURE_LENGTH = 8192
MAX_MANIFEST_LIFETIME = 30 * 86400.0
DEFAULT_CLOCK_SKEW = 300.0
MAX_SERVICE_LEASE_SECONDS = 24 * 3600.0
REGISTRY_SCHEMA = "audf.protocolregistry/v1"
DIRECTORY_SCHEMA = "audf.servicedirectory/v1"
BLOCKED_HOSTNAMES = frozenset({"localhost", "localhost.localdomain", "metadata.google.internal",
                               "instance-data", "metadata"})
BLOCKED_HOST_SUFFIXES = (".localhost", ".local", ".internal", ".home.arpa")


class ProtocolError(ValueError):
    pass


class FrozenDict(dict):
    """Immutable dict used for nested descriptor data (AUDF-F029)."""

    def _immutable(self, *args: Any, **kwargs: Any) -> None:
        raise TypeError("value is immutable")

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


def _semver(v: str) -> tuple[int, int, int]:
    if not isinstance(v, str) or not SEMVER_RE.fullmatch(v):
        raise ProtocolError("invalid canonical semantic version: %r" % (v,))
    parts = tuple(int(x) for x in v.split("."))
    return parts  # type: ignore[return-value]


def _finite_number(value: Any) -> bool:
    return (not isinstance(value, bool)) and isinstance(value, (int, float)) and math.isfinite(float(value))


def _canonical_bytes(payload: Any) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":"), allow_nan=False, ensure_ascii=False).encode("utf-8")


def _integrity_digest(body: Mapping[str, Any], key: bytes | None = None) -> str:
    raw = _canonical_bytes(body)
    if key is None:
        return "sha256:" + hashlib.sha256(raw).hexdigest()
    return "hmac-sha256:" + hmac.new(key, raw, hashlib.sha256).hexdigest()


def _normalise_integrity_key(key: Any) -> bytes | None:
    if key is None:
        return None
    if isinstance(key, str):
        key = key.encode("utf-8")
    if not isinstance(key, (bytes, bytearray)) or len(key) < 16:
        raise ProtocolError("integrity_key must be at least 16 bytes when provided")
    return bytes(key)


def _integrity_algorithm(key: bytes | None) -> str:
    return "hmac-sha256" if key is not None else "sha256"


def _atomic_write_json(path: str, payload: Any) -> None:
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
    """Thread + advisory cross-process lock around a state file (AUDF-F033/F034)."""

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
class EndpointPolicy:
    """Destination policy for service endpoints (AUDF-F015, AUDF-F036)."""
    allowed_schemes: frozenset[str] = ENDPOINT_SCHEMES
    allow_private_networks: bool = False
    allowed_hosts: tuple[str, ...] | None = None
    max_length: int = MAX_ENDPOINT_LENGTH

    def __post_init__(self):
        if not isinstance(self.allowed_schemes, frozenset) or not self.allowed_schemes:
            raise ProtocolError("allowed_schemes must be a non-empty frozenset")
        if not isinstance(self.allow_private_networks, bool):
            raise ProtocolError("allow_private_networks must be boolean")
        if self.allowed_hosts is not None:
            if not isinstance(self.allowed_hosts, tuple) or not self.allowed_hosts or any(
                    not isinstance(h, str) or not h.strip() for h in self.allowed_hosts):
                raise ProtocolError("allowed_hosts must be a non-empty tuple of hostnames")
        if isinstance(self.max_length, bool) or not isinstance(self.max_length, int) or not (16 <= self.max_length <= 8192):
            raise ProtocolError("max_length must be an integer between 16 and 8192")


def _validate_endpoint(endpoint: Any, policy: EndpointPolicy | None = None) -> None:
    if policy is None:
        policy = EndpointPolicy()
    if not isinstance(policy, EndpointPolicy):
        raise ProtocolError("EndpointPolicy required")
    if endpoint is None:
        return
    if not isinstance(endpoint, str) or not endpoint or len(endpoint) > policy.max_length:
        raise ProtocolError("endpoint must be a bounded non-empty string")
    if any(ord(c) < 0x20 or ord(c) == 0x7F or c.isspace() for c in endpoint):
        raise ProtocolError("endpoint must not contain whitespace or control characters")
    if any(c in endpoint for c in ("\\", "\"", "'", "<", ">", "{", "}", "|", "^", "`")):
        raise ProtocolError("endpoint contains unsafe characters")
    parsed = urllib.parse.urlsplit(endpoint)
    scheme = (parsed.scheme or "").lower()
    if scheme not in policy.allowed_schemes:
        raise ProtocolError("endpoint scheme not allowed: " + scheme)
    if parsed.username is not None or parsed.password is not None:
        raise ProtocolError("endpoint must not embed credentials")
    host = parsed.hostname
    if not host:
        raise ProtocolError("endpoint host required")
    if ".." in host:
        raise ProtocolError("invalid endpoint host")
    if scheme in LOCAL_ONLY_SCHEMES:
        if not re.fullmatch(r"[a-z0-9](?:[a-z0-9.-]{0,253}[a-z0-9])?", host):
            raise ProtocolError("invalid local endpoint name")
        return
    # Network schemes: reject loopback, private, link-local, metadata targets unless explicitly allowed.
    host_l = host.lower().rstrip(".")
    if policy.allowed_hosts is not None and host_l not in {h.lower().rstrip(".") for h in policy.allowed_hosts}:
        raise ProtocolError("endpoint host not in policy allowlist")
    ip: ipaddress._BaseAddress | None = None
    try:
        ip = ipaddress.ip_address(host_l)
    except ValueError:
        ip = None
    labels = host_l.split(".")
    if ip is not None:
        if not policy.allow_private_networks and not ip.is_global:
            raise ProtocolError("endpoint IP destination is not permitted by policy (AUDF-F044)")
        return
    # AUDF-F044: dotted numeric shorthands, octal/hex labels and leading zeros are
    # alternative IPv4 encodings accepted by browsers/curl (e.g. 127.1, 0177.0.0.1).
    if labels and all(re.fullmatch(r"(0x[0-9a-f]+|[0-9]+)", label) for label in labels):
        raise ProtocolError("endpoint host uses ambiguous numeric form (AUDF-F044)")
    if any(len(label) > 1 and label.startswith("0") and label.isdigit() for label in labels):
        raise ProtocolError("endpoint host uses ambiguous numeric form (AUDF-F044)")
    if not policy.allow_private_networks:
        if host_l in BLOCKED_HOSTNAMES or any(host_l.endswith(s) for s in BLOCKED_HOST_SUFFIXES):
            raise ProtocolError("endpoint host is a local or metadata name")
        if len(labels) == 1:
            raise ProtocolError("single-label endpoint host not allowed (AUDF-F044)")


@dataclass(frozen=True)
class ProtocolDescriptor:
    protocol_id: str
    versions: tuple[str, ...]
    capabilities: tuple[str, ...]
    status: str = "adapter_interface_only"
    capabilities_by_version: dict[str, tuple[str, ...]] | None = None

    def __post_init__(self):
        if not isinstance(self.protocol_id, str) or not PROTOCOL_ID_RE.fullmatch(self.protocol_id):
            raise ProtocolError("invalid protocol id")
        if not isinstance(self.versions, tuple) or not self.versions:
            raise ProtocolError("versions must be non-empty tuple")
        for v in self.versions:
            _semver(v)
        if len(set(self.versions)) != len(self.versions):
            raise ProtocolError("duplicate protocol versions")
        if not isinstance(self.capabilities, tuple) or not self.capabilities or any(not isinstance(c, str) or not c for c in self.capabilities):
            raise ProtocolError("capabilities must be non-empty strings")
        if self.status not in ("adapter_interface_only", "local_foundation", "implemented"):
            raise ProtocolError("invalid protocol status")
        if self.capabilities_by_version is not None:
            mapping = self.capabilities_by_version
            if not isinstance(mapping, Mapping) or set(mapping) != set(self.versions):
                raise ProtocolError("capabilities_by_version must cover every declared version exactly")
            frozen: dict[str, tuple[str, ...]] = {}
            union: set[str] = set()
            for v, caps in mapping.items():
                if not isinstance(caps, (tuple, list)) or not caps or any(not isinstance(c, str) or not c for c in caps):
                    raise ProtocolError("version capabilities must be non-empty strings")
                frozen[v] = tuple(caps)
                union.update(frozen[v])
            if union != set(self.capabilities):
                raise ProtocolError("descriptor capabilities must equal the union of version capabilities")
            # Freeze nested mapping so the frozen descriptor cannot be mutated (AUDF-F029).
            object.__setattr__(self, "capabilities_by_version", FrozenDict(frozen))

    def capabilities_for(self, version: str) -> tuple[str, ...]:
        _semver(version)
        if version not in self.versions:
            raise ProtocolError("version not declared by protocol descriptor: " + version)
        if self.capabilities_by_version is None:
            return self.capabilities
        return tuple(self.capabilities_by_version[version])

    def to_dict(self) -> dict[str, Any]:
        return {"protocol_id": self.protocol_id, "versions": list(self.versions),
                "capabilities": list(self.capabilities), "status": self.status,
                "capabilities_by_version": ({k: list(v) for k, v in self.capabilities_by_version.items()}
                                            if self.capabilities_by_version is not None else None)}


class ProtocolRegistry:
    """Durable protocol registry with transactional save and cross-process lock (F028, F031, F033)."""

    def __init__(self, path: str | None = None, *, integrity_key: bytes | str | None = None):
        self.path = path
        self.integrity_key = _normalise_integrity_key(integrity_key)
        self._lock = threading.RLock()
        self._protocols: dict[str, ProtocolDescriptor] = {}
        if path and os.path.exists(path):
            self._load()

    def _validate_file(self, data: Any) -> dict[str, ProtocolDescriptor]:
        if not isinstance(data, dict) or data.get("schema") != REGISTRY_SCHEMA:
            raise ProtocolError("malformed protocol registry schema")
        protocols = data.get("protocols")
        if not isinstance(protocols, list):
            raise ProtocolError("malformed protocol registry entries")
        integrity = data.get("integrity")
        expected_alg = _integrity_algorithm(self.integrity_key)
        if (not isinstance(integrity, dict) or integrity.get("algorithm") != expected_alg
                or not isinstance(integrity.get("digest"), str)):
            raise ProtocolError("protocol registry integrity block missing or wrong algorithm (AUDF-F043)")
        expected = _integrity_digest({"schema": REGISTRY_SCHEMA, "protocols": protocols}, self.integrity_key)
        if not hmac.compare_digest(integrity["digest"], expected):
            raise ProtocolError("protocol registry integrity digest mismatch")
        loaded: dict[str, ProtocolDescriptor] = {}
        for raw in protocols:
            if not isinstance(raw, dict):
                raise ProtocolError("malformed protocol record")
            cbv = raw.get("capabilities_by_version")
            desc = ProtocolDescriptor(
                protocol_id=raw.get("protocol_id"),
                versions=tuple(raw.get("versions", [])),
                capabilities=tuple(raw.get("capabilities", [])),
                status=raw.get("status", "adapter_interface_only"),
                capabilities_by_version=({k: tuple(v) for k, v in cbv.items()} if isinstance(cbv, dict) else None),
            )
            if desc.protocol_id in loaded:
                raise ProtocolError("duplicate protocol in registry file")
            loaded[desc.protocol_id] = desc
        return loaded

    def _load(self) -> None:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        loaded = self._validate_file(data)
        self._protocols = loaded

    def _refresh(self) -> None:
        if self.path and os.path.exists(self.path):
            loaded = self._load_current()
            self._protocols = loaded

    def _load_current(self) -> dict[str, ProtocolDescriptor]:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        return self._validate_file(data)

    def _payload(self, protocols: dict[str, ProtocolDescriptor]) -> dict[str, Any]:
        body = {"schema": REGISTRY_SCHEMA,
                "protocols": [protocols[k].to_dict() for k in sorted(protocols)]}
        body["integrity"] = {"algorithm": _integrity_algorithm(self.integrity_key),
                             "digest": _integrity_digest({"schema": REGISTRY_SCHEMA, "protocols": body["protocols"]},
                                                         self.integrity_key)}
        return body

    def _persist(self, candidate: dict[str, ProtocolDescriptor]) -> None:
        if not self.path:
            return
        _atomic_write_json(self.path, self._payload(candidate))

    def register(self, desc: ProtocolDescriptor) -> None:
        if not isinstance(desc, ProtocolDescriptor):
            raise ProtocolError("descriptor required")
        with self._lock, _FileLock(self.path):
            if self.path and os.path.exists(self.path):
                self._protocols = self._load_current()
            if desc.protocol_id in self._protocols:
                raise ProtocolError("duplicate protocol id: " + desc.protocol_id)
            candidate = dict(self._protocols)
            candidate[desc.protocol_id] = desc
            # Persist candidate first; commit memory only on success (AUDF-F031).
            self._persist(candidate)
            self._protocols = candidate

    def get(self, protocol_id: str) -> ProtocolDescriptor:
        with self._lock, _FileLock(self.path):
            # Refresh from disk so cross-process registrations are visible (AUDF-F042).
            if self.path and os.path.exists(self.path):
                self._protocols = self._load_current()
            if protocol_id not in self._protocols:
                raise ProtocolError("unknown protocol: " + str(protocol_id))
            return self._protocols[protocol_id]

    def list(self) -> list[dict[str, Any]]:
        with self._lock, _FileLock(self.path):
            if self.path and os.path.exists(self.path):
                self._protocols = self._load_current()
            return [self._protocols[k].to_dict() for k in sorted(self._protocols)]


def negotiate_protocol(registry: ProtocolRegistry, local_protocol: str, local_versions: list[str] | tuple[str, ...],
                       remote_descriptor: ProtocolDescriptor) -> dict[str, Any]:
    if not isinstance(registry, ProtocolRegistry):
        raise ProtocolError("registry required")
    if not isinstance(remote_descriptor, ProtocolDescriptor):
        raise ProtocolError("remote descriptor required")
    local = registry.get(local_protocol)
    if remote_descriptor.protocol_id != local.protocol_id:
        raise ProtocolError("protocol id mismatch")
    local_versions = tuple(local_versions)
    if not local_versions:
        raise ProtocolError("local_versions required")
    if len(set(local_versions)) != len(local_versions):
        raise ProtocolError("duplicate local versions")
    for v in local_versions:
        _semver(v)
    if not set(local_versions).issubset(set(local.versions)):
        raise ProtocolError("local version not declared by local protocol")
    common = sorted(set(local_versions) & set(remote_descriptor.versions), key=_semver)
    if not common:
        raise ProtocolError("no common protocol version")
    chosen = common[-1]
    # Capabilities are negotiated for the selected version only (AUDF-F019).
    caps = sorted(set(local.capabilities_for(chosen)) & set(remote_descriptor.capabilities_for(chosen)))
    return {"protocol_id": local.protocol_id, "version": chosen,
            "capabilities": caps, "local_status": local.status,
            "remote_status": remote_descriptor.status}


@dataclass(frozen=True)
class ServiceRecord:
    service_id: str
    protocol_id: str
    version: str
    capabilities: tuple[str, ...]
    trust_state: str = "unverified"
    owner_project: str | None = None
    endpoint: Any = None
    lease_expires_at: float | None = None

    def __post_init__(self):
        if not isinstance(self.service_id, str) or not self.service_id.strip() or len(self.service_id) > 128:
            raise ProtocolError("service_id required")
        if not isinstance(self.protocol_id, str) or not PROTOCOL_ID_RE.fullmatch(self.protocol_id):
            raise ProtocolError("invalid protocol_id")
        _semver(self.version)
        if not isinstance(self.capabilities, tuple) or not self.capabilities or any(not isinstance(c, str) or not c for c in self.capabilities):
            raise ProtocolError("capabilities must be non-empty strings")
        if self.trust_state not in TRUST_STATES:
            raise ProtocolError("invalid trust state")
        if self.owner_project is not None and (not isinstance(self.owner_project, str) or not self.owner_project.strip()):
            raise ProtocolError("owner_project must be a non-empty string or None")
        if self.lease_expires_at is not None and (not _finite_number(self.lease_expires_at) or float(self.lease_expires_at) < 0):
            raise ProtocolError("lease_expires_at must be a non-negative finite number")

    def to_dict(self) -> dict[str, Any]:
        return {"service_id": self.service_id, "protocol_id": self.protocol_id, "version": self.version,
                "capabilities": list(self.capabilities), "trust_state": self.trust_state,
                "owner_project": self.owner_project, "endpoint": self.endpoint,
                "lease_expires_at": self.lease_expires_at}

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ServiceRecord":
        if not isinstance(data, dict):
            raise ProtocolError("service record must be object")
        allowed = {"service_id", "protocol_id", "version", "capabilities", "trust_state",
                   "owner_project", "endpoint", "lease_expires_at"}
        if set(data) - allowed:
            raise ProtocolError("service record contains unknown fields")
        caps = data.get("capabilities")
        if not isinstance(caps, list):
            raise ProtocolError("capabilities must be a list")
        return cls(data.get("service_id"), data.get("protocol_id"), data.get("version"),
                   tuple(caps), data.get("trust_state", "unverified"),
                   data.get("owner_project"), data.get("endpoint"), data.get("lease_expires_at"))


class ServiceDirectory:
    """Authenticated, leased, durable, transactional service directory (F002, F016, F024, F028, F030-F039)."""

    def __init__(self, registry: ProtocolRegistry, *, endpoint_schemes: frozenset[str] = ENDPOINT_SCHEMES,
                 path: str | None = None, clock: Callable[[], float] = time.time,
                 endpoint_policy: EndpointPolicy | None = None,
                 max_lease_seconds: float = MAX_SERVICE_LEASE_SECONDS,
                 integrity_key: bytes | str | None = None):
        if not isinstance(registry, ProtocolRegistry):
            raise ProtocolError("protocol registry required")
        if not callable(clock):
            raise ProtocolError("clock callable required")
        if not _finite_number(max_lease_seconds) or float(max_lease_seconds) <= 0:
            raise ProtocolError("max_lease_seconds must be positive and finite")
        if endpoint_policy is None:
            policy = EndpointPolicy(allowed_schemes=frozenset(endpoint_schemes))
        else:
            if not isinstance(endpoint_policy, EndpointPolicy):
                raise ProtocolError("endpoint_policy must be EndpointPolicy")
            policy = endpoint_policy
        self.registry = registry
        self.endpoint_policy = policy
        self.endpoint_schemes = policy.allowed_schemes
        self.path = path
        self.clock = clock
        self.max_lease_seconds = float(max_lease_seconds)
        self.integrity_key = _normalise_integrity_key(integrity_key)
        self._lock = threading.RLock()
        self._services: dict[str, ServiceRecord] = {}
        if path and os.path.exists(path):
            self._load()

    @property
    def services(self) -> Mapping[str, ServiceRecord]:
        """Read-only snapshot; callers cannot modify directory state (AUDF-F030)."""
        with self._lock:
            return MappingProxyType(dict(self._services))

    def _now(self) -> float:
        raw = self.clock()
        if not _finite_number(raw) or float(raw) < 0:
            raise ProtocolError("trusted clock must return a non-negative finite number")  # AUDF-F035
        return float(raw)

    def _validate_file(self, data: Any) -> dict[str, ServiceRecord]:
        if not isinstance(data, dict) or data.get("schema") != DIRECTORY_SCHEMA:
            raise ProtocolError("malformed service directory schema")
        entries = data.get("services")
        if not isinstance(entries, list):
            raise ProtocolError("malformed service directory entries")
        integrity = data.get("integrity")
        expected_alg = _integrity_algorithm(self.integrity_key)
        if (not isinstance(integrity, dict) or integrity.get("algorithm") != expected_alg
                or not isinstance(integrity.get("digest"), str)):
            raise ProtocolError("service directory integrity block missing or wrong algorithm (AUDF-F039/F043)")
        expected = _integrity_digest({"schema": DIRECTORY_SCHEMA, "services": entries}, self.integrity_key)
        if not hmac.compare_digest(integrity["digest"], expected):
            raise ProtocolError("service directory integrity digest mismatch (AUDF-F039)")
        loaded: dict[str, ServiceRecord] = {}
        for raw in entries:
            rec = ServiceRecord.from_dict(raw)
            _validate_endpoint(rec.endpoint, self.endpoint_policy)
            if rec.trust_state == "revoked" and rec.lease_expires_at is None:
                pass  # revoked records need no lease
            elif rec.lease_expires_at is None:
                raise ProtocolError("persisted service record requires lease_expires_at (AUDF-F039)")
            if rec.service_id in loaded:
                raise ProtocolError("duplicate service in directory file")
            desc = self.registry.get(rec.protocol_id)
            if rec.version not in desc.versions:
                raise ProtocolError("persisted service version not supported by protocol descriptor")
            if not set(rec.capabilities).issubset(set(desc.capabilities_for(rec.version))):
                raise ProtocolError("persisted service capabilities exceed version declaration")
            loaded[rec.service_id] = rec
        return loaded

    def _load(self) -> None:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        self._services = self._validate_file(data)

    def _load_current(self) -> dict[str, ServiceRecord]:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        return self._validate_file(data)

    def _persist(self, candidate: dict[str, ServiceRecord]) -> None:
        if not self.path:
            return
        services = [candidate[k].to_dict() for k in sorted(candidate)]
        payload = {"schema": DIRECTORY_SCHEMA, "services": services,
                   "integrity": {"algorithm": _integrity_algorithm(self.integrity_key),
                                 "digest": _integrity_digest({"schema": DIRECTORY_SCHEMA, "services": services},
                                                             self.integrity_key)}}
        _atomic_write_json(self.path, payload)

    @staticmethod
    def _authorise(authorizer: Callable[[ServiceRecord], Any], rec: ServiceRecord, action: str) -> Any:
        if not callable(authorizer):
            raise ProtocolError("%s requires an authenticated authorizer callback" % action)
        try:
            decision = authorizer(rec)
        except ProtocolError:
            raise
        except Exception as exc:  # authorizer failures fail closed
            raise ProtocolError("%s authorizer failed: %s" % (action, type(exc).__name__))
        return decision

    def _lease_limit_check(self, lease_expires_at: Any, now: float) -> float:
        if not _finite_number(lease_expires_at):
            raise ProtocolError("lease_expires_at must be a finite number")
        lease = float(lease_expires_at)
        if lease <= now:
            raise ProtocolError("service lease already expired")
        if lease - now > self.max_lease_seconds:
            raise ProtocolError("service lease exceeds maximum duration (AUDF-F038)")
        return lease

    def register(self, rec: ServiceRecord, *, authorizer: Callable[[ServiceRecord], Any]) -> ServiceRecord:
        if not isinstance(rec, ServiceRecord):
            raise ProtocolError("service record required")
        with self._lock, _FileLock(self.path):
            if self.path and os.path.exists(self.path):
                self._services = self._load_current()
            desc = self.registry.get(rec.protocol_id)
            if rec.version not in desc.versions:
                raise ProtocolError("service version not supported by protocol descriptor")
            if not set(rec.capabilities).issubset(set(desc.capabilities_for(rec.version))):
                raise ProtocolError("service capabilities exceed version declaration")
            _validate_endpoint(rec.endpoint, self.endpoint_policy)
            if rec.lease_expires_at is None:
                raise ProtocolError("service registration requires lease_expires_at (AUDF-F024)")
            now = self._now()
            decision = self._authorise(authorizer, rec, "service registration")
            if decision is True:
                trust = rec.trust_state
            elif isinstance(decision, str):
                trust = decision
            elif decision is False or decision is None:
                raise ProtocolError("service registration not authorised")
            else:
                raise ProtocolError("invalid authorizer decision")
            if trust not in TRUST_STATES or trust == "revoked":
                raise ProtocolError("authorizer cannot grant trust state: %r" % (trust,))
            lease = self._lease_limit_check(rec.lease_expires_at, now)
            if rec.service_id in self._services:
                raise ProtocolError("duplicate service_id: " + rec.service_id)
            stored = replace(rec, trust_state=trust, lease_expires_at=lease)
            candidate = dict(self._services)
            candidate[rec.service_id] = stored
            # Persist candidate before committing memory (AUDF-F032).
            self._persist(candidate)
            self._services = candidate
            return stored

    def renew(self, service_id: str, lease_expires_at: float, *, authorizer: Callable[[ServiceRecord], Any]) -> ServiceRecord:
        with self._lock, _FileLock(self.path):
            if self.path and os.path.exists(self.path):
                self._services = self._load_current()
            rec = self._services.get(service_id)
            if rec is None:
                raise ProtocolError("unknown service: " + str(service_id))
            if rec.trust_state == "revoked":
                raise ProtocolError("cannot renew a revoked service")
            now = self._now()
            lease = self._lease_limit_check(lease_expires_at, now)
            proposed = replace(rec, lease_expires_at=lease)
            # Authorizer sees the proposed new lease, not only the prior record (AUDF-F037).
            decision = self._authorise(authorizer, proposed, "service renewal")
            if decision is not True:
                raise ProtocolError("service renewal not authorised")
            candidate = dict(self._services)
            candidate[service_id] = proposed
            self._persist(candidate)
            self._services = candidate
            return proposed

    def revoke(self, service_id: str, *, authorizer: Callable[[ServiceRecord], Any]) -> None:
        with self._lock, _FileLock(self.path):
            if self.path and os.path.exists(self.path):
                self._services = self._load_current()
            rec = self._services.get(service_id)
            if rec is None:
                raise ProtocolError("unknown service: " + str(service_id))
            decision = self._authorise(authorizer, rec, "service revocation")
            if decision is not True:
                raise ProtocolError("service revocation not authorised")
            candidate = dict(self._services)
            candidate[service_id] = replace(rec, trust_state="revoked")
            self._persist(candidate)
            self._services = candidate

    def discover(self, capability: str, *, protocol_id: str | None = None,
                 require_trusted: bool = True, now: float | None = None) -> list[dict[str, Any]]:
        if not isinstance(capability, str) or not capability:
            raise ProtocolError("capability required")
        if protocol_id is not None:
            self.registry.get(protocol_id)
        current = self._now() if now is None else now
        if not _finite_number(current) or float(current) < 0:
            raise ProtocolError("discovery time must be finite and non-negative")
        current = float(current)
        out = []
        with self._lock, _FileLock(self.path):
            # AUDF-F042: refresh from disk so cross-process revocations and
            # registrations are observed before discovery answers.
            if self.path and os.path.exists(self.path):
                self._services = self._load_current()
            for sid in sorted(self._services):
                rec = self._services[sid]
                if rec.trust_state == "revoked":
                    continue
                if require_trusted and rec.trust_state not in ("trusted", "reviewed"):
                    continue
                if protocol_id is not None and rec.protocol_id != protocol_id:
                    continue
                if rec.lease_expires_at is None or float(rec.lease_expires_at) <= current:
                    continue  # expired or unleased records are never returned (AUDF-F024)
                if capability not in rec.capabilities:
                    continue
                out.append({"service_id": rec.service_id, "protocol_id": rec.protocol_id,
                            "version": rec.version, "capabilities": list(rec.capabilities),
                            "trust_state": rec.trust_state, "owner_project": rec.owner_project,
                            "endpoint": rec.endpoint, "lease_expires_at": rec.lease_expires_at})
        if not out:
            raise ProtocolError("no qualifying service for capability: " + capability)
        return out


@dataclass(frozen=True)
class UpdatePolicy:
    """Independently trusted update acceptance policy (not supplied by the manifest)."""
    threshold: int
    allowed_signers: tuple[str, ...]
    require_expiry: bool = True
    max_manifest_lifetime: float = MAX_MANIFEST_LIFETIME
    current_version: str | None = None
    minimum_version: str | None = None
    require_artifact_bytes: bool = True
    max_clock_skew: float = DEFAULT_CLOCK_SKEW

    def __post_init__(self):
        if isinstance(self.threshold, bool) or not isinstance(self.threshold, int) or self.threshold < 1:
            raise ProtocolError("policy threshold must be a positive integer")
        if not isinstance(self.allowed_signers, tuple) or not self.allowed_signers:
            raise ProtocolError("policy allowed_signers must be a non-empty tuple")
        if any(not isinstance(s, str) or not s.strip() for s in self.allowed_signers):
            raise ProtocolError("policy allowed_signers must be non-empty strings")
        if len(set(self.allowed_signers)) != len(self.allowed_signers):
            raise ProtocolError("policy allowed_signers must be unique")
        if self.threshold > len(self.allowed_signers):
            raise ProtocolError("policy threshold exceeds number of allowed signers")
        if not _finite_number(self.max_manifest_lifetime) or float(self.max_manifest_lifetime) <= 0:
            raise ProtocolError("policy max_manifest_lifetime must be positive and finite")
        if self.current_version is not None:
            _semver(self.current_version)
        if self.minimum_version is not None:
            _semver(self.minimum_version)
        if not _finite_number(self.max_clock_skew) or float(self.max_clock_skew) < 0:
            raise ProtocolError("policy max_clock_skew must be non-negative and finite")
        if not isinstance(self.require_expiry, bool) or not isinstance(self.require_artifact_bytes, bool):
            raise ProtocolError("policy flags must be booleans")


def verify_artifact_bytes(manifest: dict[str, Any], artifact_bytes: bytes | bytearray) -> str:
    if not isinstance(manifest, dict) or not isinstance(manifest.get("artifact_sha256"), str):
        raise ProtocolError("manifest artifact_sha256 required")
    if not DIGEST_RE.fullmatch(manifest["artifact_sha256"]):
        raise ProtocolError("artifact_sha256 must be sha256 hex digest")
    if not isinstance(artifact_bytes, (bytes, bytearray)):
        raise ProtocolError("artifact bytes required")
    actual = "sha256:" + hashlib.sha256(bytes(artifact_bytes)).hexdigest()
    if actual != manifest["artifact_sha256"]:
        raise ProtocolError("artifact digest mismatch: declared %s actual %s" % (manifest["artifact_sha256"], actual))
    return actual


def verify_update_manifest(manifest: dict[str, Any], verifiers: dict[str, Callable[[dict[str, Any], str, str], bool]],
                           policy: UpdatePolicy, *, now: int | float | None = None,
                           artifact_bytes: bytes | bytearray | None = None) -> dict[str, Any]:
    if not isinstance(policy, UpdatePolicy):
        raise ProtocolError("trusted UpdatePolicy required (manifest cannot supply its own threshold)")
    if not isinstance(manifest, dict):
        raise ProtocolError("manifest must be object")
    for field in ("release_id", "version", "artifact_sha256"):
        if not isinstance(manifest.get(field), str) or not manifest[field]:
            raise ProtocolError("manifest %s required" % field)
    if len(manifest["release_id"]) > 256:
        raise ProtocolError("manifest release_id too long")
    version = _semver(manifest["version"])
    if not DIGEST_RE.fullmatch(manifest["artifact_sha256"]):
        raise ProtocolError("artifact_sha256 must be sha256 hex digest")
    if "threshold" in manifest:
        supplied = manifest["threshold"]
        if isinstance(supplied, bool) or not isinstance(supplied, int) or supplied != policy.threshold:
            raise ProtocolError("manifest threshold conflicts with trusted policy threshold")
    if not isinstance(verifiers, dict) or not verifiers:
        raise ProtocolError("verifier callbacks required")
    current = time.time() if now is None else now
    if not _finite_number(current):
        raise ProtocolError("trusted time must be finite")
    current = float(current)
    expires = manifest.get("expires_at")
    if expires is None:
        if policy.require_expiry:
            raise ProtocolError("update manifest expiry required by trusted policy")
        expires_value = None
    else:
        if not _finite_number(expires):
            raise ProtocolError("expires_at must be a finite number")
        expires_value = float(expires)
        if expires_value <= current:
            raise ProtocolError("update manifest expired")
        if expires_value - current > float(policy.max_manifest_lifetime):
            raise ProtocolError("update manifest expiry exceeds trusted policy lifetime")
    issued = manifest.get("issued_at")
    if issued is not None:
        if not _finite_number(issued):
            raise ProtocolError("issued_at must be a finite number")
        issued_value = float(issued)
        if issued_value > current + float(policy.max_clock_skew):
            raise ProtocolError("update manifest issued_at is in the future")
        if expires_value is not None and expires_value <= issued_value:
            raise ProtocolError("update manifest expiry precedes issued_at")
    if policy.current_version is not None and version <= _semver(policy.current_version):
        raise ProtocolError("update version %s would roll back or repeat installed version %s"
                            % (manifest["version"], policy.current_version))
    if policy.minimum_version is not None and version < _semver(policy.minimum_version):
        raise ProtocolError("update version %s below trusted minimum %s"
                            % (manifest["version"], policy.minimum_version))
    digest_verified = False
    if artifact_bytes is None:
        if policy.require_artifact_bytes:
            raise ProtocolError("artifact bytes required by trusted policy to verify declared digest")
    else:
        verify_artifact_bytes(manifest, artifact_bytes)
        digest_verified = True
    sigs = manifest.get("signatures")
    if not isinstance(sigs, list) or not sigs or len(sigs) > 128:
        raise ProtocolError("signatures list required")
    allowed = set(policy.allowed_signers)
    valid_signers: set[str] = set()
    valid_keys: set[str] = set()
    rejected: list[str] = []
    seen_entries: set[tuple[str, str, str]] = set()
    for entry in sigs:
        if not isinstance(entry, dict) or not isinstance(entry.get("signer"), str) or not isinstance(entry.get("signature"), str):
            raise ProtocolError("malformed signature entry")
        signer, sig = entry["signer"], entry["signature"]
        key_id = entry.get("key_id", signer)
        if not isinstance(key_id, str) or not key_id.strip():
            raise ProtocolError("malformed signature key_id")
        if not sig or len(sig) > MAX_SIGNATURE_LENGTH:
            raise ProtocolError("malformed signature value")
        if signer not in allowed:
            rejected.append(signer)
            continue
        if (signer, key_id, sig) in seen_entries:
            continue
        seen_entries.add((signer, key_id, sig))
        cb = verifiers.get(signer)
        if not callable(cb):
            continue
        try:
            ok = cb(manifest, signer, sig)
        except Exception:
            ok = False
        if ok is True:
            valid_signers.add(signer)
            valid_keys.add(key_id)
    counted = min(len(valid_signers), len(valid_keys))
    if counted < policy.threshold:
        raise ProtocolError("threshold not met: %d valid unique authorised signers of %d required"
                            % (counted, policy.threshold))
    return {"ok": True, "release_id": manifest["release_id"], "version": manifest["version"],
            "artifact_sha256": manifest["artifact_sha256"],
            "verified_signers": sorted(valid_signers), "verified_keys": sorted(valid_keys),
            "threshold": policy.threshold, "artifact_digest_verified": digest_verified,
            "expires_at": expires_value, "rejected_signers": sorted(set(rejected))}

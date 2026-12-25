#!/usr/bin/env python3
"""AUDF protocol negotiation, service discovery, trust and update verification.

Hardened local foundation (Stage 21 remediation of AUDF-F001..AUDF-F028).

Stdlib-only. No live network, blockchain or production trust is implemented
here. Cryptographic signature and authority decisions are delegated to
caller-supplied verifier/authorizer callbacks that must come from an
independently qualified adapter or library.

Security properties enforced at this layer:
* update acceptance policy (threshold, allowed signers, expiry, version floor,
  artifact byte digest) is supplied independently of the manifest (AUDF-F001,
  F007, F008, F009, F010);
* service registration, trust assignment, lease renewal and revocation require
  an authenticated authorizer callback (AUDF-F002, F016);
* service endpoints are validated against a scheme allowlist and bounded in
  length (AUDF-F015);
* discovered services carry leases and are filtered for freshness (AUDF-F024);
* protocol capabilities are negotiated per selected version (AUDF-F019);
* semantic versions are canonical only (AUDF-F020);
* protocol and service registries are durable with atomic writes (AUDF-F028).
"""
from __future__ import annotations
from dataclasses import dataclass, replace
import json
import math
import os
import re
import tempfile
import threading
import time
from typing import Any, Callable

PROTOCOL_ID_RE = re.compile(r"^[a-z][a-z0-9_.-]{1,63}$")
# Canonical semantic versions only: no leading zeros, bounded numeric components.
SEMVER_RE = re.compile(r"^(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})\.(0|[1-9][0-9]{0,8})$")
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
TRUST_STATES = frozenset({"unverified", "reviewed", "trusted", "revoked"})
TRUST_RANK = {"unverified": 0, "reviewed": 1, "trusted": 2, "revoked": 3}
ENDPOINT_SCHEMES = frozenset({"local", "https", "http", "ws", "wss", "nostr", "matrix",
                              "ipfs", "libp2p", "at", "activitypub", "unix"})
MAX_ENDPOINT_LENGTH = 2048
MAX_SIGNATURE_LENGTH = 8192
MAX_MANIFEST_LIFETIME = 30 * 86400.0
DEFAULT_CLOCK_SKEW = 300.0
REGISTRY_SCHEMA = "audf.protocolregistry/v1"
DIRECTORY_SCHEMA = "audf.servicedirectory/v1"


class ProtocolError(ValueError):
    pass


def _semver(v: str) -> tuple[int, int, int]:
    if not isinstance(v, str) or not SEMVER_RE.fullmatch(v):
        raise ProtocolError("invalid canonical semantic version: %r" % (v,))
    parts = tuple(int(x) for x in v.split("."))
    return parts  # type: ignore[return-value]


def _finite_number(value: Any) -> bool:
    return (not isinstance(value, bool)) and isinstance(value, (int, float)) and math.isfinite(float(value))


def _atomic_write_json(path: str, payload: Any) -> None:
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    fd, tmp = tempfile.mkstemp(prefix=".audf-", dir=directory)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(payload, f, sort_keys=True, separators=(",", ":"), allow_nan=False)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _validate_endpoint(endpoint: Any, allowed_schemes: frozenset[str] = ENDPOINT_SCHEMES) -> None:
    if endpoint is None:
        return
    if not isinstance(endpoint, str) or not endpoint or len(endpoint) > MAX_ENDPOINT_LENGTH:
        raise ProtocolError("endpoint must be a bounded non-empty string")
    if any(ord(c) < 0x20 or ord(c) == 0x7F or c.isspace() for c in endpoint):
        raise ProtocolError("endpoint must not contain whitespace or control characters")
    scheme, sep, rest = endpoint.partition("://")
    if not sep or not rest:
        raise ProtocolError("endpoint must use scheme://authority form")
    if scheme.lower() not in allowed_schemes:
        raise ProtocolError("endpoint scheme not allowed: " + scheme.lower())
    authority = rest.split("/", 1)[0]
    if "@" in authority:
        raise ProtocolError("endpoint must not embed credentials")
    if authority.startswith(".") or ".." in authority.split(":")[0].split("."):
        raise ProtocolError("invalid endpoint authority")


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
            if not isinstance(mapping, dict) or set(mapping) != set(self.versions):
                raise ProtocolError("capabilities_by_version must cover every declared version exactly")
            union: set[str] = set()
            for v, caps in mapping.items():
                if not isinstance(caps, tuple) or not caps or any(not isinstance(c, str) or not c for c in caps):
                    raise ProtocolError("version capabilities must be non-empty strings")
                union.update(caps)
            if union != set(self.capabilities):
                raise ProtocolError("descriptor capabilities must equal the union of version capabilities")

    def capabilities_for(self, version: str) -> tuple[str, ...]:
        _semver(version)
        if version not in self.versions:
            raise ProtocolError("version not declared by protocol descriptor: " + version)
        if self.capabilities_by_version is None:
            return self.capabilities
        return self.capabilities_by_version[version]


class ProtocolRegistry:
    """Durable protocol registry (AUDF-F028)."""

    def __init__(self, path: str | None = None):
        self.path = path
        self._lock = threading.RLock()
        self._protocols: dict[str, ProtocolDescriptor] = {}
        if path and os.path.exists(path):
            self._load()

    def _load(self) -> None:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("schema") != REGISTRY_SCHEMA:
            raise ProtocolError("malformed protocol registry schema")
        entries = data.get("protocols")
        if not isinstance(entries, list):
            raise ProtocolError("malformed protocol registry entries")
        loaded: dict[str, ProtocolDescriptor] = {}
        for raw in entries:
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
        self._protocols = loaded

    def _save(self) -> None:
        if not self.path:
            return
        payload = {"schema": REGISTRY_SCHEMA, "protocols": [
            {"protocol_id": p.protocol_id, "versions": list(p.versions),
             "capabilities": list(p.capabilities), "status": p.status,
             "capabilities_by_version": ({k: list(v) for k, v in p.capabilities_by_version.items()}
                                         if p.capabilities_by_version is not None else None)}
            for p in sorted(self._protocols.values(), key=lambda x: x.protocol_id)]}
        _atomic_write_json(self.path, payload)

    def register(self, desc: ProtocolDescriptor) -> None:
        if not isinstance(desc, ProtocolDescriptor):
            raise ProtocolError("descriptor required")
        with self._lock:
            if desc.protocol_id in self._protocols:
                raise ProtocolError("duplicate protocol id: " + desc.protocol_id)
            self._protocols[desc.protocol_id] = desc
            self._save()

    def get(self, protocol_id: str) -> ProtocolDescriptor:
        with self._lock:
            if protocol_id not in self._protocols:
                raise ProtocolError("unknown protocol: " + str(protocol_id))
            return self._protocols[protocol_id]

    def list(self) -> list[dict[str, Any]]:
        with self._lock:
            return [{"protocol_id": p.protocol_id, "versions": list(p.versions),
                     "capabilities": list(p.capabilities), "status": p.status,
                     "capabilities_by_version": ({k: list(v) for k, v in p.capabilities_by_version.items()}
                                                 if p.capabilities_by_version is not None else None)}
                    for p in sorted(self._protocols.values(), key=lambda x: x.protocol_id)]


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
        if not isinstance(self.service_id, str) or not self.service_id.strip():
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
        _validate_endpoint(self.endpoint)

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
    """Authenticated, lease-bounded, durable service directory (AUDF-F002/F016/F024/F028)."""

    def __init__(self, registry: ProtocolRegistry, *, endpoint_schemes: frozenset[str] = ENDPOINT_SCHEMES,
                 path: str | None = None, clock: Callable[[], float] = time.time):
        if not isinstance(registry, ProtocolRegistry):
            raise ProtocolError("protocol registry required")
        if not callable(clock):
            raise ProtocolError("clock callable required")
        self.registry = registry
        self.endpoint_schemes = frozenset(endpoint_schemes)
        self.path = path
        self.clock = clock
        self._lock = threading.RLock()
        self.services: dict[str, ServiceRecord] = {}
        if path and os.path.exists(path):
            self._load()

    def _load(self) -> None:
        with open(self.path, encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict) or data.get("schema") != DIRECTORY_SCHEMA:
            raise ProtocolError("malformed service directory schema")
        entries = data.get("services")
        if not isinstance(entries, list):
            raise ProtocolError("malformed service directory entries")
        loaded: dict[str, ServiceRecord] = {}
        for raw in entries:
            rec = ServiceRecord.from_dict(raw)
            _validate_endpoint(rec.endpoint, self.endpoint_schemes)
            if rec.service_id in loaded:
                raise ProtocolError("duplicate service in directory file")
            loaded[rec.service_id] = rec
        self.services = loaded

    def _save(self) -> None:
        if not self.path:
            return
        _atomic_write_json(self.path, {"schema": DIRECTORY_SCHEMA,
                                       "services": [self.services[k].to_dict() for k in sorted(self.services)]})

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

    def register(self, rec: ServiceRecord, *, authorizer: Callable[[ServiceRecord], Any]) -> ServiceRecord:
        if not isinstance(rec, ServiceRecord):
            raise ProtocolError("service record required")
        with self._lock:
            desc = self.registry.get(rec.protocol_id)
            if rec.version not in desc.versions:
                raise ProtocolError("service version not supported by protocol descriptor")
            if not set(rec.capabilities).issubset(set(desc.capabilities_for(rec.version))):
                raise ProtocolError("service capabilities exceed version declaration")
            _validate_endpoint(rec.endpoint, self.endpoint_schemes)
            if rec.lease_expires_at is None:
                raise ProtocolError("service registration requires lease_expires_at (AUDF-F024)")
            now = float(self.clock())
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
            if float(rec.lease_expires_at) <= now:
                raise ProtocolError("service lease already expired")
            if rec.service_id in self.services:
                raise ProtocolError("duplicate service_id: " + rec.service_id)
            stored = replace(rec, trust_state=trust)
            self.services[rec.service_id] = stored
            self._save()
            return stored

    def renew(self, service_id: str, lease_expires_at: float, *, authorizer: Callable[[ServiceRecord], Any]) -> ServiceRecord:
        if not _finite_number(lease_expires_at) or float(lease_expires_at) <= float(self.clock()):
            raise ProtocolError("renewal lease must be finite and in the future")
        with self._lock:
            rec = self.services.get(service_id)
            if rec is None:
                raise ProtocolError("unknown service: " + str(service_id))
            if rec.trust_state == "revoked":
                raise ProtocolError("cannot renew a revoked service")
            decision = self._authorise(authorizer, rec, "service renewal")
            if decision is not True:
                raise ProtocolError("service renewal not authorised")
            updated = replace(rec, lease_expires_at=float(lease_expires_at))
            self.services[service_id] = updated
            self._save()
            return updated

    def revoke(self, service_id: str, *, authorizer: Callable[[ServiceRecord], Any]) -> None:
        with self._lock:
            rec = self.services.get(service_id)
            if rec is None:
                raise ProtocolError("unknown service: " + str(service_id))
            decision = self._authorise(authorizer, rec, "service revocation")
            if decision is not True:
                raise ProtocolError("service revocation not authorised")
            self.services[service_id] = replace(rec, trust_state="revoked")
            self._save()

    def discover(self, capability: str, *, protocol_id: str | None = None,
                 require_trusted: bool = True, now: float | None = None) -> list[dict[str, Any]]:
        if not isinstance(capability, str) or not capability:
            raise ProtocolError("capability required")
        if protocol_id is not None:
            self.registry.get(protocol_id)
        current = float(self.clock()) if now is None else float(now)
        if not math.isfinite(current):
            raise ProtocolError("discovery time must be finite")
        out = []
        with self._lock:
            for sid in sorted(self.services):
                rec = self.services[sid]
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
    import hashlib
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
    # The manifest may echo the policy threshold but cannot lower or raise it (AUDF-F001).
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

    # Expiry and lifetime (AUDF-F007, AUDF-F008).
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

    # Rollback and downgrade protection (AUDF-F009).
    if policy.current_version is not None and version <= _semver(policy.current_version):
        raise ProtocolError("update version %s would roll back or repeat installed version %s"
                            % (manifest["version"], policy.current_version))
    if policy.minimum_version is not None and version < _semver(policy.minimum_version):
        raise ProtocolError("update version %s below trusted minimum %s"
                            % (manifest["version"], policy.minimum_version))

    # Artifact byte digest verification (AUDF-F010).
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
    # Count unique authorised signing keys; one key cannot satisfy multiple slots (AUDF-F001).
    counted = min(len(valid_signers), len(valid_keys))
    if counted < policy.threshold:
        raise ProtocolError("threshold not met: %d valid unique authorised signers of %d required"
                            % (counted, policy.threshold))
    return {"ok": True, "release_id": manifest["release_id"], "version": manifest["version"],
            "artifact_sha256": manifest["artifact_sha256"],
            "verified_signers": sorted(valid_signers), "verified_keys": sorted(valid_keys),
            "threshold": policy.threshold, "artifact_digest_verified": digest_verified,
            "expires_at": expires_value, "rejected_signers": sorted(set(rejected))}

#!/usr/bin/env python3
"""AUDF protocol negotiation, service discovery, trust and update verification.

Stdlib-only foundation. No live network, blockchain, cryptographic signature or
production trust is implemented here; verification callbacks must be supplied by
independently qualified adapters/libraries.
"""
from __future__ import annotations
from dataclasses import dataclass
import hashlib
import re
import time
from typing import Any, Callable

PROTOCOL_ID_RE = re.compile(r"^[a-z][a-z0-9_.-]{1,63}$")
SEMVER_RE = re.compile(r"^[0-9]+\.[0-9]+\.[0-9]+$")
DIGEST_RE = re.compile(r"^sha256:[0-9a-f]{64}$")
TRUST_STATES = frozenset({"unverified", "reviewed", "trusted", "revoked"})


class ProtocolError(ValueError):
    pass


def _semver(v: str) -> tuple[int, int, int]:
    if not isinstance(v, str) or not SEMVER_RE.fullmatch(v):
        raise ProtocolError("invalid semantic version: %r" % (v,))
    return tuple(int(x) for x in v.split("."))


@dataclass(frozen=True)
class ProtocolDescriptor:
    protocol_id: str
    versions: tuple[str, ...]
    capabilities: tuple[str, ...]
    status: str = "adapter_interface_only"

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


class ProtocolRegistry:
    def __init__(self):
        self._protocols: dict[str, ProtocolDescriptor] = {}

    def register(self, desc: ProtocolDescriptor) -> None:
        if not isinstance(desc, ProtocolDescriptor):
            raise ProtocolError("descriptor required")
        if desc.protocol_id in self._protocols:
            raise ProtocolError("duplicate protocol id: " + desc.protocol_id)
        self._protocols[desc.protocol_id] = desc

    def get(self, protocol_id: str) -> ProtocolDescriptor:
        if protocol_id not in self._protocols:
            raise ProtocolError("unknown protocol: " + str(protocol_id))
        return self._protocols[protocol_id]

    def list(self) -> list[dict[str, Any]]:
        return [{"protocol_id": p.protocol_id, "versions": list(p.versions),
                 "capabilities": list(p.capabilities), "status": p.status}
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
    for v in local_versions:
        _semver(v)
    if not set(local_versions).issubset(set(local.versions)):
        raise ProtocolError("local version not declared by local protocol")
    common = sorted(set(local_versions) & set(remote_descriptor.versions), key=_semver)
    if not common:
        raise ProtocolError("no common protocol version")
    chosen = common[-1]
    caps = sorted(set(local.capabilities) & set(remote_descriptor.capabilities))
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

    def __post_init__(self):
        if not isinstance(self.service_id, str) or not self.service_id:
            raise ProtocolError("service_id required")
        if not isinstance(self.protocol_id, str) or not PROTOCOL_ID_RE.fullmatch(self.protocol_id):
            raise ProtocolError("invalid protocol_id")
        _semver(self.version)
        if not isinstance(self.capabilities, tuple) or not self.capabilities or any(not isinstance(c, str) or not c for c in self.capabilities):
            raise ProtocolError("capabilities must be non-empty strings")
        if self.trust_state not in TRUST_STATES:
            raise ProtocolError("invalid trust state")


class ServiceDirectory:
    def __init__(self, registry: ProtocolRegistry):
        if not isinstance(registry, ProtocolRegistry):
            raise ProtocolError("protocol registry required")
        self.registry = registry
        self.services: dict[str, ServiceRecord] = {}

    def register(self, rec: ServiceRecord) -> None:
        if not isinstance(rec, ServiceRecord):
            raise ProtocolError("service record required")
        desc = self.registry.get(rec.protocol_id)
        if rec.version not in desc.versions:
            raise ProtocolError("service version not supported by protocol descriptor")
        if not set(rec.capabilities).issubset(set(desc.capabilities)):
            raise ProtocolError("service capabilities exceed protocol declaration")
        if rec.service_id in self.services:
            raise ProtocolError("duplicate service_id: " + rec.service_id)
        self.services[rec.service_id] = rec

    def revoke(self, service_id: str) -> None:
        rec = self.services.get(service_id)
        if rec is None:
            raise ProtocolError("unknown service: " + str(service_id))
        self.services[service_id] = ServiceRecord(rec.service_id, rec.protocol_id, rec.version,
                                                  rec.capabilities, "revoked", rec.owner_project, rec.endpoint)

    def discover(self, capability: str, *, protocol_id: str | None = None,
                 require_trusted: bool = True) -> list[dict[str, Any]]:
        if not isinstance(capability, str) or not capability:
            raise ProtocolError("capability required")
        if protocol_id is not None:
            self.registry.get(protocol_id)
        out = []
        for sid in sorted(self.services):
            rec = self.services[sid]
            if rec.trust_state == "revoked":
                continue
            if require_trusted and rec.trust_state not in ("trusted", "reviewed"):
                continue
            if protocol_id is not None and rec.protocol_id != protocol_id:
                continue
            if capability not in rec.capabilities:
                continue
            out.append({"service_id": rec.service_id, "protocol_id": rec.protocol_id,
                        "version": rec.version, "capabilities": list(rec.capabilities),
                        "trust_state": rec.trust_state, "owner_project": rec.owner_project,
                        "endpoint": rec.endpoint})
        if not out:
            raise ProtocolError("no qualifying service for capability: " + capability)
        return out


def verify_update_manifest(manifest: dict[str, Any], verifiers: dict[str, Callable[[dict[str, Any], str, str], bool]],
                           *, now: int | float | None = None) -> dict[str, Any]:
    if not isinstance(manifest, dict):
        raise ProtocolError("manifest must be object")
    for field in ("release_id", "version", "artifact_sha256"):
        if not isinstance(manifest.get(field), str) or not manifest[field]:
            raise ProtocolError("manifest %s required" % field)
    _semver(manifest["version"])
    if not DIGEST_RE.fullmatch(manifest["artifact_sha256"]):
        raise ProtocolError("artifact_sha256 must be sha256 hex digest")
    threshold = manifest.get("threshold")
    if isinstance(threshold, bool) or not isinstance(threshold, int) or threshold < 1:
        raise ProtocolError("threshold must be positive integer")
    sigs = manifest.get("signatures")
    if not isinstance(sigs, list) or not sigs:
        raise ProtocolError("signatures list required")
    if not isinstance(verifiers, dict) or not verifiers:
        raise ProtocolError("verifier callbacks required")
    expires = manifest.get("expires_at")
    if expires is not None:
        if isinstance(expires, bool) or not isinstance(expires, (int, float)):
            raise ProtocolError("expires_at must be numeric")
        current = time.time() if now is None else now
        if float(expires) < float(current):
            raise ProtocolError("update manifest expired")
    valid: set[str] = set()
    seen_signatures: set[tuple[str, str]] = set()
    for entry in sigs:
        if not isinstance(entry, dict) or not isinstance(entry.get("signer"), str) or not isinstance(entry.get("signature"), str):
            raise ProtocolError("malformed signature entry")
        signer, sig = entry["signer"], entry["signature"]
        if (signer, sig) in seen_signatures:
            continue
        seen_signatures.add((signer, sig))
        cb = verifiers.get(signer)
        if not callable(cb):
            continue
        try:
            ok = cb(manifest, signer, sig)
        except Exception:
            ok = False
        if ok is True:
            valid.add(signer)
    if len(valid) < threshold:
        raise ProtocolError("threshold not met: %d valid unique signers of %d required" % (len(valid), threshold))
    return {"ok": True, "release_id": manifest["release_id"], "version": manifest["version"],
            "artifact_sha256": manifest["artifact_sha256"], "verified_signers": sorted(valid),
            "threshold": threshold}

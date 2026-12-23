"""Stdlib implementations for the Aetherius estate protocol layer.

Provides:
- EvidenceLedger: internal hash-chained append-only ledger (no blockchain needed).
- BIP340 Schnorr secp256k1 sign/verify + NIP-01 Nostr event id/sign/verify.
- Simulated onion router (SIM_ONLY, not Tor and not secure encryption).

No private keys are stored, logged, published or derived from user data. The
Nostr helpers are test/verification primitives; live relay publication is
owner-gated and not performed here.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
from dataclasses import dataclass, field
from typing import Any

# ---- secp256k1 / BIP340 Schnorr -------------------------------------------------
P = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEFFFFFC2F
N = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
G = (
    0x79BE667EF9DCBBAC55A06295CE870B07029BFCDB2DCE28D959F2815B16F81798,
    0x483ADA7726A3C4655DA4FBFC0E1108A8FD17B448A68554199C47D08FFB10D4B8,
)


def _inv(x: int, m: int = P) -> int:
    return pow(x % m, m - 2, m)


def _pt_add(a: tuple[int, int] | None, b: tuple[int, int] | None) -> tuple[int, int] | None:
    if a is None:
        return b
    if b is None:
        return a
    x1, y1 = a
    x2, y2 = b
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if a == b:
        lam = (3 * x1 * x1) * _inv(2 * y1) % P
    else:
        lam = (y2 - y1) * _inv(x2 - x1) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def _pt_mul(k: int, pt: tuple[int, int] | None = G) -> tuple[int, int] | None:
    k %= N
    result = None
    addend = pt
    while k:
        if k & 1:
            result = _pt_add(result, addend)
        addend = _pt_add(addend, addend)
        k >>= 1
    return result


def _lift_x(x: int) -> tuple[int, int] | None:
    if x >= P:
        return None
    y_sq = (pow(x, 3, P) + 7) % P
    y = pow(y_sq, (P + 1) // 4, P)
    if (y * y) % P != y_sq:
        return None
    return (x, y if y % 2 == 0 else P - y)


def _tagged_hash(tag: str, msg: bytes) -> bytes:
    th = hashlib.sha256(tag.encode()).digest()
    return hashlib.sha256(th + th + msg).digest()


def _b32(x: int) -> bytes:
    return x.to_bytes(32, "big")


def schnorr_pubkey(seckey: bytes) -> bytes:
    if len(seckey) != 32:
        raise ValueError("seckey must be 32 bytes")
    d0 = int.from_bytes(seckey, "big")
    if not 1 <= d0 < N:
        raise ValueError("seckey out of range")
    pt = _pt_mul(d0)
    assert pt is not None
    return _b32(pt[0])


def schnorr_sign(msg: bytes, seckey: bytes, aux: bytes = b"\x00" * 32) -> bytes:
    """BIP340 sign. msg must be 32 bytes; aux 32 bytes (deterministic zero default)."""
    if len(msg) != 32 or len(aux) != 32:
        raise ValueError("msg and aux must be 32 bytes")
    d0 = int.from_bytes(seckey, "big")
    if not 1 <= d0 < N:
        raise ValueError("seckey out of range")
    pt = _pt_mul(d0)
    assert pt is not None
    d = d0 if pt[1] % 2 == 0 else N - d0
    t = bytes(a ^ b for a, b in zip(_b32(d), _tagged_hash("BIP0340/aux", aux)))
    px = _b32(pt[0])
    rand = _tagged_hash("BIP0340/nonce", t + px + msg)
    k0 = int.from_bytes(rand, "big") % N
    if k0 == 0:
        raise ValueError("nonce failure")
    r_pt = _pt_mul(k0)
    assert r_pt is not None
    k = k0 if r_pt[1] % 2 == 0 else N - k0
    rx = _b32(r_pt[0])
    e = int.from_bytes(_tagged_hash("BIP0340/challenge", rx + px + msg), "big") % N
    sig = rx + _b32((k + e * d) % N)
    if not schnorr_verify(msg, px, sig):
        raise ValueError("signature self-check failed")
    return sig


def schnorr_verify(msg: bytes, pubkey: bytes, sig: bytes) -> bool:
    if len(msg) != 32 or len(pubkey) != 32 or len(sig) != 64:
        return False
    pk = _lift_x(int.from_bytes(pubkey, "big"))
    if pk is None:
        return False
    r = int.from_bytes(sig[:32], "big")
    s = int.from_bytes(sig[32:], "big")
    if r >= P or s >= N:
        return False
    e = int.from_bytes(_tagged_hash("BIP0340/challenge", sig[:32] + pubkey + msg), "big") % N
    r_pt = _pt_add(_pt_mul(s), _pt_mul(N - e, pk))
    if r_pt is None or r_pt[1] % 2 != 0 or r_pt[0] != r:
        return False
    return True


# ---- NIP-01 events --------------------------------------------------------------
def nostr_event_id(pubkey_hex: str, created_at: int, kind: int, tags: list[list[str]], content: str) -> str:
    if not re.fullmatch(r"[0-9a-f]{64}", pubkey_hex):
        raise ValueError("pubkey_hex must be 64 lowercase hex chars")
    if not isinstance(tags, list) or not all(isinstance(t, list) and all(isinstance(x, str) for x in t) for t in tags):
        raise ValueError("tags must be list[list[str]]")
    serialized = json.dumps([0, pubkey_hex, int(created_at), int(kind), tags, str(content)],
                            separators=(",", ":"), ensure_ascii=False)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def sign_nostr_event(event: dict[str, Any], seckey: bytes, aux: bytes = b"\x00" * 32) -> dict[str, Any]:
    """Return a signed copy of an unsigned NIP-01 event (does not publish)."""
    pub = schnorr_pubkey(seckey).hex()
    eid = nostr_event_id(pub, event["created_at"], event["kind"], event.get("tags", []), event["content"])
    sig = schnorr_sign(bytes.fromhex(eid), seckey, aux).hex()
    out = {k: event[k] for k in ("created_at", "kind", "tags", "content") if k in event}
    out.setdefault("tags", [])
    out.update({"pubkey": pub, "id": eid, "sig": sig})
    return out


def verify_nostr_event(event: dict[str, Any]) -> bool:
    try:
        pub = event["pubkey"]
        expected = nostr_event_id(pub, event["created_at"], event["kind"], event.get("tags", []), event["content"])
        return expected == event["id"] and schnorr_verify(bytes.fromhex(event["id"]), bytes.fromhex(pub), bytes.fromhex(event["sig"]))
    except Exception:
        return False


# ---- Internal evidence chain ledger ---------------------------------------------
def canonical_json(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


@dataclass
class LedgerRecord:
    seq: int
    timestamp: str
    payload: dict[str, Any]
    prev_hash: str
    hash: str

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()


class EvidenceLedger:
    """Append-only hash-chained evidence ledger; verifier detects tampering."""

    GENESIS = "0" * 64

    def __init__(self) -> None:
        self.records: list[LedgerRecord] = []

    def append(self, payload: dict[str, Any], timestamp: str | None = None) -> LedgerRecord:
        if not isinstance(payload, dict):
            raise ValueError("payload must be an object")
        seq = len(self.records)
        prev = self.records[-1].hash if self.records else self.GENESIS
        ts = timestamp or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        body = canonical_json({"seq": seq, "timestamp": ts, "payload": payload, "prev_hash": prev})
        rec = LedgerRecord(seq, ts, payload, prev, hashlib.sha256(body.encode()).hexdigest())
        self.records.append(rec)
        return rec

    def verify(self) -> bool:
        prev = self.GENESIS
        for i, rec in enumerate(self.records):
            if rec.seq != i or rec.prev_hash != prev:
                return False
            body = canonical_json({"seq": rec.seq, "timestamp": rec.timestamp,
                                   "payload": rec.payload, "prev_hash": rec.prev_hash})
            if hashlib.sha256(body.encode()).hexdigest() != rec.hash:
                return False
            prev = rec.hash
        return True

    def export(self) -> list[dict[str, Any]]:
        return [r.to_dict() for r in self.records]

    @classmethod
    def load(cls, rows: list[dict[str, Any]]) -> "EvidenceLedger":
        ledger = cls()
        for row in rows:
            ledger.records.append(LedgerRecord(int(row["seq"]), row["timestamp"], row["payload"],
                                                row["prev_hash"], row["hash"]))
        if not ledger.verify():
            raise ValueError("ledger integrity check failed")
        return ledger


# ---- Simulated onion router -----------------------------------------------------
@dataclass
class OnionPacket:
    layers: list[str] = field(default_factory=list)
    route: list[str] = field(default_factory=list)
    payload_digest: str = ""


def _sim_encrypt(layer_key: str, data: bytes) -> bytes:
    # SIM_ONLY: deterministic SHA-256 keystream, NOT encryption; never use for real secrets.
    out = bytearray(len(data))
    ctr = 0
    pos = 0
    while pos < len(data):
        ks = hashlib.sha256(layer_key.encode() + ctr.to_bytes(4, "big")).digest()
        take = min(len(ks), len(data) - pos)
        for i in range(take):
            out[pos + i] = data[pos + i] ^ ks[i]
        pos += take
        ctr += 1
    return bytes(out)


def build_simulated_onion(payload: bytes, hops: list[str], circuit_id: str) -> OnionPacket:
    """SIMULATION ONLY: wrap payload in labelled simulated hops (not Tor)."""
    if len(hops) < 2:
        raise ValueError("at least two simulated hops required")
    node = payload
    for hop in reversed(hops):
        key = hashlib.sha256((circuit_id + ":" + hop).encode()).hexdigest()
        node = hop.encode() + b"\x00" + _sim_encrypt(key, node)
    return OnionPacket(layers=[node.hex()], route=list(hops),
                       payload_digest=hashlib.sha256(payload).hexdigest())


def peel_simulated_onion(packet: OnionPacket, circuit_id: str, max_hops: int = 8) -> dict[str, Any]:
    if not packet.layers or not packet.route:
        raise ValueError("empty simulated onion packet")
    if len(packet.route) > max_hops:
        raise ValueError("hop limit exceeded")
    raw = bytes.fromhex(packet.layers[0])
    visited = []
    for hop in packet.route:
        prefix = hop.encode() + b"\x00"
        if not raw.startswith(prefix):
            raise ValueError("onion hop mismatch at " + hop)
        key = hashlib.sha256((circuit_id + ":" + hop).encode()).hexdigest()
        raw = _sim_encrypt(key, raw[len(prefix):])
        visited.append(hop)
    digest = hashlib.sha256(raw).hexdigest()
    return {"hops": visited, "payload_sha256": digest, "integrity": digest == packet.payload_digest,
            "simulated_only": True}


__all__ = [
    "schnorr_pubkey", "schnorr_sign", "schnorr_verify",
    "nostr_event_id", "sign_nostr_event", "verify_nostr_event",
    "LedgerRecord", "EvidenceLedger",
    "OnionPacket", "build_simulated_onion", "peel_simulated_onion",
]

"""Private Nostr-style envelope: secp256k1 ECDH + ChaCha20 + HMAC-SHA256.

This is real working encryption for local tests (stdlib only) but NOT certified
byte-compatible NIP-44 v2 and not externally audited. Use only for local
simulation/prototyping until a NIP-44 audit/reference-vector pass is done.
No keys are stored, logged or published by this module.
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json
import os
import struct
from typing import Any

from tools.estate_protocols import N, _pt_mul

NIP44_COMPATIBLE = False
VERSION = "AETHERIUS-PRIV-NOSTR-v1"


def _rotl(v: int, c: int) -> int:
    return ((v << c) & 0xFFFFFFFF) | (v >> (32 - c))


def _quarter(x: list[int], a: int, b: int, c: int, d: int) -> None:
    x[a] = (x[a] + x[b]) & 0xFFFFFFFF; x[d] = _rotl(x[d] ^ x[a], 16)
    x[c] = (x[c] + x[d]) & 0xFFFFFFFF; x[b] = _rotl(x[b] ^ x[c], 12)
    x[a] = (x[a] + x[b]) & 0xFFFFFFFF; x[d] = _rotl(x[d] ^ x[a], 8)
    x[c] = (x[c] + x[d]) & 0xFFFFFFFF; x[b] = _rotl(x[b] ^ x[c], 7)


def _chacha_block(key: bytes, counter: int, nonce: bytes) -> bytes:
    if len(key) != 32 or len(nonce) != 12:
        raise ValueError("ChaCha20 requires 32-byte key and 12-byte nonce")
    constants = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574]
    k = list(struct.unpack("<8I", key))
    n = list(struct.unpack("<3I", nonce))
    state = constants + k + [counter & 0xFFFFFFFF] + n
    x = list(state)
    for _ in range(10):
        _quarter(x, 0, 4, 8, 12); _quarter(x, 1, 5, 9, 13); _quarter(x, 2, 6, 10, 14); _quarter(x, 3, 7, 11, 15)
        _quarter(x, 0, 5, 10, 15); _quarter(x, 1, 6, 11, 12); _quarter(x, 2, 7, 8, 13); _quarter(x, 3, 4, 9, 14)
    return struct.pack("<16I", *[((x[i] + state[i]) & 0xFFFFFFFF) for i in range(16)])


def chacha20_xor(key: bytes, nonce: bytes, data: bytes, counter: int = 1) -> bytes:
    out = bytearray()
    c = counter
    for i in range(0, len(data), 64):
        ks = _chacha_block(key, c, nonce)
        chunk = data[i:i + 64]
        out.extend(b ^ ks[j] for j, b in enumerate(chunk))
        c += 1
    return bytes(out)


def _pubkey_x(priv: int) -> int:
    if not 1 <= priv < N:
        raise ValueError("private key out of range")
    pt = _pt_mul(priv)
    if pt is None:
        raise ValueError("invalid public key")
    return pt[0]


def _shared_x(priv_a: int, priv_b: int) -> bytes:
    pt = _pt_mul(priv_a, _pt_mul(priv_b))
    if pt is None:
        raise ValueError("invalid shared point")
    return pt[0].to_bytes(32, "big")


def public_key(private_key: int) -> tuple[int, int]:
    """Return the secp256k1 public point for a private key (in-memory tuple)."""
    if not 1 <= private_key < N:
        raise ValueError("private key out of range")
    pt = _pt_mul(private_key)
    if pt is None:
        raise ValueError("invalid public key")
    return pt


def _shared_x_with_public(priv: int, pub: tuple[int, int]) -> bytes:
    if not isinstance(pub, tuple) or len(pub) != 2 or not all(isinstance(c, int) for c in pub):
        raise ValueError("invalid public key point")
    pt = _pt_mul(priv, pub)
    if pt is None:
        raise ValueError("invalid shared point")
    return pt[0].to_bytes(32, "big")


def _derive_keys(shared: bytes, nonce: bytes) -> tuple[bytes, bytes]:
    material = hashlib.sha256(VERSION.encode() + b"|" + shared + b"|" + nonce).digest()
    enc = hashlib.sha256(material + b"|enc").digest()
    mac = hashlib.sha256(material + b"|mac").digest()
    return enc, mac


def encrypt(private_key: int, recipient_private_key: int, plaintext: bytes, nonce: bytes | None = None) -> str:
    """Local test helper: both private keys supplied by caller; neither is stored."""
    return encrypt_to_public(private_key, public_key(recipient_private_key), plaintext, nonce)


def encrypt_to_public(private_key: int, recipient_public_key: tuple[int, int], plaintext: bytes,
                      nonce: bytes | None = None) -> str:
    """Encrypt to a recipient public key; only ciphertext + nonce + MAC leave this call."""
    nonce = nonce or os.urandom(12)
    if len(nonce) != 12:
        raise ValueError("nonce must be 12 bytes")
    if not 1 <= private_key < N:
        raise ValueError("private key out of range")
    shared = _shared_x_with_public(private_key, recipient_public_key)
    enc_key, mac_key = _derive_keys(shared, nonce)
    ct = chacha20_xor(enc_key, nonce, plaintext)
    tag = hmac.new(mac_key, VERSION.encode() + b"|" + nonce + ct, hashlib.sha256).digest()
    body = VERSION.encode() + b"|" + nonce + ct + tag
    return base64.b64encode(body).decode("ascii")


def decrypt(private_key: int, sender_private_key: int, envelope: str) -> bytes:
    """Local test helper mirroring encrypt()."""
    return decrypt_from_public(private_key, public_key(sender_private_key), envelope)


def decrypt_from_public(private_key: int, sender_public_key: tuple[int, int], envelope: str) -> bytes:
    raw = base64.b64decode(envelope.encode("ascii"), validate=True)
    prefix = VERSION.encode() + b"|"
    if not raw.startswith(prefix) or len(raw) < len(prefix) + 12 + 32:
        raise ValueError("bad envelope")
    rest = raw[len(prefix):]
    nonce, ct_tag = rest[:12], rest[12:]
    ct, tag = ct_tag[:-32], ct_tag[-32:]
    if not 1 <= private_key < N:
        raise ValueError("private key out of range")
    shared = _shared_x_with_public(private_key, sender_public_key)
    enc_key, mac_key = _derive_keys(shared, nonce)
    expected = hmac.new(mac_key, VERSION.encode() + b"|" + nonce + ct, hashlib.sha256).digest()
    if not hmac.compare_digest(tag, expected):
        raise ValueError("envelope authentication failed")
    return chacha20_xor(enc_key, nonce, ct)


def encrypt_json(private_key: int, recipient_private_key: int, payload: dict[str, Any], nonce: bytes | None = None) -> str:
    return encrypt(private_key, recipient_private_key, json.dumps(payload, sort_keys=True, separators=(",", ":")).encode(), nonce)


def decrypt_json(private_key: int, sender_private_key: int, envelope: str) -> dict[str, Any]:
    return json.loads(decrypt(private_key, sender_private_key, envelope).decode())


__all__ = ["NIP44_COMPATIBLE", "VERSION", "chacha20_xor", "public_key", "encrypt_to_public", "decrypt_from_public",
           "encrypt", "decrypt", "encrypt_json", "decrypt_json"]

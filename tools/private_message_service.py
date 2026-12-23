"""Encrypted direct-message service (local simulation; no live relay).

Messages are encrypted by an injected cipher before storage/transport; the
service stores only ciphertext envelopes, never plaintext. Delivery is a local
simulated Nostr outbox state, not a live relay. Private data policy: no central
database; ephemeral outbox only. Cipher callback may use
tools.private_nostr_envelope (real local ChaCha20/HMAC) in tests/apps.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any, Callable


class MessageError(ValueError):
    pass


@dataclass
class MessageEnvelope:
    id: str
    sender_id: str
    recipient_id: str
    ciphertext: str
    created_seq: int
    status: str = "queued"
    read: bool = False


class PrivateMessageService:
    SIMULATION_ONLY = True
    live = False
    MAX_ENVELOPES = 500

    def __init__(self, encrypt_fn: Callable[[str, str, bytes], str], decrypt_fn: Callable[[str, str, str], bytes],
                 clock: Callable[[], int] | None = None):
        if not callable(encrypt_fn) or not callable(decrypt_fn):
            raise MessageError("encrypt/decrypt callbacks required")
        self.encrypt_fn = encrypt_fn
        self.decrypt_fn = decrypt_fn
        self.clock = clock or (lambda: 0)
        self.envelopes: dict[str, MessageEnvelope] = {}
        self.order: list[str] = []
        self.audit: list[dict[str, Any]] = []
        self._seq = 0

    def _log(self, event: str, **kw: Any) -> None:
        entry = {"event": event, **kw, "at": self.clock()}
        self.audit.append(entry)

    def send(self, sender_id: str, recipient_id: str, body: str) -> MessageEnvelope:
        if not sender_id.strip() or not recipient_id.strip():
            raise MessageError("sender and recipient required")
        if sender_id == recipient_id:
            raise MessageError("cannot message self")
        if not body.strip():
            raise MessageError("empty message")
        if len(body.encode("utf-8")) > 65536:
            raise MessageError("message too large")
        ciphertext = self.encrypt_fn(sender_id, recipient_id, body.encode("utf-8"))
        if not isinstance(ciphertext, str) or not ciphertext or ciphertext == body or ciphertext == body.encode().hex():
            raise MessageError("cipher must return opaque ciphertext, never plaintext")
        self._seq += 1
        mid = f"msg-{self._seq}"
        env = MessageEnvelope(mid, sender_id, recipient_id, ciphertext, self._seq)
        self.envelopes[mid] = env
        self.order.append(mid)
        if len(self.order) > self.MAX_ENVELOPES:
            old = self.order.pop(0)
            self.envelopes.pop(old, None)
        self._log("queued", id=mid, sender=sender_id, digest=hashlib.sha256(ciphertext.encode()).hexdigest()[:16])
        return env

    def relay_deliver(self, message_id: str) -> MessageEnvelope:
        """SIMULATED relay tick: transitions queued -> delivered; never contacts a network."""
        env = self.envelopes.get(message_id)
        if not env:
            raise MessageError("message not found")
        if env.status == "queued":
            env.status = "delivered"
            self._log("simulated_delivered", id=message_id)
        return env

    def inbox(self, actor_id: str) -> list[MessageEnvelope]:
        envs = [e for e in self.envelopes.values() if e.recipient_id == actor_id and e.status == "delivered"]
        return sorted(envs, key=lambda e: e.created_seq)

    def read(self, actor_id: str, message_id: str) -> str:
        env = self.envelopes.get(message_id)
        if not env:
            raise MessageError("message not found")
        if env.recipient_id != actor_id:
            raise PermissionError("not recipient")
        if env.status != "delivered":
            raise MessageError("message not delivered")
        plain = self.decrypt_fn(env.sender_id, env.recipient_id, env.ciphertext)
        env.read = True
        self._log("read", id=message_id, actor=actor_id)
        return plain.decode("utf-8")

    def thread(self, actor_id: str, other_id: str) -> list[dict[str, Any]]:
        rows = []
        for e in sorted(self.envelopes.values(), key=lambda x: x.created_seq):
            if {e.sender_id, e.recipient_id} == {actor_id, other_id} and e.status == "delivered" and not e.read:
                if e.recipient_id == actor_id:
                    rows.append({"id": e.id, "sender_id": e.sender_id, "read": e.read})
        return rows

    def delete_envelope(self, actor_id: str, message_id: str) -> None:
        env = self.envelopes.get(message_id)
        if not env:
            raise MessageError("message not found")
        if actor_id not in (env.sender_id, env.recipient_id):
            raise PermissionError("not participant")
        del self.envelopes[message_id]
        self.order = [m for m in self.order if m != message_id]
        self._log("deleted", id=message_id, actor=actor_id)


__all__ = ["MessageError", "MessageEnvelope", "PrivateMessageService"]

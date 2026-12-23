"""End-to-end encrypted communication service (local simulation, stdlib only).

Covers text messaging, attachments, group messages, call signalling and
per-frame encrypted call media over pluggable transports (WiFi, Bluetooth,
cellular, satellite, internet relay, mesh). Transports and delivery are
simulated locally: no radio, socket, relay, or live network is used.

Cryptography uses tools.private_nostr_envelope: secp256k1 ECDH + ChaCha20 +
HMAC-SHA256. Private keys stay on each client; the hub and transports see only
ciphertext envelopes and public keys. This envelope is NOT certified NIP-44 v2
and has not had an external security audit.
"""
from __future__ import annotations

import base64
import json
from dataclasses import dataclass, field
from typing import Any

from tools.private_nostr_envelope import decrypt_from_public, encrypt_to_public, public_key


class CommunicationError(ValueError):
    pass


class TransportError(RuntimeError):
    pass


TRANSPORT_KINDS = ("wifi", "bluetooth", "cellular", "satellite", "internet_relay", "mesh")
CALL_MEDIA_KINDS = ("audio", "video", "screen")
CALL_STATES = ("ringing", "connected", "ended")


@dataclass
class TransportEndpoint:
    kind: str
    available: bool = True
    max_payload: int = 65536
    priority: int = 50
    latency_ms: int = 50
    cost_units: float = 0.0
    bytes_sent: int = 0
    frames_sent: int = 0

    def transmit(self, envelope_bytes: bytes) -> dict[str, Any]:
        if not self.available:
            raise TransportError(f"transport {self.kind} unavailable")
        if len(envelope_bytes) > self.max_payload:
            raise TransportError(f"payload exceeds {self.kind} limit")
        self.bytes_sent += len(envelope_bytes)
        self.frames_sent += 1
        return {"status": "sent", "transport": self.kind, "bytes": len(envelope_bytes), "live": False}


class TransportManager:
    SIMULATION_ONLY = True

    def __init__(self, endpoints: dict[str, TransportEndpoint] | None = None):
        self.endpoints: dict[str, TransportEndpoint] = endpoints or {}
        self.audit: list[dict[str, Any]] = []

    @classmethod
    def default(cls) -> "TransportManager":
        return cls({
            "wifi": TransportEndpoint("wifi", priority=100, latency_ms=10, cost_units=0.5),
            "internet_relay": TransportEndpoint("internet_relay", priority=95, latency_ms=30, cost_units=1.0),
            "cellular": TransportEndpoint("cellular", priority=85, latency_ms=60, cost_units=2.0, max_payload=16384),
            "bluetooth": TransportEndpoint("bluetooth", priority=60, latency_ms=15, cost_units=0.0, max_payload=4096),
            "mesh": TransportEndpoint("mesh", priority=55, latency_ms=100, cost_units=0.0, max_payload=4096),
            "satellite": TransportEndpoint("satellite", priority=20, latency_ms=1500, cost_units=10.0, max_payload=2048),
        })

    def _ordered(self, envelope_bytes: bytes) -> list[TransportEndpoint]:
        eligible = [e for e in self.endpoints.values() if e.available and len(envelope_bytes) <= e.max_payload]
        return sorted(eligible, key=lambda e: (-e.priority, e.cost_units, e.latency_ms, e.kind))

    def select(self, envelope_bytes: bytes) -> TransportEndpoint | None:
        ordered = self._ordered(envelope_bytes)
        return ordered[0] if ordered else None

    def send(self, envelope: dict[str, Any]) -> dict[str, Any] | None:
        raw = json.dumps(envelope, sort_keys=True, separators=(",", ":")).encode("utf-8")
        for endpoint in self._ordered(raw):
            try:
                receipt = endpoint.transmit(raw)
                self.audit.append({"transport": endpoint.kind, "status": "sent", "bytes": len(raw)})
                return receipt
            except TransportError:
                continue
        self.audit.append({"transport": None, "status": "no_route", "bytes": len(raw)})
        return None

    def set_available(self, kind: str, available: bool) -> None:
        if kind not in self.endpoints:
            raise CommunicationError("unknown transport " + kind)
        self.endpoints[kind].available = bool(available)


@dataclass
class CallRecord:
    call_id: str
    caller: str
    callee: str
    media: str
    state: str = "ringing"
    last_sequence: dict[str, int] = field(default_factory=dict)


class CommunicationHub:
    SIMULATION_ONLY = True
    live = False

    def __init__(self, transports: TransportManager | None = None):
        self.transports = transports or TransportManager.default()
        self.public_keys: dict[str, tuple[int, int]] = {}
        self.inboxes: dict[str, list[dict[str, Any]]] = {}
        self.offline: list[tuple[str, dict[str, Any]]] = []
        self.groups: dict[str, dict[str, Any]] = {}
        self.calls: dict[str, CallRecord] = {}
        self.messages: dict[str, dict[str, Any]] = {}
        self.audit: list[dict[str, Any]] = []
        self._seq = 0

    def register(self, identity: str, private_key: int) -> tuple[int, int]:
        if not identity.strip() or identity in self.public_keys:
            raise CommunicationError("identity required and unique")
        pub = public_key(private_key)
        self.public_keys[identity] = pub
        self.inboxes[identity] = []
        self.audit.append({"event": "registered", "identity": identity})
        return pub

    def _next_id(self, prefix: str) -> str:
        self._seq += 1
        return f"{prefix}-{self._seq}"

    def deliver(self, recipient: str, envelope: dict[str, Any]) -> dict[str, Any]:
        if recipient not in self.public_keys:
            raise CommunicationError("unknown recipient")
        if envelope.get("to") != recipient:
            raise CommunicationError("envelope recipient mismatch")
        raw = json.dumps(envelope, sort_keys=True, separators=(",", ":"))
        if "ciphertext" not in envelope or not isinstance(envelope["ciphertext"], str):
            raise CommunicationError("envelope must contain ciphertext")
        result = self.transports.send(envelope)
        if result is None:
            self.offline.append((recipient, envelope))
            res = {"status": "queued_offline", "live": False, "envelope_id": envelope["id"]}
        else:
            self.inboxes[recipient].append(envelope)
            res = {**result, "envelope_id": envelope["id"]}
        self.audit.append({"event": "deliver", "to": recipient, "envelope_id": envelope["id"], "status": res["status"]})
        return res

    def flush_offline(self) -> dict[str, int]:
        delivered = 0
        remaining: list[tuple[str, dict[str, Any]]] = []
        for recipient, env in self.offline:
            result = self.transports.send(env)
            if result is None:
                remaining.append((recipient, env))
            else:
                self.inboxes[recipient].append(env)
                delivered += 1
                self.audit.append({"event": "deliver", "to": recipient, "envelope_id": env["id"], "status": "sent"})
        self.offline = remaining
        return {"delivered": delivered, "remaining": len(remaining)}

    def create_group(self, owner: str, group_id: str, name: str, members: list[str]) -> dict[str, Any]:
        if owner not in self.public_keys:
            raise CommunicationError("unknown owner")
        if not group_id.strip() or group_id in self.groups:
            raise CommunicationError("group id required and unique")
        member_set = sorted(set(members) | {owner})
        if any(m not in self.public_keys for m in member_set):
            raise CommunicationError("unknown group member")
        if len(member_set) < 2:
            raise CommunicationError("group needs at least two members")
        g = {"group_id": group_id, "name": name, "owner": owner, "members": member_set}
        self.groups[group_id] = g
        self.audit.append({"event": "group_created", "group_id": group_id, "owner": owner, "members": member_set})
        return g

    def start_call(self, caller: str, callee: str, media: str) -> str:
        if caller not in self.public_keys or callee not in self.public_keys:
            raise CommunicationError("unknown call participant")
        if caller == callee:
            raise CommunicationError("cannot call self")
        if media not in CALL_MEDIA_KINDS:
            raise CommunicationError("unsupported call media")
        call_id = self._next_id("call")
        self.calls[call_id] = CallRecord(call_id, caller, callee, media)
        self.audit.append({"event": "call_created", "call_id": call_id, "caller": caller, "callee": callee, "media": media})
        return call_id

    def update_call(self, call_id: str, actor: str, new_state: str) -> CallRecord:
        call = self.calls.get(call_id)
        if not call:
            raise CommunicationError("unknown call")
        if actor not in (call.caller, call.callee):
            raise PermissionError("not a call participant")
        transitions = {"ringing": {"connected", "ended"}, "connected": {"ended"}, "ended": set()}
        if new_state not in transitions.get(call.state, set()):
            raise CommunicationError(f"invalid call transition {call.state}->{new_state}")
        call.state = new_state
        self.audit.append({"event": "call_state", "call_id": call_id, "actor": actor, "state": new_state})
        return call

    def take_inbox(self, identity: str) -> list[dict[str, Any]]:
        if identity not in self.inboxes:
            raise CommunicationError("unknown identity")
        envs = self.inboxes[identity]
        self.inboxes[identity] = []
        return envs


class SecureCommClient:
    """Client holds its private key; the hub never receives it."""

    def __init__(self, identity: str, private_key: int, hub: CommunicationHub):
        self.identity = identity
        self._private_key = private_key
        self.hub = hub
        self.public_key = hub.register(identity, private_key)

    def encrypt_for(self, recipient: str, payload: dict[str, Any]) -> str:
        if recipient not in self.hub.public_keys:
            raise CommunicationError("unknown recipient")
        raw = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        return encrypt_to_public(self._private_key, self.hub.public_keys[recipient], raw)

    def decrypt_from(self, sender: str, ciphertext: str) -> dict[str, Any]:
        if sender not in self.hub.public_keys:
            raise CommunicationError("unknown sender")
        raw = decrypt_from_public(self._private_key, self.hub.public_keys[sender], ciphertext)
        return json.loads(raw.decode("utf-8"))

    def _send(self, recipient: str, kind: str, payload: dict[str, Any], meta: dict[str, Any] | None = None) -> dict[str, Any]:
        if recipient not in self.hub.public_keys:
            raise CommunicationError("unknown recipient")
        env = {
            "id": self.hub._next_id("env"),
            "from": self.identity,
            "to": recipient,
            "kind": kind,
            "meta": dict(meta or {}),
            "ciphertext": self.encrypt_for(recipient, payload),
        }
        res = self.hub.deliver(recipient, env)
        self.hub.messages[env["id"]] = {"id": env["id"], "from": self.identity, "to": recipient, "kind": kind,
                                        "status": res["status"], "transport": res.get("transport")}
        return res

    def send_text(self, recipient: str, body: str) -> dict[str, Any]:
        if not body.strip():
            raise CommunicationError("empty message")
        if len(body.encode("utf-8")) > 32768:
            raise CommunicationError("message too large")
        return self._send(recipient, "message", {"type": "text", "text": body}, {"content_type": "text/plain"})

    def send_attachment(self, recipient: str, filename: str, data: bytes) -> dict[str, Any]:
        if not filename.strip() or len(data) > 24576:
            raise CommunicationError("invalid attachment")
        return self._send(recipient, "attachment", {
            "type": "attachment", "filename": filename, "data_b64": base64.b64encode(data).decode("ascii")
        }, {"content_type": "application/octet-stream", "filename": filename})

    def create_group(self, group_id: str, name: str, members: list[str]) -> dict[str, Any]:
        return self.hub.create_group(self.identity, group_id, name, members)

    def send_group_text(self, group_id: str, body: str) -> list[dict[str, Any]]:
        g = self.hub.groups.get(group_id)
        if not g:
            raise CommunicationError("unknown group")
        if self.identity not in g["members"]:
            raise PermissionError("not a group member")
        if not body.strip():
            raise CommunicationError("empty message")
        receipts = []
        for recipient in g["members"]:
            if recipient == self.identity:
                continue
            receipts.append(self._send(recipient, "group_message",
                                       {"type": "group_message", "group_id": group_id, "text": body},
                                       {"group_id": group_id}))
        return receipts

    def start_call(self, recipient: str, media: str = "audio") -> str:
        call_id = self.hub.start_call(self.identity, recipient, media)
        self._send(recipient, "call_signal", {"type": "call_offer", "call_id": call_id, "media": media}, {"call_id": call_id})
        return call_id

    def answer_call(self, caller: str, call_id: str) -> CallRecord:
        call = self.hub.calls.get(call_id)
        if not call or call.caller != caller or call.callee != self.identity:
            raise PermissionError("not callee for this call")
        call = self.hub.update_call(call_id, self.identity, "connected")
        self._send(caller, "call_signal", {"type": "call_answer", "call_id": call_id}, {"call_id": call_id})
        return call

    def end_call(self, call_id: str) -> CallRecord:
        call = self.hub.calls.get(call_id)
        if not call or self.identity not in (call.caller, call.callee):
            raise PermissionError("not a call participant")
        call = self.hub.update_call(call_id, self.identity, "ended")
        other = call.callee if self.identity == call.caller else call.caller
        self._send(other, "call_signal", {"type": "call_end", "call_id": call_id}, {"call_id": call_id})
        return call

    def send_media_frame(self, call_id: str, data: bytes, sequence: int) -> dict[str, Any]:
        call = self.hub.calls.get(call_id)
        if not call or self.identity not in (call.caller, call.callee):
            raise PermissionError("not a call participant")
        if call.state != "connected":
            raise CommunicationError("call not connected")
        if sequence <= call.last_sequence.get(self.identity, 0):
            raise CommunicationError("media sequence must increase")
        call.last_sequence[self.identity] = sequence
        other = call.callee if self.identity == call.caller else call.caller
        return self._send(other, "media_frame", {
            "type": "media_frame", "call_id": call_id, "sequence": sequence,
            "data_b64": base64.b64encode(data).decode("ascii")
        }, {"call_id": call_id, "sequence": sequence})

    def receive(self) -> list[dict[str, Any]]:
        out = []
        for env in self.hub.take_inbox(self.identity):
            payload = self.decrypt_from(env["from"], env["ciphertext"])
            out.append({"id": env["id"], "from": env["from"], "kind": env["kind"], "meta": env["meta"],
                        "payload": payload})
        return out


__all__ = ["CommunicationError", "TransportError", "TRANSPORT_KINDS", "CALL_MEDIA_KINDS", "CALL_STATES",
           "TransportEndpoint", "TransportManager", "CallRecord", "CommunicationHub", "SecureCommClient"]

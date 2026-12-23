"""Onboarding: unique AI permit, OS binding and payment-only Network ID (stdlib).

Design policy:
- A user registers a username, one unique AI ID, an OS ID and a government-ID
  commitment (never a raw government ID in this service/repo/logs).
- permit binds username + AI + OS + government commitment.
- network_id = hash(government_id_commitment + ai_id + os_id + version), as
  requested: government ID + AI ID + OS ID = Network ID.
- ONLY payment transactions require an active Network ID. Browser, reading,
  normal everyday activities do not require it.
- No central raw-ID database, no secrets, no real KYC provider here.
"""
from __future__ import annotations

import hashlib
import time
from dataclasses import dataclass, field
from typing import Any

NETWORK_ID_VERSION = "AETHERIUS-NETWORK-ID-v1"
PAYMENT_ACTIONS = {
    "payment", "fiat_payment", "crypto_payment", "marketplace_settlement",
    "payout", "purchase", "checkout", "subscription_payment", "transfer",
}
NO_NETWORK_ID_REQUIRED = {
    "browser", "browse", "read", "search", "social_post", "private_note",
    "local_preferences", "draft", "everyday_activity",
}


class OnboardingError(ValueError):
    pass


def make_network_id(government_id_commitment: str, ai_id: str, os_id: str) -> str:
    if not all(isinstance(x, str) and x.strip() for x in (government_id_commitment, ai_id, os_id)):
        raise OnboardingError("government commitment, AI ID and OS ID required")
    if len(government_id_commitment) != 64 or any(c not in "0123456789abcdef" for c in government_id_commitment):
        raise OnboardingError("government_id_commitment must be a lowercase sha256 hex commitment")
    raw = "|".join((NETWORK_ID_VERSION, government_id_commitment, ai_id.strip(), os_id.strip()))
    return "nid_" + hashlib.sha256(raw.encode()).hexdigest()


def commit_government_id(government_id: str, salt: str) -> str:
    """Caller-side helper; production must use a protected device/provider secret.
    Returns only the commitment; callers must not persist raw government IDs."""
    if not government_id.strip() or not salt.strip():
        raise OnboardingError("government id and salt required")
    return hashlib.sha256(("AETHERIUS-GOV-ID-v1|" + salt + "|" + government_id.strip()).encode()).hexdigest()


def requires_network_id(action: str) -> bool:
    """Network ID is required ONLY for payment transactions."""
    return action in PAYMENT_ACTIONS


@dataclass
class Permit:
    permit_id: str
    username: str
    ai_id: str
    os_id: str
    government_id_commitment: str
    network_id: str
    status: str = "active"          # active | revoked
    created_at: str = ""
    revoked_at: str | None = None
    version: int = 1

    def public_view(self) -> dict[str, Any]:
        # Never reveal raw IDs; commitment is one-way and network_id is derived.
        return {"permit_id": self.permit_id, "username": self.username, "ai_id": self.ai_id,
                "os_id": self.os_id, "network_id": self.network_id, "status": self.status,
                "created_at": self.created_at, "version": self.version}


class OnboardingService:
    """In-memory onboarding/permit registry simulation; replace storage with
    durable encrypted/keychain-backed registry on a real host."""

    def __init__(self) -> None:
        self.permits: dict[str, Permit] = {}
        self.by_username: dict[str, str] = {}
        self.by_ai: dict[str, str] = {}
        self.by_network: dict[str, str] = {}
        self.by_gov_commitment: dict[str, str] = {}
        self.audit: list[dict[str, Any]] = []
        self._seq = 0

    def _now(self) -> str:
        return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())

    def _record(self, permit: Permit, event: str, detail: str = "") -> None:
        self.audit.append({"event": event, "permit_id": permit.permit_id, "username": permit.username,
                           "network_id": permit.network_id, "detail": detail, "at": self._now()})
        # Deliberately never logs government_id_commitment or raw IDs.

    def register(self, username: str, ai_id: str, os_id: str, government_id_commitment: str,
                 *, kyc_permit_verified: bool = False) -> Permit:
        username = username.strip(); ai_id = ai_id.strip(); os_id = os_id.strip()
        if not username or not ai_id or not os_id:
            raise OnboardingError("username, unique AI ID and OS ID required")
        if not kyc_permit_verified:
            raise OnboardingError("permit requires verified onboarding/KYC permit status")
        if username in self.by_username:
            raise OnboardingError("username already has an active permit")
        if ai_id in self.by_ai:
            raise OnboardingError("AI ID already registered to another permit")
        if government_id_commitment in self.by_gov_commitment:
            raise OnboardingError("government ID already bound to an existing permit")
        network_id = make_network_id(government_id_commitment, ai_id, os_id)
        if network_id in self.by_network:
            raise OnboardingError("network ID already exists")
        self._seq += 1
        permit = Permit(permit_id=f"permit-{self._seq:06d}", username=username, ai_id=ai_id,
                        os_id=os_id, government_id_commitment=government_id_commitment,
                        network_id=network_id, created_at=self._now())
        self.permits[permit.permit_id] = permit
        self.by_username[username] = permit.permit_id
        self.by_ai[ai_id] = permit.permit_id
        self.by_network[network_id] = permit.permit_id
        self.by_gov_commitment[government_id_commitment] = permit.permit_id
        self._record(permit, "registered", "permit_active")
        return permit

    def permit_for_username(self, username: str) -> Permit:
        pid = self.by_username.get(username)
        if not pid:
            raise OnboardingError("no permit for username")
        return self.permits[pid]

    def active_network_id(self, network_id: str) -> Permit:
        pid = self.by_network.get(network_id)
        if not pid:
            raise OnboardingError("unknown network id")
        p = self.permits[pid]
        if p.status != "active":
            raise OnboardingError("network id permit revoked")
        return p

    def revoke(self, permit_id: str) -> Permit:
        p = self.permits.get(permit_id)
        if not p:
            raise OnboardingError("unknown permit")
        if p.status == "revoked":
            return p
        p.status = "revoked"; p.revoked_at = self._now()
        # Free username/AI/gov? Keep uniqueness/tombstone to avoid duplicate AI/gov permits.
        self._record(p, "revoked", "payment permit disabled")
        return p

    def authorize_activity(self, action: str, *, network_id: str | None = None,
                           username: str | None = None) -> dict[str, Any]:
        """Payments require active Network ID; browser/everyday actions do not."""
        need = requires_network_id(action)
        if not need:
            if action in NO_NETWORK_ID_REQUIRED or action not in PAYMENT_ACTIONS:
                return {"allowed": True, "network_id_required": False, "action": action,
                        "reason": "normal activity does not require network ID"}
        if not network_id:
            return {"allowed": False, "network_id_required": True, "action": action,
                    "status": "network_id_required", "reason": "payment requires network ID"}
        try:
            p = self.active_network_id(network_id)
        except OnboardingError as e:
            return {"allowed": False, "network_id_required": True, "action": action,
                    "status": "invalid_network_id", "reason": str(e)}
        if username and p.username != username:
            return {"allowed": False, "network_id_required": True, "action": action,
                    "status": "network_identity_mismatch"}
        self._record(p, "payment_authorized", action)
        return {"allowed": True, "network_id_required": True, "action": action,
                "permit_id": p.permit_id, "network_id": p.network_id, "username": p.username}


__all__ = ["OnboardingError", "NETWORK_ID_VERSION", "PAYMENT_ACTIONS", "NO_NETWORK_ID_REQUIRED",
           "make_network_id", "commit_government_id", "requires_network_id", "Permit", "OnboardingService"]

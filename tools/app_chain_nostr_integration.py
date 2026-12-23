"""SIMULATION ONLY: route Aetherius app actions to chain, Nostr, both or local.

No live chain, wallet, relay or real funds/keys are used. Chain transport emits
a simulated transaction receipt; Nostr transport signs a NIP-01 test event with
an explicitly test-only deterministic key and verifies it locally. Makes the
cross-app policy explicit: on-chain truth/payments/ownership vs Nostr social/
messaging/announcements vs both vs local-only.
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any

from tools.estate_protocols import sign_nostr_event, verify_nostr_event


class IntegrationError(ValueError):
    pass


PRIVATE_NOSTR_ACTIONS = {"private_note", "draft", "local_preferences"}
DEFAULT_ROUTES: dict[str, str] = {
    # chain: authoritative settlement, ownership, provenance
    "payment": "chain", "ledger_entry": "chain", "ownership_transfer": "chain",
    "marketplace_settlement": "chain", "ticket_issue": "chain", "contract_anchor": "chain",
    "supply_chain_attestation": "chain", "token_anchor": "chain", "vote_consensus": "chain",
    # nostr: social, publishing, messaging, announcements
    "social_post": "nostr", "profile_update": "nostr", "community_announcement": "nostr",
    "creator_publish": "nostr", "direct_message": "nostr", "notification": "nostr",
    "review": "nostr", "event_announcement": "nostr", "presence": "nostr",
    # both: action needs settlement/provenance + announcement/social
    "purchase_with_announcement": "both", "nft_marketplace": "both",
    "event_ticket_with_post": "both", "creator_payout": "both",
    # private/decentralised: Nostr encrypted payload (NIP-44 gated); never a central DB
    "private_note": "nostr", "draft": "nostr", "local_preferences": "nostr",
}


@dataclass
class SimulatedChainTransport:
    """Local simulated transaction receipts; no network, no wallet, no value."""
    live: bool = False
    pending: bool = False
    receipts: list[dict[str, Any]] = field(default_factory=list)

    def submit(self, app: str, action: str, payload: dict[str, Any]) -> dict[str, Any]:
        if self.pending or not self.live:
            return {"status": "queued_simulation", "live": False, "reason": "live chain transport disabled"}
        txid = "simtx-" + hashlib.sha256(json.dumps([app, action, payload], sort_keys=True).encode()).hexdigest()[:24]
        rec = {"status": "simulated_submitted", "live": False, "txid": txid, "app": app, "action": action}
        self.receipts.append(rec)
        return rec


@dataclass
class SimulatedNostrTransport:
    """Local NIP-01 event signer for tests; never publishes to a relay."""
    live: bool = False
    pending: bool = False
    events: list[dict[str, Any]] = field(default_factory=list)

    def publish(self, app: str, action: str, payload: dict[str, Any], actor: str) -> dict[str, Any]:
        if action in PRIVATE_NOSTR_ACTIONS:
            # No NIP-44 encryption is implemented yet. Never publish private payload plaintext.
            return {"status": "queued_requires_nip44_encryption", "live": False,
                    "plaintext_published": False, "relay": "none-simulation"}
        if self.pending or not self.live:
            return {"status": "queued_simulation", "live": False, "reason": "live relay transport disabled"}
        # TEST-ONLY deterministic key derived from public identifiers; never for real use.
        seckey = hashlib.sha256(("TEST-ONLY:" + actor + ":" + app).encode()).digest()
        ev = sign_nostr_event({
            "created_at": 1766448000, "kind": 1,
            "tags": [["app", app], ["action", action], ["test-only", "true"]],
            "content": json.dumps({"app": app, "action": action, "payload": payload}, sort_keys=True),
        }, seckey)
        if not verify_nostr_event(ev):
            raise IntegrationError("simulated event signature failed")
        self.events.append(ev)
        return {"status": "simulated_published", "live": False, "event_id": ev["id"],
                "relay": "none-simulation", "verified": True}


class AppIntegrationRouter:
    SIMULATION_ONLY = True

    def __init__(self, chain: SimulatedChainTransport | None = None, nostr: SimulatedNostrTransport | None = None,
                 routes: dict[str, str] | None = None):
        self.chain = chain or SimulatedChainTransport()
        self.nostr = nostr or SimulatedNostrTransport()
        self.routes = dict(DEFAULT_ROUTES)
        if routes:
            for action, route in routes.items():
                if route not in ("chain", "nostr", "both"):
                    raise IntegrationError("invalid route: persistent app data must be chain, nostr or both")
                self.routes[action] = route
        self.audit: list[dict[str, Any]] = []

    def route_for(self, action: str) -> str:
        # Unknown actions default to private Nostr (encrypted; NIP-44 gated), never a central DB.
        return self.routes.get(action, "nostr")

    def perform(self, app: str, action: str, actor: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
        if not app.strip() or not actor.strip():
            raise IntegrationError("app and actor required")
        payload = dict(payload or {})
        route = self.route_for(action)
        result: dict[str, Any] = {"app": app, "action": action, "route": route, "live": False, "simulation_only": True}
        if route in ("chain", "both"):
            result["chain"] = self.chain.submit(app, action, payload)
        if route in ("nostr", "both"):
            result["nostr"] = self.nostr.publish(app, action, payload, actor)
        result["status"] = "simulated"
        self.audit.append({"app": app, "action": action, "route": route, "status": result["status"]})
        return result

    def policy_table(self) -> dict[str, Any]:
        grouped: dict[str, list[str]] = {"chain": [], "nostr": [], "both": []}
        for action, route in sorted(self.routes.items()):
            grouped[route].append(action)
        return grouped


__all__ = ["IntegrationError", "DEFAULT_ROUTES", "PRIVATE_NOSTR_ACTIONS", "SimulatedChainTransport",
           "SimulatedNostrTransport", "AppIntegrationRouter"]

"""Governance, rules, consensus and progressive-mode policy engine (stdlib).

Modes: restricted -> standard -> unrestricted. Unrestricted is an explicit
owner-authorised capability mode; it relaxes configurable policy rules but can
NEVER disable hard safety/audit/secret/consent invariants, and it does not
constitute legal advice or automatic regulatory compliance. Owner switch is
explicit, logged and reversible.
"""
from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Any

MODES = ("restricted", "standard", "unrestricted")
MODE_RANK = {m: i for i, m in enumerate(MODES)}
KYC_MODES = ("kyc", "no_kyc")


class GovernanceError(ValueError):
    pass


@dataclass
class Rule:
    id: str
    description: str
    min_mode: str = "restricted"   # rule available at this mode or above
    requires_owner: bool = False
    requires_consensus: bool = False
    hard_invariant: bool = False
    requires_kyc: bool = False


HARD_INVARIANT_FLAGS = {
    "contains_secret", "bypass_audit", "disable_emergency_stop",
    "nonconsensual_private_data", "harm_or_illegal_action", "self_grant_permission",
}


class PolicyEngine:
    def __init__(self, mode: str = "standard", jurisdiction: str = "unspecified", kyc_mode: str = "kyc"):
        if mode not in MODES:
            raise GovernanceError("invalid mode")
        if kyc_mode not in KYC_MODES:
            raise GovernanceError("invalid KYC mode")
        self.mode = mode
        self.kyc_mode = kyc_mode
        self.jurisdiction = jurisdiction
        self.rules: dict[str, Rule] = {}
        self.audit: list[dict[str, Any]] = []
        self._install_defaults()

    def _install_defaults(self) -> None:
        self.register(Rule("read", "Read application data", "restricted", hard_invariant=False))
        self.register(Rule("practice_payment", "Practice-currency transaction", "restricted"))
        self.register(Rule("social_publish", "Publish public Nostr event", "restricted"))
        self.register(Rule("fiat_payment", "Regulated fiat payment service", "standard", requires_owner=True, requires_kyc=True))
        self.register(Rule("regulated_marketplace", "Regulated marketplace/trading service", "standard", requires_owner=True, requires_kyc=True))
        self.register(Rule("custody_service", "Custody/banking/regulated financial service", "standard", requires_owner=True, requires_consensus=True, requires_kyc=True))
        self.register(Rule("external_write", "Write to external/authorised service", "standard", requires_owner=True))
        self.register(Rule("live_chain_write", "Sign/publish live chain transaction", "unrestricted", requires_owner=True, requires_consensus=True))
        self.register(Rule("contract_deploy", "Deploy smart contract", "unrestricted", requires_owner=True, requires_consensus=True))

    def register(self, rule: Rule) -> None:
        if rule.min_mode not in MODES:
            raise GovernanceError("invalid rule mode")
        if rule.id in self.rules:
            raise GovernanceError("duplicate rule")
        self.rules[rule.id] = rule

    def switch_mode(self, new_mode: str, actor: dict[str, Any], *, owner_approval: bool, confirm: str) -> dict[str, Any]:
        if new_mode not in MODES:
            raise GovernanceError("invalid mode")
        if "owner" not in actor.get("roles", []):
            raise GovernanceError("only owner may switch governance mode")
        if not owner_approval or confirm != new_mode:
            raise GovernanceError("explicit owner approval and confirmation required")
        old = self.mode
        self.mode = new_mode
        event = {"event": "mode_switch", "from": old, "to": new_mode, "actor": actor.get("id"),
                 "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        self.audit.append(event)
        return event

    def set_kyc_mode(self, kyc_mode: str, actor: dict[str, Any], *, owner_approval: bool, confirm: str) -> dict[str, Any]:
        if kyc_mode not in KYC_MODES:
            raise GovernanceError("invalid KYC mode")
        if "owner" not in actor.get("roles", []):
            raise GovernanceError("only owner may switch KYC mode")
        if not owner_approval or confirm != kyc_mode:
            raise GovernanceError("explicit owner approval and confirmation required")
        old = self.kyc_mode
        self.kyc_mode = kyc_mode
        event = {"event": "kyc_mode_switch", "from": old, "to": kyc_mode, "actor": actor.get("id"),
                 "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
        self.audit.append(event)
        return event

    def evaluate(self, action: str, actor: dict[str, Any], *, context: dict[str, Any] | None = None,
                 owner_approved: bool = False, votes: dict[str, float] | None = None,
                 quorum: float = 0.67) -> dict[str, Any]:
        context = dict(context or {})
        # Hard invariants apply in every mode including unrestricted.
        for flag in sorted(HARD_INVARIANT_FLAGS):
            if context.get(flag):
                self.audit.append({"event": "denied_hard_invariant", "action": action, "flag": flag, "actor": actor.get("id")})
                return {"allowed": False, "status": "denied_hard_invariant", "reason": flag, "mode": self.mode}
        rule = self.rules.get(action)
        if not rule:
            self.audit.append({"event": "denied_unknown_action", "action": action, "actor": actor.get("id")})
            return {"allowed": False, "status": "denied_unknown_action", "mode": self.mode}
        if MODE_RANK[self.mode] < MODE_RANK[rule.min_mode]:
            self.audit.append({"event": "denied_mode", "action": action, "mode": self.mode, "actor": actor.get("id")})
            return {"allowed": False, "status": "denied_mode", "required_min_mode": rule.min_mode, "mode": self.mode}
        if rule.requires_owner and not owner_approved:
            self.audit.append({"event": "approval_required", "action": action, "actor": actor.get("id")})
            return {"allowed": False, "status": "approval_required", "action": action, "mode": self.mode}
        if rule.requires_kyc:
            if self.kyc_mode != "kyc":
                self.audit.append({"event": "kyc_required", "action": action, "reason": "no_kyc_mode_does_not_exempt_regulated"})
                return {"allowed": False, "status": "kyc_required", "reason": "no_kyc mode does not exempt regulated actions", "mode": self.mode, "kyc_mode": self.kyc_mode}
            if not context.get("kyc_verified"):
                self.audit.append({"event": "kyc_required", "action": action, "reason": "actor_not_verified"})
                return {"allowed": False, "status": "kyc_required", "reason": "actor not KYC-verified", "mode": self.mode, "kyc_mode": self.kyc_mode}
        if rule.requires_consensus:
            total = sum(max(0.0, float(v)) for v in (votes or {}).values())
            yes = sum(max(0.0, float(v)) for v in (votes or {}).values()) if votes and all(float(v) >= 0 for v in votes.values()) else 0.0
            # Accept explicit yes/no map when provided instead of plain weights
            if votes and any(k in ("yes", "no", "abstain") for k in votes):
                yes = max(0.0, float(votes.get("yes", 0.0)))
                total = max(0.0, float(votes.get("yes", 0.0))) + max(0.0, float(votes.get("no", 0.0))) + max(0.0, float(votes.get("abstain", 0.0)))
            share = (yes / total) if total > 0 else 0.0
            if share < quorum:
                self.audit.append({"event": "consensus_required", "action": action, "share": share, "quorum": quorum})
                return {"allowed": False, "status": "consensus_required", "share": share, "quorum": quorum, "mode": self.mode}
        self.audit.append({"event": "allowed", "action": action, "actor": actor.get("id"), "mode": self.mode})
        return {"allowed": True, "status": "allowed", "action": action, "mode": self.mode,
                "jurisdiction_note": "policy engine only; not automatic legal compliance"}

    def status(self) -> dict[str, Any]:
        return {"mode": self.mode, "kyc_mode": self.kyc_mode, "jurisdiction": self.jurisdiction, "rules": sorted(self.rules),
                "hard_invariants": sorted(HARD_INVARIANT_FLAGS), "audited_events": len(self.audit)}


__all__ = ["MODES", "KYC_MODES", "GovernanceError", "Rule", "HARD_INVARIANT_FLAGS", "PolicyEngine"]

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.governance_policy import PolicyEngine, GovernanceError


class GovernanceTests(unittest.TestCase):
    def test_progressive_modes_and_restricted_denies(self):
        p = PolicyEngine("restricted")
        owner = {"id": "o1", "roles": ["owner"]}
        user = {"id": "u1", "roles": []}
        self.assertTrue(p.evaluate("read", user)["allowed"])
        self.assertFalse(p.evaluate("external_write", owner, owner_approved=True)["allowed"])  # standard+ only
        self.assertEqual(p.evaluate("external_write", owner, owner_approved=True)["status"], "denied_mode")
        self.assertFalse(p.evaluate("live_chain_write", owner, owner_approved=True, votes={"yes": 10, "no": 0})["allowed"])

    def test_owner_switch_logged_and_requires_confirmation(self):
        p = PolicyEngine("standard")
        user = {"id": "u1", "roles": []}
        owner = {"id": "o1", "roles": ["owner"]}
        with self.assertRaises(GovernanceError):
            p.switch_mode("unrestricted", user, owner_approval=True, confirm="unrestricted")
        with self.assertRaises(GovernanceError):
            p.switch_mode("unrestricted", owner, owner_approval=False, confirm="unrestricted")
        with self.assertRaises(GovernanceError):
            p.switch_mode("unrestricted", owner, owner_approval=True, confirm="wrong")
        ev = p.switch_mode("unrestricted", owner, owner_approval=True, confirm="unrestricted")
        self.assertEqual(ev["to"], "unrestricted")
        self.assertEqual(p.status()["mode"], "unrestricted")
        self.assertTrue(any(a["event"] == "mode_switch" for a in p.audit))

    def test_unrestricted_relaxes_rules_but_not_hard_invariants(self):
        p = PolicyEngine("unrestricted")
        owner = {"id": "o1", "roles": ["owner"]}
        # live chain action still requires owner approval + consensus
        self.assertEqual(p.evaluate("live_chain_write", owner, owner_approved=True, votes={"yes": 1, "no": 9})["status"], "consensus_required")
        self.assertTrue(p.evaluate("live_chain_write", owner, owner_approved=True, votes={"yes": 9, "no": 1})["allowed"])
        # hard invariants deny even in unrestricted mode
        for flag in ("contains_secret", "bypass_audit", "disable_emergency_stop", "self_grant_permission", "harm_or_illegal_action"):
            res = p.evaluate("live_chain_write", owner, context={flag: True}, owner_approved=True, votes={"yes": 9, "no": 0})
            self.assertFalse(res["allowed"], flag)
            self.assertEqual(res["status"], "denied_hard_invariant")

    def test_unknown_action_denied_and_audit(self):
        p = PolicyEngine("standard")
        res = p.evaluate("teleport", {"id": "u1", "roles": []})
        self.assertEqual(res["status"], "denied_unknown_action")
        self.assertGreaterEqual(len(p.audit), 1)

    def test_standard_owner_approved_external_write(self):
        p = PolicyEngine("standard")
        owner = {"id": "o1", "roles": ["owner"]}
        self.assertEqual(p.evaluate("external_write", owner)["status"], "approval_required")
        self.assertTrue(p.evaluate("external_write", owner, owner_approved=True)["allowed"])


    def test_kyc_modes_and_regulated_action_gating(self):
        p = PolicyEngine("standard", kyc_mode="kyc")
        owner = {"id": "o1", "roles": ["owner"]}
        user = {"id": "u1", "roles": []}
        # regulated fiat payment requires owner approval + KYC verification
        self.assertEqual(p.evaluate("fiat_payment", owner, owner_approved=True)["status"], "kyc_required")
        self.assertTrue(p.evaluate("fiat_payment", owner, owner_approved=True, context={"kyc_verified": True})["allowed"])
        # no-KYC mode owner-switchable; non-regulated self-custody/practice still allowed, regulated still denied
        p.set_kyc_mode("no_kyc", owner, owner_approval=True, confirm="no_kyc")
        self.assertEqual(p.status()["kyc_mode"], "no_kyc")
        self.assertTrue(p.evaluate("practice_payment", user)["allowed"])
        denied = p.evaluate("fiat_payment", owner, owner_approved=True, context={"kyc_verified": True})
        self.assertEqual(denied["status"], "kyc_required")
        self.assertIn("does not exempt", denied["reason"])
        with self.assertRaises(GovernanceError):
            p.set_kyc_mode("kyc", user, owner_approval=True, confirm="kyc")
        with self.assertRaises(GovernanceError):
            p.set_kyc_mode("kyc", owner, owner_approval=False, confirm="kyc")

if __name__ == "__main__":
    unittest.main()

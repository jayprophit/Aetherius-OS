import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.onboarding_network_id import OnboardingService, OnboardingError, make_network_id, commit_government_id, requires_network_id


class OnboardingTests(unittest.TestCase):
    def test_register_permit_network_id_formula(self):
        svc = OnboardingService()
        gov = commit_government_id("SIM-GOV-123", "device-salt-test")
        p = svc.register("alice", "ai-001", "os-ipad-1", gov, kyc_permit_verified=True)
        self.assertEqual(p.network_id, make_network_id(gov, "ai-001", "os-ipad-1"))
        self.assertTrue(p.network_id.startswith("nid_"))
        self.assertEqual(svc.permit_for_username("alice").permit_id, p.permit_id)
        view = p.public_view()
        self.assertNotIn(gov, view)  # commitment not exposed in public view
        self.assertNotIn("SIM-GOV-123", str(svc.audit))

    def test_uniqueness_and_permit_required(self):
        svc = OnboardingService()
        gov = commit_government_id("GOV-A", "salt-a")
        with self.assertRaises(OnboardingError):
            svc.register("bob", "ai-x", "os-x", gov, kyc_permit_verified=False)
        svc.register("alice", "ai-001", "os-1", gov, kyc_permit_verified=True)
        with self.assertRaises(OnboardingError):
            svc.register("alice", "ai-002", "os-1", commit_government_id("G2", "s"), kyc_permit_verified=True)
        with self.assertRaises(OnboardingError):
            svc.register("other", "ai-001", "os-1", commit_government_id("G3", "s"), kyc_permit_verified=True)
        with self.assertRaises(OnboardingError):
            svc.register("other", "ai-003", "os-1", gov, kyc_permit_verified=True)

    def test_payment_requires_network_id_everyday_does_not(self):
        svc = OnboardingService()
        gov = commit_government_id("GOV-P", "salt-p")
        p = svc.register("alice", "ai-p", "os-p", gov, kyc_permit_verified=True)
        self.assertTrue(requires_network_id("payment"))
        self.assertTrue(requires_network_id("fiat_payment"))
        self.assertFalse(requires_network_id("browser"))
        self.assertFalse(requires_network_id("social_post"))
        pay = svc.authorize_activity("payment", username="alice")
        self.assertEqual(pay["status"], "network_id_required")
        ok = svc.authorize_activity("payment", network_id=p.network_id, username="alice")
        self.assertTrue(ok["allowed"]); self.assertTrue(ok["network_id_required"])
        browse = svc.authorize_activity("browser", username="alice")
        self.assertTrue(browse["allowed"]); self.assertFalse(browse["network_id_required"])
        note = svc.authorize_activity("private_note", username="alice")
        self.assertTrue(note["allowed"]); self.assertFalse(note["network_id_required"])

    def test_revoked_network_id_blocks_payment_but_not_browsing(self):
        svc = OnboardingService()
        gov = commit_government_id("GOV-R", "salt-r")
        p = svc.register("alice", "ai-r", "os-r", gov, kyc_permit_verified=True)
        svc.revoke(p.permit_id)
        pay = svc.authorize_activity("payment", network_id=p.network_id)
        self.assertFalse(pay["allowed"]); self.assertEqual(pay["status"], "invalid_network_id")
        self.assertTrue(svc.authorize_activity("browser", username="alice")["allowed"])

    def test_mismatch_and_bad_commitment_rejected(self):
        svc = OnboardingService()
        with self.assertRaises(OnboardingError):
            svc.register("a", "ai", "os", "raw-gov-id", kyc_permit_verified=True)
        gov = commit_government_id("GOV-M", "salt-m")
        p = svc.register("alice", "ai-m", "os-m", gov, kyc_permit_verified=True)
        res = svc.authorize_activity("payment", network_id=p.network_id, username="mallory")
        self.assertFalse(res["allowed"]); self.assertEqual(res["status"], "network_identity_mismatch")


if __name__ == "__main__":
    unittest.main()

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.app_chain_nostr_integration import AppIntegrationRouter, SimulatedChainTransport, SimulatedNostrTransport, IntegrationError
from tools.estate_protocols import verify_nostr_event


class AppRouteTests(unittest.TestCase):
    def test_default_route_policy_groups(self):
        r = AppIntegrationRouter()
        p = r.policy_table()
        self.assertIn("payment", p["chain"])
        self.assertIn("social_post", p["nostr"])
        self.assertIn("purchase_with_announcement", p["both"])
        self.assertIn("private_note", p["nostr"])
        self.assertEqual(r.route_for("unknown-action"), "nostr")
        self.assertEqual(set(p.keys()), {"chain", "nostr", "both"})

    def test_chain_only_action_does_not_create_nostr_event(self):
        r = AppIntegrationRouter(SimulatedChainTransport(live=True, pending=False), SimulatedNostrTransport(live=True))
        out = r.perform("aetherius-commerce", "payment", "buyer", {"amount": 500})
        self.assertEqual(out["route"], "chain")
        self.assertIn("chain", out)
        self.assertNotIn("nostr", out)
        self.assertEqual(out["chain"]["status"], "simulated_submitted")
        self.assertEqual(len(r.nostr.events), 0)

    def test_nostr_only_action_creates_verified_event(self):
        r = AppIntegrationRouter(SimulatedChainTransport(live=True), SimulatedNostrTransport(live=True))
        out = r.perform("aetherius-community", "social_post", "alice", {"text": "hello"})
        self.assertEqual(out["route"], "nostr")
        self.assertNotIn("chain", out)
        self.assertEqual(out["nostr"]["status"], "simulated_published")
        self.assertTrue(out["nostr"]["verified"])
        self.assertEqual(len(r.nostr.events), 1)
        self.assertTrue(verify_nostr_event(r.nostr.events[0]))
        self.assertFalse(r.nostr.events[0]["test-only"] if "test-only" in r.nostr.events[0] else False)

    def test_both_action_uses_chain_and_nostr(self):
        r = AppIntegrationRouter(SimulatedChainTransport(live=True), SimulatedNostrTransport(live=True))
        out = r.perform("aetherius-events", "event_ticket_with_post", "org", {"event": "e1"})
        self.assertEqual(out["route"], "both")
        self.assertEqual(out["chain"]["status"], "simulated_submitted")
        self.assertEqual(out["nostr"]["status"], "simulated_published")
        self.assertEqual(len(r.chain.receipts), 1)
        self.assertEqual(len(r.nostr.events), 1)

    def test_private_data_requires_nostr_encryption_not_central_or_plaintext(self):
        r = AppIntegrationRouter(SimulatedChainTransport(live=False), SimulatedNostrTransport(live=True))
        loc = r.perform("aetherius-notes", "private_note", "u1", {"text": "secret private"})
        self.assertEqual(loc["route"], "nostr")
        self.assertEqual(loc["nostr"]["status"], "queued_requires_nip44_encryption")
        self.assertFalse(loc["nostr"]["plaintext_published"])
        self.assertEqual(len(r.nostr.events), 0)
        pay = r.perform("aetherius-wallet", "payment", "u1", {"amount": 1})
        self.assertEqual(pay["chain"]["status"], "queued_simulation")
        self.assertFalse(pay["chain"]["live"])
        post = r.perform("aetherius-community", "social_post", "u1", {"text": "x"})
        self.assertEqual(post["nostr"]["status"], "simulated_published")
        with self.assertRaises(IntegrationError):
            r.perform("", "payment", "u1")
        with self.assertRaises(IntegrationError):
            AppIntegrationRouter(routes={"x": "local"})

    def test_chain_and_nostr_never_claim_live(self):
        r = AppIntegrationRouter(SimulatedChainTransport(live=True), SimulatedNostrTransport(live=True))
        out = r.perform("aetherius-store", "purchase_with_announcement", "buyer", {"sku": "x"})
        self.assertFalse(out["live"])
        self.assertFalse(out["chain"]["live"])
        self.assertFalse(out["nostr"]["live"])
        self.assertEqual(out["nostr"]["relay"], "none-simulation")


if __name__ == "__main__":
    unittest.main()

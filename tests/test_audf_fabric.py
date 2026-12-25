import copy
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import audf_fabric as F  # noqa: E402


def ev(kind="note", author="did:audf:alice", payload=None, created_at=1):
    return F.Event(author=author, kind=kind, created_at=created_at, payload=payload or {"text": "hello"})


class TestAudfFabric(unittest.TestCase):
    def test_event_id_replay_and_local_persistence(self):
        e = ev()
        self.assertTrue(e.event_id.startswith("sha256:"))
        self.assertEqual(F.Event.from_dict(e.to_dict()).event_id, e.event_id)
        bad = e.to_dict(); bad["payload"] = {"text": "tampered"}
        with self.assertRaises(F.FabricError):
            F.Event.from_dict(bad)
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "state", "events.json")
            store = F.LocalEventStore(path)
            router = F.FabricRouter("local_only", store=store)
            result = router.publish(e, required_capability="storage")
            self.assertEqual(result["status"], "queued_local")
            self.assertEqual(len(store.all()), 1)
            with self.assertRaises(F.FabricError):
                router.publish(e)
            reopened = F.LocalEventStore(path)
            self.assertEqual(len(reopened.all()), 1)
            self.assertEqual(reopened.all()[0]["event_id"], e.event_id)

    def test_modes_local_first_and_blockchain_optional(self):
        with tempfile.TemporaryDirectory() as td:
            store = F.LocalEventStore(os.path.join(td, "events.json"))
            offline = F.FabricRouter("offline", store=store)
            queued = offline.publish(ev("stored"), required_capability="storage")
            self.assertEqual(queued["status"], "queued_local")
            local = F.FabricRouter("local_only", store=store)
            local_res = local.publish(ev("local", payload={"v": 1}))
            self.assertEqual(local_res["status"], "stored_local")
            self.assertFalse(any(p["status"] == "adapter_interface_only" for p in F.FABRIC_PROTOCOLS if p["id"] == "nostr") is False)
            blockchain = [p for p in F.FABRIC_PROTOCOLS if p["id"] == "blockchain"][0]
            self.assertIn("optional", blockchain["status"])
            self.assertEqual(local.adapter_health(), [])

    def test_adapter_routing_fallback_and_outbox(self):
        with tempfile.TemporaryDirectory() as td:
            store = F.LocalEventStore(os.path.join(td, "events.json"))
            router = F.FabricRouter("hybrid", store=store)
            sent = []
            bad = F.FunctionAdapter("nostr.primary", {"communication"}, available=True,
                                    sender=lambda e: (_ for _ in ()).throw(RuntimeError("down")))
            good = F.FunctionAdapter("nostr.fallback", {"communication"}, available=True,
                                     sender=lambda e: (sent.append(e.event_id) or {"ok": True, "receipt": "r1"}))
            router.register_adapter(bad); router.register_adapter(good)
            res = router.publish(ev("social"), required_capability="communication",
                                 authorizer=lambda e: e.kind == "social")
            self.assertEqual(res["status"], "delivered")
            self.assertEqual(res["delivered_to"], ["nostr.fallback"])
            self.assertEqual(sent, [res["event_id"]])
            # unauthorised action denied before append
            with self.assertRaises(F.FabricError):
                router.publish(ev("ledger"), required_capability="communication", authorizer=lambda e: False)
            # offline queue delivery
            router.mode = "offline"
            q = router.publish(ev("queued"), required_capability="communication")
            self.assertEqual(q["status"], "queued_local")
            router.mode = "hybrid"
            dr = router.deliver_outbox()
            self.assertEqual(len(dr["delivered"]), 1)
            self.assertEqual(dr["remaining"], 0)

    def test_required_signature_fails_closed(self):
        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("local_only", store=F.LocalEventStore(os.path.join(td, "e.json")), require_signature=True)
            with self.assertRaises(F.FabricError):
                router.publish(ev())
            accepted = F.FabricRouter("local_only", store=F.LocalEventStore(os.path.join(td, "f.json")),
                                      require_signature=True, verify_signature=lambda e: e.payload.get("signed") is True)
            self.assertEqual(accepted.publish(ev(payload={"signed": True}))["status"], "stored_local")
            with self.assertRaises(F.FabricError):
                accepted.import_remote(ev(payload={"signed": False}).to_dict())

    def test_lww_crdt_converges_deterministically(self):
        a = F.LWWMap("replica-a"); b = F.LWWMap("replica-b")
        a.set("x", "a1", 1); b.set("x", "b1", 2); a.set("y", {"k": 1}, 5); b.set("y", {"k": 2}, 5)
        a2 = a.merge(b); b2 = b.merge(a)
        self.assertEqual(a2.to_dict(), b2.to_dict())
        self.assertEqual(a.get("x"), "b1")
        self.assertEqual(a.get("y"), {"k": 2})  # replica-b tie-break wins at same timestamp
        with self.assertRaises(F.FabricError):
            a.set("bad", 1, float("nan"))

    def test_capability_attenuation_and_verification(self):
        parent = F.CapabilityGrant("g1", "did:audf:alice", "did:audf:agent1", ("read", "write", "deploy"), ("region=uk",))
        child = F.attenuate_grant(parent, grant_id="g2", subject="did:audf:subagent", abilities=["read", "write"], caveats=("region=uk", "time<1h"))
        self.assertEqual(child.proof_ref, "g1")
        self.assertEqual(child.issuer, "did:audf:agent1")
        with self.assertRaises(F.FabricError):
            F.attenuate_grant(parent, grant_id="g3", subject="x", abilities=["admin"])
        with self.assertRaises(F.FabricError):
            F.attenuate_grant(parent, grant_id="g4", subject="x", abilities=["read"], caveats=())
        self.assertTrue(F.verify_grant(child, lambda g: g.grant_id == "g2"))
        with self.assertRaises(F.FabricError):
            F.verify_grant(child, lambda g: False)


if __name__ == "__main__":
    unittest.main()

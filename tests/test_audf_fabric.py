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


def allow(_event):
    return True


class Clock:
    def __init__(self, start=1000.0):
        self.now = start

    def __call__(self):
        return self.now


class TestAudfFabric(unittest.TestCase):
    def test_event_id_immutability_replay_and_local_persistence(self):
        e = ev(payload={"text": "hello", "nested": {"a": [1, 2]}})
        self.assertTrue(e.event_id.startswith("sha256:"))
        self.assertEqual(F.Event.from_dict(e.to_dict()).event_id, e.event_id)
        # Payload is deeply immutable (AUDF-F012).
        with self.assertRaises(TypeError):
            e.payload["text"] = "tampered"
        with self.assertRaises(TypeError):
            e.payload["nested"]["a"].append(3)
        bad = e.to_dict(); bad["payload"] = {"text": "tampered"}
        with self.assertRaises(F.FabricError):
            F.Event.from_dict(bad)
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "state", "events.json")
            store = F.LocalEventStore(path)
            router = F.FabricRouter("local_only", store=store, require_signature=False)
            result = router.publish(e, required_capability="storage", authorizer=allow)
            self.assertEqual(result["status"], "queued_local")
            self.assertEqual(len(store.all()), 1)
            with self.assertRaises(F.FabricError):
                router.publish(e)
            reopened = F.LocalEventStore(path)
            self.assertEqual(len(reopened.all()), 1)
            self.assertEqual(reopened.all()[0]["event_id"], e.event_id)

    def test_modes_local_first_offline_never_delivers_and_blockchain_optional(self):
        with tempfile.TemporaryDirectory() as td:
            store = F.LocalEventStore(os.path.join(td, "events.json"))
            offline = F.FabricRouter("offline", store=store, require_signature=False)
            sent = []
            offline.register_adapter(F.FunctionAdapter("nostr.a", {"communication"},
                                                       sender=lambda e: (sent.append(e.event_id) or {"ok": True, "receipt": "r"})))
            queued = offline.publish(ev("stored"), required_capability="communication", authorizer=allow)
            self.assertEqual(queued["status"], "queued_local")
            # Offline/local-only modes never deliver to adapters (AUDF-F003).
            dr = offline.deliver_outbox(authorizer=allow)
            self.assertEqual(dr["delivered"], [])
            self.assertEqual(dr["blocked"], "mode:offline")
            self.assertEqual(sent, [])
            local = F.FabricRouter("local_only", store=store, require_signature=False)
            local_res = local.publish(ev("local", payload={"v": 1}))
            self.assertEqual(local_res["status"], "stored_local")
            self.assertEqual(local.deliver_outbox(authorizer=allow)["delivered"], [])
            blockchain = [p for p in F.FABRIC_PROTOCOLS if p["id"] == "blockchain"][0]
            self.assertIn("optional", blockchain["status"])
            self.assertEqual(local.adapter_health(), [])

    def test_adapter_routing_capability_enforcement_fallback_and_outbox_delivery(self):
        with tempfile.TemporaryDirectory() as td:
            store = F.LocalEventStore(os.path.join(td, "events.json"))
            clock = Clock()
            router = F.FabricRouter("hybrid", store=store, require_signature=False,
                                    clock=clock, retry_base_delay=10.0, retry_max_delay=100.0)
            sent = []
            bad = F.FunctionAdapter("nostr.primary", {"communication"}, available=True,
                                    sender=lambda e: (_ for _ in ()).throw(RuntimeError("down")))
            good = F.FunctionAdapter("nostr.fallback", {"communication"}, available=True,
                                     sender=lambda e: (sent.append(e.event_id) or {"ok": True, "receipt": "r1"}))
            storage_only = F.FunctionAdapter("storage.only", {"storage"},
                                             sender=lambda e: {"ok": True, "receipt": "r2"})
            router.register_adapter(bad); router.register_adapter(good); router.register_adapter(storage_only)
            res = router.publish(ev("social"), required_capability="communication",
                                 authorizer=lambda e: e.kind == "social")
            self.assertEqual(res["status"], "delivered")
            self.assertEqual(res["delivered_to"], ["nostr.fallback"])
            self.assertEqual(sent, [res["event_id"]])
            # A preferred adapter cannot bypass required capability matching (AUDF-F004).
            with self.assertRaises(F.FabricError):
                router.publish(ev("social"), required_capability="communication", prefer_adapter="storage.only",
                               authorizer=allow)
            # Authorisation required for routing; denial and absence both fail closed.
            with self.assertRaises(F.FabricError):
                router.publish(ev("ledger"), required_capability="communication", authorizer=lambda e: False)
            with self.assertRaises(F.FabricError):
                router.publish(ev("ledger"), required_capability="communication")
            # Offline queue: delivery requires reauthorisation and clock advance (AUDF-F005/F027).
            router.mode = "offline"
            q = router.publish(ev("queued"), required_capability="communication", authorizer=allow)
            self.assertEqual(q["status"], "queued_local")
            router.mode = "hybrid"
            # Reauthorisation denial dead-letters the queued event.
            denied = router.deliver_outbox(authorizer=lambda e: False)
            self.assertEqual(denied["delivered"], [])
            self.assertEqual(denied["dead_lettered"], 1)
            q2 = router.publish(ev("queued-ok"), required_capability="communication", authorizer=allow)
            self.assertEqual(q2["status"], "delivered")  # mode is hybrid again, delivered directly

    def test_retry_backoff_and_dead_letter_with_clock(self):
        with tempfile.TemporaryDirectory() as td:
            clock = Clock()
            store = F.LocalEventStore(os.path.join(td, "events.json"))
            router = F.FabricRouter("hybrid", store=store, require_signature=False, clock=clock,
                                    retry_base_delay=10.0, retry_max_delay=40.0, max_attempts=3,
                                    state_path=os.path.join(td, "state.json"))
            router.register_adapter(F.FunctionAdapter("nostr.fail", {"communication"},
                                                      sender=lambda e: {"ok": False}))
            res = router.publish(ev("retry"), required_capability="communication", authorizer=allow)
            self.assertEqual(res["status"], "queued_delivery_failed")
            self.assertEqual(len(router.outbox), 1)
            first = router.outbox[0]
            self.assertEqual(first["attempts"], 1)
            self.assertGreater(first["next_attempt_at"], clock.now)
            # Too early: deferred, no attempt consumed.
            early = router.deliver_outbox(authorizer=allow)
            self.assertEqual(early["deferred"], 1)
            self.assertEqual(router.outbox[0]["attempts"], 1)
            clock.now += first["next_attempt_at"] - clock.now + 0.1
            r2 = router.deliver_outbox(authorizer=allow)
            self.assertEqual(router.outbox[0]["attempts"], 2)
            self.assertGreater(router.outbox[0]["next_attempt_at"], clock.now)
            clock.now += 1000
            r3 = router.deliver_outbox(authorizer=allow)
            self.assertEqual(len(router.dead_letter), 1)
            self.assertEqual(router.dead_letter[0]["reason"], "delivery_attempts_exhausted")
            # Durable queues survive a restart (AUDF-F011).
            reopened = F.FabricRouter("hybrid", store=store, require_signature=False, clock=clock,
                                      state_path=os.path.join(td, "state.json"))
            self.assertEqual(len(reopened.dead_letter), 1)
            self.assertEqual(reopened.outbox, [])

    def test_durable_outbox_survives_restart_and_reauthorises(self):
        with tempfile.TemporaryDirectory() as td:
            clock = Clock()
            store_path = os.path.join(td, "events.json")
            state_path = os.path.join(td, "router-state.json")
            store = F.LocalEventStore(store_path)
            router = F.FabricRouter("offline", store=store, require_signature=False, clock=clock, state_path=state_path)
            router.publish(ev("queued"), required_capability="communication", authorizer=allow)
            self.assertEqual(len(router.outbox), 1)
            reopened = F.FabricRouter("hybrid", store=F.LocalEventStore(store_path), require_signature=False,
                                      clock=clock, state_path=state_path)
            reopened.register_adapter(F.FunctionAdapter("nostr.a", {"communication"}, sender=lambda e: {"ok": True, "receipt": "r"}))
            self.assertEqual(len(reopened.outbox), 1)
            # Without an authorizer the queued event remains blocked (fail closed).
            blocked = reopened.deliver_outbox(now=clock.now + 10)
            self.assertEqual(blocked["delivered"], [])
            self.assertEqual(blocked["deferred"], 1)
            out = reopened.deliver_outbox(authorizer=allow, now=clock.now + 10)
            self.assertEqual(len(out["delivered"]), 1)
            self.assertEqual(reopened.outbox, [])

    def test_required_signature_fails_closed_including_remote_import(self):
        with tempfile.TemporaryDirectory() as td:
            # Default require_signature=True fails closed when no verifier is configured (AUDF-F006).
            default_router = F.FabricRouter("local_only", store=F.LocalEventStore(os.path.join(td, "d.json")))
            self.assertTrue(default_router.require_signature)
            with self.assertRaises(F.FabricError):
                default_router.publish(ev())
            with self.assertRaises(F.FabricError):
                default_router.import_remote(ev().to_dict())
            # Remote import requires a verifier even when publish verification was explicitly disabled.
            unverified_router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "u.json")),
                                               require_signature=False)
            with self.assertRaises(F.FabricError):
                unverified_router.import_remote(ev().to_dict())
            accepted = F.FabricRouter("local_only", store=F.LocalEventStore(os.path.join(td, "f.json")),
                                      require_signature=True, verify_signature=lambda e: e.payload.get("signed") is True)
            self.assertEqual(accepted.publish(ev(payload={"signed": True}))["status"], "stored_local")
            with self.assertRaises(F.FabricError):
                accepted.publish(ev(payload={"signed": False}))
            with self.assertRaises(F.FabricError):
                accepted.import_remote(ev(payload={"signed": False}).to_dict())
            imported = accepted.import_remote(ev("remote", payload={"signed": True}).to_dict())
            self.assertTrue(imported.event_id.startswith("sha256:"))

    def test_receipts_can_be_required_and_verified(self):
        with tempfile.TemporaryDirectory() as td:
            seen = []

            def verify_receipt(event, adapter_id, receipt):
                seen.append((adapter_id, receipt))
                return receipt == "signed-receipt"

            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")),
                                    require_signature=False, require_receipts=True, receipt_verifier=verify_receipt)
            router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"}, sender=lambda e: {"ok": True, "receipt": "forged"}))
            res = router.publish(ev("ack"), required_capability="communication", authorizer=allow)
            self.assertEqual(res["status"], "queued_delivery_failed")  # forged receipt rejected (AUDF-F026)
            router.register_adapter(F.FunctionAdapter("nostr.b", {"communication"}, sender=lambda e: {"ok": True, "receipt": "signed-receipt"}))
            res2 = router.publish(ev("ack2"), required_capability="communication", authorizer=allow)
            self.assertEqual(res2["status"], "delivered")
            self.assertEqual(res2["delivered_to"], ["nostr.b"])
            self.assertTrue(res2["receipt"]["receipt_verified"])

    def test_event_size_and_queue_capacity_limits(self):
        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")),
                                    require_signature=False, max_event_bytes=1024, max_queue_depth=2)
            with self.assertRaises(F.FabricError):
                router.publish(ev("big", payload={"blob": "x" * 2048}), required_capability="communication", authorizer=allow)
            self.assertEqual(len(router.store.all()), 0)  # validation precedes storage (AUDF-F021/F023)
            with self.assertRaises(F.FabricError):
                router.publish(ev("badcap"), required_capability="not-a-capability", authorizer=allow)
            self.assertEqual(len(router.store.all()), 0)
            router.mode = "offline"
            router.publish(ev("q1"), required_capability="communication", authorizer=allow)
            router.publish(ev("q2"), required_capability="communication", authorizer=allow)
            with self.assertRaises(F.FabricError):
                router.publish(ev("q3"), required_capability="communication", authorizer=allow)
            self.assertEqual(len(router.outbox), 2)

    def test_transactional_store_and_concurrent_writers(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "events.json")
            store = F.LocalEventStore(path)
            original_write = store._write_events

            def failing_write(events):
                raise OSError("simulated disk failure")

            store._write_events = failing_write
            with self.assertRaises(OSError):
                store.append(ev("fail-persist"))
            self.assertEqual(len(store.events), 0)  # memory not modified on failed persist (AUDF-F013)
            self.assertEqual(store.seen, set())
            store._write_events = original_write
            # Two store instances on the same path no longer lose each other's events (AUDF-F014).
            s1 = F.LocalEventStore(path)
            s2 = F.LocalEventStore(path)
            s1.append(ev("from-a"))
            s2.append(ev("from-b"))
            persisted = F.LocalEventStore(path)
            self.assertEqual(sorted(e["kind"] for e in persisted.all()), ["from-a", "from-b"])
            with self.assertRaises(F.FabricError):
                s2.append(ev("from-a"))  # replay of already-persisted event rejected

    def test_lww_crdt_clock_bounds_tombstones_and_deterministic_convergence(self):
        clock = Clock()
        a = F.LWWMap("replica-a", clock=clock)
        b = F.LWWMap("replica-b", clock=clock)
        a.set("x", "a1", 1); b.set("x", "b1", 2); a.set("y", {"k": 1}, 5); b.set("y", {"k": 2}, 5)
        a.set("z", "alive", 1)
        b.delete("z", 2)
        a2 = a.merge(b); b2 = b.merge(a)
        self.assertEqual(a2.to_dict(), b2.to_dict())
        self.assertEqual(a.get("x"), "b1")
        self.assertEqual(a.get("y"), {"k": 2})
        self.assertIsNone(a.get("z"))  # tombstone survived merge (AUDF-F025)
        self.assertNotIn("z", a.keys())
        self.assertEqual(a2.to_dict()["z"]["deleted"], True)
        with self.assertRaises(F.FabricError):
            a.set("bad", 1, float("nan"))
        with self.assertRaises(F.FabricError):
            a.set("future", 1, clock.now + 10 ** 9)  # clock bound (AUDF-F018)
        with self.assertRaises(F.FabricError):
            a.delete("future", clock.now + 10 ** 9)

    def test_capability_attenuation_verifies_parent_and_delegation_chain(self):
        parent = F.CapabilityGrant("g1", "did:audf:alice", "did:audf:agent1", ("read", "write", "deploy"), ("region=uk",))
        verify = lambda g: g.grant_id in ("g1", "g2", "g3")
        child = F.attenuate_grant(parent, grant_id="g2", subject="did:audf:subagent",
                                  abilities=["read", "write"], caveats=("region=uk", "time<1h"), verifier=verify)
        self.assertEqual(child.proof_ref, "g1")
        self.assertEqual(child.issuer, "did:audf:agent1")
        grandchild = F.attenuate_grant(child, grant_id="g3", subject="did:audf:tool",
                                       abilities=["read"], caveats=("region=uk", "time<1h", "purpose=analysis"), verifier=verify)
        self.assertEqual(grandchild.proof_ref, "g2")
        # Attenuation refuses unverified or denied parents (AUDF-F017).
        with self.assertRaises(F.FabricError):
            F.attenuate_grant(parent, grant_id="g9", subject="x", abilities=["read"], verifier=lambda g: False)
        with self.assertRaises(F.FabricError):
            F.attenuate_grant(parent, grant_id="g9", subject="x", abilities=["admin"], verifier=verify)
        with self.assertRaises(F.FabricError):
            F.attenuate_grant(parent, grant_id="g9", subject="x", abilities=["read"], caveats=(), verifier=verify)
        # The complete chain is verified, including linkage and monotonicity.
        self.assertTrue(F.verify_delegation_chain([parent, child, grandchild], verify,
                                                  subject="did:audf:tool", root_subject="did:audf:alice"))
        broken = F.CapabilityGrant("g4", "did:audf:other", "did:audf:tool", ("read",), ("region=uk",), "g2")
        with self.assertRaises(F.FabricError):
            F.verify_delegation_chain([parent, child, broken], lambda g: True)
        with self.assertRaises(F.FabricError):
            F.verify_delegation_chain([parent, child, grandchild], lambda g: g.grant_id != "g3")
        self.assertTrue(F.verify_grant(child, lambda g: g.grant_id == "g2"))
        with self.assertRaises(F.FabricError):
            F.verify_grant(child, lambda g: False)


if __name__ == "__main__":
    unittest.main()

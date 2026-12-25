"""Regression tests for AUDF-F001..AUDF-F028 (Stage 21 remediation).

Each test corresponds to one registered finding. The baseline reproduction
evidence is recorded separately; these tests lock the corrected behaviour so a
regression fails CI.
"""
import hashlib
import inspect
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import audf_fabric as F  # noqa: E402
from tools import audf_protocols as P  # noqa: E402


def digest(data=b"artifact"):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def update_manifest(**overrides):
    m = {"release_id": "AOS-1.0", "version": "1.0.0", "artifact_sha256": digest(),
         "expires_at": 200,
         "signatures": [{"signer": "k1", "signature": "s1", "key_id": "key-1"},
                        {"signer": "k2", "signature": "s2", "key_id": "key-2"}]}
    m.update(overrides)
    return m


VERIFIERS = {"k1": lambda m, s, sig: sig == "s1", "k2": lambda m, s, sig: sig == "s2"}


def update_policy(**overrides):
    kwargs = dict(threshold=2, allowed_signers=("k1", "k2"), current_version="0.9.0")
    kwargs.update(overrides)
    return P.UpdatePolicy(**kwargs)


def protocol_registry():
    reg = P.ProtocolRegistry()
    reg.register(P.ProtocolDescriptor(
        "nostr", ("1.0.0", "1.1.0"), ("communication", "relay"),
        capabilities_by_version={"1.0.0": ("communication",), "1.1.0": ("communication", "relay")}))
    return reg


def allow(_event):
    return True


class Clock:
    def __init__(self, start=1000.0):
        self.now = start

    def __call__(self):
        return self.now


def event(kind="note", payload=None):
    return F.Event(author="did:audf:alice", kind=kind, created_at=1, payload=payload or {"text": "hello"})


class TestAudfSecurityRemediation(unittest.TestCase):
    def test_f001_update_threshold_from_trusted_policy(self):
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(threshold=1), VERIFIERS, update_policy(),
                                     now=100, artifact_bytes=b"artifact")
        out = P.verify_update_manifest(update_manifest(), VERIFIERS, update_policy(),
                                       now=100, artifact_bytes=b"artifact")
        self.assertEqual(out["threshold"], 2)
        # One signing key cannot fill two threshold slots.
        shared = update_manifest(signatures=[{"signer": "k1", "signature": "s1", "key_id": "same"},
                                             {"signer": "k2", "signature": "s2", "key_id": "same"}])
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(shared, VERIFIERS, update_policy(), now=100, artifact_bytes=b"artifact")
        # Unauthorised signers are never counted.
        rogue = update_manifest(signatures=[{"signer": "rogue", "signature": "s1", "key_id": "key-1"},
                                            {"signer": "k2", "signature": "s2", "key_id": "key-2"}])
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(rogue, VERIFIERS, update_policy(), now=100, artifact_bytes=b"artifact")

    def test_f002_service_trust_requires_authenticated_registration(self):
        directory = P.ServiceDirectory(protocol_registry(), clock=lambda: 1000.0)
        rec = P.ServiceRecord("relay-a", "nostr", "1.1.0", ("communication", "relay"), "trusted", None, "local://a", 2000.0)
        with self.assertRaises(P.ProtocolError):
            directory.register(rec, authorizer=None)
        with self.assertRaises(P.ProtocolError):
            directory.register(rec, authorizer=lambda r: False)
        stored = directory.register(rec, authorizer=lambda r: "reviewed")
        self.assertEqual(stored.trust_state, "reviewed")  # authority decides the trust state

    def test_f003_offline_and_local_only_never_deliver(self):
        with tempfile.TemporaryDirectory() as td:
            clock = Clock()
            store = F.LocalEventStore(os.path.join(td, "e.json"))
            for mode in ("offline", "local_only"):
                router = F.FabricRouter(mode, store=store, require_signature=False, clock=clock)
                sent = []
                router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"},
                                                          sender=lambda e: (sent.append(e.event_id) or {"ok": True, "receipt": "r"})))
                router.publish(event("queued-" + mode), required_capability="communication", authorizer=allow)
                result = router.deliver_outbox(authorizer=allow, now=clock.now + 10 ** 6)
                self.assertEqual(result["delivered"], [])
                self.assertEqual(result["blocked"], "mode:" + mode)
                self.assertEqual(sent, [])

    def test_f004_preferred_adapter_cannot_bypass_capability(self):
        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")), require_signature=False)
            router.register_adapter(F.FunctionAdapter("storage.only", {"storage"}, sender=lambda e: {"ok": True, "receipt": "r"}))
            with self.assertRaises(F.FabricError):
                router.publish(event(), required_capability="communication", prefer_adapter="storage.only", authorizer=allow)
            # Even if queued earlier, delivery never uses an adapter lacking the capability.
            self.assertEqual(router.store.all(), [])

    def test_f005_queued_events_reauthorised_before_delivery(self):
        with tempfile.TemporaryDirectory() as td:
            clock = Clock()
            store = F.LocalEventStore(os.path.join(td, "e.json"))
            router = F.FabricRouter("offline", store=store, require_signature=False, clock=clock)
            sent = []
            router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"},
                                                      sender=lambda e: (sent.append(e.event_id) or {"ok": True, "receipt": "r"})))
            router.publish(event("queued"), required_capability="communication", authorizer=allow)
            router.mode = "hybrid"
            # No authorizer at delivery: blocked, not delivered.
            blocked = router.deliver_outbox(now=clock.now + 100)
            self.assertEqual(blocked["delivered"], [])
            self.assertEqual(blocked["deferred"], 1)
            self.assertEqual(sent, [])
            # Changed policy denies: dead-lettered, never delivered.
            denied = router.deliver_outbox(authorizer=lambda e: False, now=clock.now + 100)
            self.assertEqual(denied["delivered"], [])
            self.assertEqual(denied["dead_lettered"], 1)
            self.assertEqual(sent, [])
            # Fresh authorisation permits delivery; an event denied by the current policy is not delivered.
            router.mode = "offline"
            router.publish(event("queued-2"), required_capability="communication", authorizer=allow)
            router.publish(event("queued-3", payload={"n": 3}), required_capability="communication", authorizer=allow)
            router.mode = "hybrid"
            out = router.deliver_outbox(authorizer=lambda e: e.payload.get("n") == 3, now=clock.now + 200)
            self.assertEqual(len(out["delivered"]), 1)
            self.assertEqual(sent, [out["delivered"][0]["event_id"]])

    def test_f006_signature_verification_fails_closed_by_default_and_on_import(self):
        with tempfile.TemporaryDirectory() as td:
            default_router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")))
            self.assertTrue(default_router.require_signature)
            with self.assertRaises(F.FabricError):
                default_router.publish(event())
            legacy = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e2.json")), require_signature=False)
            with self.assertRaises(F.FabricError):
                legacy.import_remote(event().to_dict())  # remote import never skips verification

    def test_f007_update_expiry_required(self):
        missing = update_manifest(); missing.pop("expires_at")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(missing, VERIFIERS, update_policy(), now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(expires_at=50), VERIFIERS, update_policy(), now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(expires_at=10 ** 9), VERIFIERS, update_policy(), now=100, artifact_bytes=b"artifact")

    def test_f008_non_finite_expiry_rejected(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.assertRaises(P.ProtocolError):
                P.verify_update_manifest(update_manifest(expires_at=bad), VERIFIERS, update_policy(),
                                         now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(), VERIFIERS, update_policy(), now=float("nan"), artifact_bytes=b"artifact")

    def test_f009_rollback_and_downgrade_protection(self):
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(version="0.9.0"), VERIFIERS, update_policy(),
                                     now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(version="0.5.0"), VERIFIERS, update_policy(minimum_version="0.8.0"),
                                     now=100, artifact_bytes=b"artifact")

    def test_f010_artifact_digest_verified_against_actual_bytes(self):
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(), VERIFIERS, update_policy(), now=100, artifact_bytes=b"tampered")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(update_manifest(), VERIFIERS, update_policy(), now=100)
        out = P.verify_update_manifest(update_manifest(), VERIFIERS, update_policy(), now=100, artifact_bytes=b"artifact")
        self.assertTrue(out["artifact_digest_verified"])
        self.assertTrue(P.verify_artifact_bytes(update_manifest(), b"artifact").startswith("sha256:"))

    def test_f011_outbox_and_dead_letter_persisted(self):
        with tempfile.TemporaryDirectory() as td:
            clock = Clock()
            store_path = os.path.join(td, "e.json")
            state_path = os.path.join(td, "state.json")
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(store_path), require_signature=False, clock=clock,
                                    max_attempts=1, state_path=state_path)
            router.register_adapter(F.FunctionAdapter("nostr.fail", {"communication"}, sender=lambda e: {"ok": False}))
            router.publish(event("x"), required_capability="communication", authorizer=allow)
            router.deliver_outbox(authorizer=allow, now=clock.now + 10 ** 6)
            self.assertEqual(len(router.dead_letter), 1)
            router.mode = "offline"
            router.publish(event("y"), required_capability="communication", authorizer=allow)
            self.assertEqual(len(router.outbox), 1)
            reopened = F.FabricRouter("hybrid", store=F.LocalEventStore(store_path), require_signature=False,
                                      clock=clock, state_path=state_path)
            self.assertEqual(len(reopened.outbox), 1)
            self.assertEqual(len(reopened.dead_letter), 1)
            self.assertEqual(reopened.dead_letter[0]["reason"], "delivery_attempts_exhausted")

    def test_f012_event_payload_deeply_immutable(self):
        e = event(payload={"nested": {"a": [1, 2]}})
        before = e.event_id
        with self.assertRaises(TypeError):
            e.payload["nested"] = 1
        with self.assertRaises(TypeError):
            e.payload["nested"]["a"].append(3)
        with self.assertRaises(TypeError):
            e.payload.clear()
        self.assertEqual(e.event_id, before)

    def test_f013_failed_persistence_does_not_mutate_memory(self):
        with tempfile.TemporaryDirectory() as td:
            store = F.LocalEventStore(os.path.join(td, "e.json"))
            store._write_events = lambda events: (_ for _ in ()).throw(OSError("disk full"))
            with self.assertRaises(OSError):
                store.append(event())
            self.assertEqual(len(store.events), 0)
            self.assertEqual(store.seen, set())
            self.assertEqual(store.all(), [])

    def test_f014_concurrent_writers_do_not_lose_events(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "e.json")
            a = F.LocalEventStore(path)
            b = F.LocalEventStore(path)
            a.append(event("a"))
            b.append(event("b"))
            reopened = F.LocalEventStore(path)
            self.assertEqual(sorted(x["kind"] for x in reopened.all()), ["a", "b"])
            with self.assertRaises(F.FabricError):
                b.append(event("a"))
            self.assertIn("_lock", vars(a))

    def test_f015_service_endpoint_policy(self):
        directory = P.ServiceDirectory(protocol_registry(), clock=lambda: 1000.0)
        for bad in ("javascript:alert(1)", "https://" + "user" + ":" + "pass" + "@example.org/a", "file:///etc/passwd", "a" * 5000, "local://a b"):
            with self.assertRaises(P.ProtocolError):
                directory.register(P.ServiceRecord("svc", "nostr", "1.0.0", ("communication",), "trusted", None, bad, 2000.0),
                                   authorizer=lambda r: True)

    def test_f016_revocation_requires_authority(self):
        directory = P.ServiceDirectory(protocol_registry(), clock=lambda: 1000.0)
        directory.register(P.ServiceRecord("relay-a", "nostr", "1.0.0", ("communication",), "trusted", None, "local://a", 2000.0),
                           authorizer=lambda r: True)
        with self.assertRaises(P.ProtocolError):
            directory.revoke("relay-a", authorizer=None)
        with self.assertRaises(P.ProtocolError):
            directory.revoke("relay-a", authorizer=lambda r: False)
        self.assertEqual(directory.services["relay-a"].trust_state, "trusted")
        directory.revoke("relay-a", authorizer=lambda r: True)
        self.assertEqual(directory.services["relay-a"].trust_state, "revoked")

    def test_f017_attenuation_verifies_parent_and_chain(self):
        parent = F.CapabilityGrant("g1", "did:audf:alice", "did:audf:agent", ("read", "write"))
        with self.assertRaises(F.FabricError):
            F.attenuate_grant(parent, grant_id="g2", subject="did:audf:sub", abilities=["read"],
                              verifier=lambda g: False)
        child = F.attenuate_grant(parent, grant_id="g2", subject="did:audf:sub", abilities=["read"],
                                  verifier=lambda g: g.grant_id == "g1")
        with self.assertRaises(F.FabricError):
            F.verify_delegation_chain([parent, child], lambda g: False)
        forged = F.CapabilityGrant("g3", "did:audf:attacker", "did:audf:sub", ("read",), (), "g1")
        with self.assertRaises(F.FabricError):
            F.verify_delegation_chain([parent, forged], lambda g: True)
        self.assertTrue(F.verify_delegation_chain([parent, child], lambda g: True, subject="did:audf:sub"))

    def test_f018_crdt_clock_bounds(self):
        clock = Clock()
        crdt = F.LWWMap("replica-a", clock=clock, max_future_skew=60.0)
        with self.assertRaises(F.FabricError):
            crdt.set("k", "v", clock.now + 61)
        with self.assertRaises(F.FabricError):
            crdt.set("k", "v", float("inf"))
        crdt.set("k", "v", clock.now + 59)
        self.assertEqual(crdt.get("k"), "v")

    def test_f019_version_specific_capabilities(self):
        reg = protocol_registry()
        remote = P.ProtocolDescriptor("nostr", ("1.0.0",), ("communication", "relay"),
                                      capabilities_by_version={"1.0.0": ("communication", "relay")})
        out = P.negotiate_protocol(reg, "nostr", ["1.0.0"], remote)
        self.assertEqual(out["version"], "1.0.0")
        self.assertEqual(out["capabilities"], ["communication"])  # relay is 1.1.0-only locally

    def test_f020_noncanonical_semver_rejected(self):
        for bad in ("01.0.0", "1.02.0", "1.0.03", "1.0", "1.0.0.0", "1.0.0-beta", " 1.0.0", "1.0.0\n"):
            with self.assertRaises(P.ProtocolError):
                P.ProtocolDescriptor("nostr", (bad,), ("communication",))
        self.assertEqual(P.ProtocolDescriptor("nostr", ("0.1.2",), ("communication",)).versions, ("0.1.2",))

    def test_f021_capability_validated_before_storage(self):
        with tempfile.TemporaryDirectory() as td:
            store = F.LocalEventStore(os.path.join(td, "e.json"))
            router = F.FabricRouter("hybrid", store=store, require_signature=False)
            with self.assertRaises(F.FabricError):
                router.publish(event(), required_capability="bogus", authorizer=allow)
            self.assertEqual(len(store.all()), 0)

    def test_f022_no_ineffective_routing_conditional(self):
        self.assertNotIn("and False", inspect.getsource(F.FabricRouter))
        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("federated", store=F.LocalEventStore(os.path.join(td, "e.json")), require_signature=False)
            router.register_adapter(F.FunctionAdapter("libp2p.net", {"communication"}, requires_network=True,
                                                      sender=lambda e: {"ok": True, "receipt": "r"}))
            res = router.publish(event(), required_capability="communication", authorizer=allow)
            self.assertEqual(res["status"], "delivered")
            self.assertEqual(res["delivered_to"], ["libp2p.net"])

    def test_f023_message_and_queue_bounds(self):
        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")),
                                    require_signature=False, max_event_bytes=512, max_queue_depth=1, max_dead_letters=1)
            with self.assertRaises(F.FabricError):
                router.publish(event(payload={"blob": "x" * 1024}), required_capability="communication", authorizer=allow)
            router.mode = "offline"
            router.publish(event("one"), required_capability="communication", authorizer=allow)
            with self.assertRaises(F.FabricError):
                router.publish(event("two"), required_capability="communication", authorizer=allow)
            self.assertEqual(len(router.outbox), 1)

    def test_f024_discovery_freshness_leases(self):
        now = [1000.0]
        directory = P.ServiceDirectory(protocol_registry(), clock=lambda: now[0])
        with self.assertRaises(P.ProtocolError):
            directory.register(P.ServiceRecord("no-lease", "nostr", "1.0.0", ("communication",), "trusted", None, "local://a"),
                               authorizer=lambda r: True)
        directory.register(P.ServiceRecord("leased", "nostr", "1.0.0", ("communication",), "trusted", None, "local://a", 1500.0),
                           authorizer=lambda r: True)
        self.assertEqual(len(directory.discover("communication")), 1)
        now[0] = 1501.0
        with self.assertRaises(P.ProtocolError):
            directory.discover("communication")
        directory.renew("leased", 2500.0, authorizer=lambda r: True)
        self.assertEqual(len(directory.discover("communication")), 1)

    def test_f025_crdt_tombstones(self):
        clock = Clock()
        a = F.LWWMap("replica-a", clock=clock)
        b = F.LWWMap("replica-b", clock=clock)
        a.set("k", "value", 1)
        b.delete("k", 2)
        a.merge(b)
        self.assertIsNone(a.get("k", None))
        self.assertEqual(a.keys(), [])
        c = F.LWWMap("replica-c", clock=clock)
        c.set("k", "stale", 1)
        c.merge(a)
        self.assertIsNone(c.get("k"))  # older set cannot resurrect a tombstone
        c.set("k", "revived", 3)
        self.assertEqual(c.get("k"), "revived")

    def test_f026_delivery_receipts_authenticated(self):
        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")),
                                    require_signature=False, require_receipts=True,
                                    receipt_verifier=lambda e, aid, receipt: receipt == "valid")
            router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"}, sender=lambda e: {"ok": True}))
            res = router.publish(event("no-receipt"), required_capability="communication", authorizer=allow)
            self.assertEqual(res["status"], "queued_delivery_failed")
            router.register_adapter(F.FunctionAdapter("nostr.b", {"communication"}, sender=lambda e: {"ok": True, "receipt": "forged"}))
            res2 = router.publish(event("forged"), required_capability="communication", authorizer=allow)
            self.assertEqual(res2["status"], "queued_delivery_failed")
            router.register_adapter(F.FunctionAdapter("nostr.c", {"communication"}, sender=lambda e: {"ok": True, "receipt": "valid"}))
            res3 = router.publish(event("valid"), required_capability="communication", authorizer=allow)
            self.assertEqual(res3["status"], "delivered")
            self.assertTrue(res3["receipt"]["receipt_verified"])

    def test_f027_exponential_backoff_and_scheduling(self):
        with tempfile.TemporaryDirectory() as td:
            clock = Clock()
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")), require_signature=False,
                                    clock=clock, retry_base_delay=5.0, retry_max_delay=12.0, max_attempts=4)
            router.register_adapter(F.FunctionAdapter("nostr.fail", {"communication"}, sender=lambda e: {"ok": False}))
            router.publish(event(), required_capability="communication", authorizer=allow)
            item = router.outbox[0]
            self.assertEqual(item["attempts"], 1)
            self.assertAlmostEqual(item["next_attempt_at"], clock.now + 5.0)
            self.assertEqual(router.deliver_outbox(authorizer=allow)["deferred"], 1)  # too early
            clock.now += 5.0
            router.deliver_outbox(authorizer=allow)
            self.assertEqual(router.outbox[0]["attempts"], 2)
            self.assertAlmostEqual(router.outbox[0]["next_attempt_at"], clock.now + 10.0)
            clock.now += 10.0
            router.deliver_outbox(authorizer=allow)
            self.assertAlmostEqual(router.outbox[0]["next_attempt_at"], clock.now + 12.0)  # capped
            clock.now += 12.0
            router.deliver_outbox(authorizer=allow)
            self.assertEqual(len(router.dead_letter), 1)

    def test_f028_registries_durable(self):
        with tempfile.TemporaryDirectory() as td:
            rpath = os.path.join(td, "protocols.json")
            dpath = os.path.join(td, "services.json")
            reg = P.ProtocolRegistry(rpath)
            reg.register(P.ProtocolDescriptor("nostr", ("1.0.0",), ("communication",)))
            directory = P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0)
            directory.register(P.ServiceRecord("relay", "nostr", "1.0.0", ("communication",), "trusted", None, "local://r", 2000.0),
                               authorizer=lambda r: True)
            reg2 = P.ProtocolRegistry(rpath)
            self.assertEqual(reg2.list()[0]["protocol_id"], "nostr")
            directory2 = P.ServiceDirectory(reg2, path=dpath, clock=lambda: 1000.0)
            self.assertEqual(directory2.services["relay"].endpoint, "local://r")
            self.assertEqual(directory2.services["relay"].trust_state, "trusted")


if __name__ == "__main__":
    unittest.main()

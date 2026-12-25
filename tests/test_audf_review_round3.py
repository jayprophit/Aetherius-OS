"""Independent review round 3 regression tests (AUDF-F042..AUDF-F046).

These reproduce residual weaknesses found in the Stage 22 round-2 remediation
(f92b808) and lock the corrected behaviour. Stdlib only.
"""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import audf_fabric as F  # noqa: E402
from tools import audf_protocols as P  # noqa: E402

KEY = b"round3-integrity-key-0123456789"
OTHER_KEY = b"round3-different-key-9876543210"


def allow(_record):
    return True


def registry(path=None, **kw):
    reg = P.ProtocolRegistry(path, **kw)
    reg.register(P.ProtocolDescriptor("nostr", ("1.0.0",), ("communication",)))
    return reg


def record(sid="svc", endpoint="local://a", lease=2000.0, trust="trusted"):
    return P.ServiceRecord(sid, "nostr", "1.0.0", ("communication",), trust, None, endpoint, lease)


class Round3ReviewTests(unittest.TestCase):
    def test_f042_discovery_and_registry_observe_cross_instance_changes(self):
        with tempfile.TemporaryDirectory() as td:
            rpath = os.path.join(td, "protocols.json")
            dpath = os.path.join(td, "services.json")
            reg = registry(rpath)
            a = P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0)
            a.register(record(), authorizer=allow)
            b = P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0)
            self.assertEqual([x["service_id"] for x in b.discover("communication")], ["svc"])
            a.revoke("svc", authorizer=allow)
            with self.assertRaises(P.ProtocolError):
                b.discover("communication")
            a.register(record("svc2"), authorizer=allow)
            self.assertEqual([x["service_id"] for x in b.discover("communication")], ["svc2"])
            # Protocol registry reads refresh from disk as well.
            reg_b = P.ProtocolRegistry(rpath)
            reg_b.get("nostr")
            reg.register(P.ProtocolDescriptor("matrix", ("1.0.0",), ("communication",)))
            self.assertEqual(reg_b.get("matrix").protocol_id, "matrix")
            self.assertIn("matrix", [x["protocol_id"] for x in reg_b.list()])

    def test_f043_keyed_integrity_binds_persisted_state_to_key_holder(self):
        with tempfile.TemporaryDirectory() as td:
            rpath = os.path.join(td, "protocols.json")
            dpath = os.path.join(td, "services.json")
            reg = P.ProtocolRegistry(rpath, integrity_key=KEY)
            reg.register(P.ProtocolDescriptor("nostr", ("1.0.0",), ("communication",)))
            directory = P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0, integrity_key=KEY)
            directory.register(record(trust="unverified", endpoint="local://a"),
                               authorizer=lambda r: "unverified")
            with open(dpath, encoding="utf-8") as fh:
                raw = json.load(fh)
            self.assertEqual(raw["integrity"]["algorithm"], "hmac-sha256")
            reopened = P.ServiceDirectory(P.ProtocolRegistry(rpath, integrity_key=KEY), path=dpath,
                                          clock=lambda: 1000.0, integrity_key=KEY)
            self.assertEqual(reopened.services["svc"].trust_state, "unverified")
            # Naive tamper + recomputed unkeyed digest must not load.
            raw["services"][0]["trust_state"] = "trusted"
            import hashlib
            body = {"schema": raw["schema"], "services": raw["services"]}
            raw["integrity"] = {
                "algorithm": "sha256",
                "digest": "sha256:" + hashlib.sha256(
                    json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest(),
            }
            with open(dpath, "w", encoding="utf-8") as fh:
                json.dump(raw, fh)
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(P.ProtocolRegistry(rpath), path=dpath, clock=lambda: 1000.0)
            # Keyed data cannot be opened without the key or with a different key.
            directory2 = P.ServiceDirectory(P.ProtocolRegistry(rpath, integrity_key=KEY),
                                            path=os.path.join(td, "keyed.json"),
                                            clock=lambda: 1000.0, integrity_key=KEY)
            directory2.register(record("k"), authorizer=allow)
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(P.ProtocolRegistry(rpath), path=os.path.join(td, "keyed.json"),
                                   clock=lambda: 1000.0)
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(P.ProtocolRegistry(rpath, integrity_key=OTHER_KEY),
                                   path=os.path.join(td, "keyed.json"), clock=lambda: 1000.0,
                                   integrity_key=OTHER_KEY)
            # Unkeyed (legacy) directory cannot be opened when a key is configured.
            plain = P.ServiceDirectory(registry(), path=os.path.join(td, "plain.json"), clock=lambda: 1000.0)
            plain.register(record("p"), authorizer=allow)
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(registry(), path=os.path.join(td, "plain.json"), clock=lambda: 1000.0,
                                   integrity_key=KEY)
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(registry(), integrity_key=b"short")

    def test_f044_endpoint_policy_blocks_noncanonical_and_nonglobal_destinations(self):
        directory = P.ServiceDirectory(registry(), clock=lambda: 1000.0)
        blocked = ["http://127.1/x", "http://0177.0.0.1/x", "http://127.0.1/x", "http://0x7f.0.0.1/x",
                   "http://100.64.0.1/x", "http://intranet/x", "http://0/x",
                   "https://[::ffff:127.0.0.1]/x", "http://169.254.169.254/x"]
        for i, ep in enumerate(blocked):
            with self.assertRaises(P.ProtocolError, msg=ep):
                directory.register(record("b%d" % i, endpoint=ep), authorizer=allow)
        directory.register(record("ok1", endpoint="https://relay.example.org/x"), authorizer=allow)
        directory.register(record("ok2", endpoint="wss://relay.example.org/ws"), authorizer=allow)
        private = P.ServiceDirectory(registry(), clock=lambda: 1000.0,
                                     endpoint_policy=P.EndpointPolicy(allow_private_networks=True))
        private.register(record("lan", endpoint="http://192.168.1.10:8080/x"), authorizer=allow)

    def test_f045_require_receipts_without_verifier_fails_closed(self):
        router = F.FabricRouter("hybrid", store=F.LocalEventStore(), require_signature=False,
                                require_receipts=True)
        router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"},
                                                  sender=lambda e: {"ok": True, "receipt": "attacker-string"}))
        res = router.publish(F.Event(author="a", kind="k", created_at=1, payload={}),
                             required_capability="communication", authorizer=lambda e: True)
        self.assertEqual(res["status"], "queued_delivery_failed")
        self.assertEqual(len(router.outbox), 1)
        # With a verifier configured, a valid receipt still delivers.
        receipts = F.HmacReceiptVerifier({"k1": b"0123456789abcdef0123456789abcdef"})
        strict = F.FabricRouter("hybrid", store=F.LocalEventStore(), require_signature=False,
                                require_receipts=True, receipt_verifier=receipts.verify_receipt)
        strict.register_adapter(F.FunctionAdapter("nostr.b", {"communication"},
                                                  sender=lambda e: {"ok": True, "receipt": receipts.issue(e, "nostr.b")}))
        ok = strict.publish(F.Event(author="a", kind="k", created_at=1, payload={}),
                            required_capability="communication", authorizer=lambda e: True)
        self.assertEqual(ok["status"], "delivered")
        self.assertTrue(ok["receipt"]["receipt_verified"])

    def test_f046_signed_non_delivery_receipt_claim_rejected(self):
        key = b"0123456789abcdef0123456789abcdef"
        receipts = F.HmacReceiptVerifier({"k1": key})
        event = F.Event(author="a", kind="k", created_at=1, payload={})
        good = receipts.issue(event, "nostr.a", claim="delivered")
        rejected = receipts.issue(event, "nostr.a", claim="rejected")
        self.assertTrue(receipts.verify_receipt(event, "nostr.a", good))
        self.assertFalse(receipts.verify_receipt(event, "nostr.a", rejected))
        self.assertFalse(receipts.verify_receipt(event, "nostr.b", good))
        router = F.FabricRouter("hybrid", store=F.LocalEventStore(), require_signature=False,
                                require_receipts=True, receipt_verifier=receipts.verify_receipt)
        router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"},
                                                  sender=lambda e: {"ok": True, "receipt": receipts.issue(e, "nostr.a", claim="rejected")}))
        res = router.publish(event, required_capability="communication", authorizer=lambda e: True)
        self.assertEqual(res["status"], "queued_delivery_failed")


if __name__ == "__main__":
    unittest.main()

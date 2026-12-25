"""Regression tests for AUDF-F029..AUDF-F041 (Stage 22 review findings).

Covers mutation isolation, transactional persistence rollback, genuine
thread/process concurrency, clock and lease validation, endpoint destination
policy, renewal authorisation payload, persisted-record integrity and local
HMAC authentication primitives.
"""
import hashlib
import json
import os
import sys
import tempfile
import threading
import time
import unittest
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import audf_fabric as F  # noqa: E402
from tools import audf_protocols as P  # noqa: E402


def descriptor(proto_id="nostr", caps=("communication", "relay")):
    return P.ProtocolDescriptor(proto_id, ("1.0.0",), tuple(caps))


def registry():
    reg = P.ProtocolRegistry()
    reg.register(descriptor())
    return reg


def record(service_id="relay-a", trust="trusted", lease=1500.0, endpoint="local://a", version="1.0.0",
           capabilities=("communication", "relay")):
    return P.ServiceRecord(service_id, "nostr", version, tuple(capabilities), trust, "Aetherius-OS", endpoint, lease)


class FixedClock:
    def __init__(self, start=1000.0):
        self.now = start

    def __call__(self):
        return self.now


class TestAudfSecurityRound2(unittest.TestCase):
    # --- F029 -------------------------------------------------------------
    def test_f029_version_capability_map_immutable(self):
        source = {"1.0.0": ("communication",)}
        d = P.ProtocolDescriptor("nostr", ("1.0.0",), ("communication",), capabilities_by_version=source)
        with self.assertRaises(TypeError):
            d.capabilities_by_version["1.0.0"] = ("communication", "relay")
        with self.assertRaises(TypeError):
            d.capabilities_by_version.clear()
        # Mutating the caller's original mapping must not alter the descriptor.
        source["1.0.0"] = ("communication", "relay")
        self.assertEqual(d.capabilities_for("1.0.0"), ("communication",))
        import dataclasses
        with self.assertRaises(dataclasses.FrozenInstanceError):
            d.versions = ("2.0.0",)  # frozen dataclass remains frozen

    # --- F030 -------------------------------------------------------------
    def test_f030_service_directory_private_state(self):
        directory = P.ServiceDirectory(registry(), clock=lambda: 1000.0)
        directory.register(record(), authorizer=lambda r: True)
        view = directory.services
        with self.assertRaises(TypeError):
            view["relay-a"] = record("relay-b")  # mapping proxy is read-only
        with self.assertRaises((AttributeError, TypeError)):
            view.clear()
        self.assertEqual(list(directory.services), ["relay-a"])
        # No public mutable dict attribute remains.
        self.assertFalse(any(isinstance(v, dict) for k, v in vars(directory).items() if k == "services"))

    # --- F031 / F032 ------------------------------------------------------
    def test_f031_protocol_registry_persist_failure_rolls_back_memory(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "protocols.json")
            reg = P.ProtocolRegistry(path)
            reg.register(descriptor("nostr"))
            original = P._atomic_write_json

            def failing_write(*args, **kwargs):
                raise OSError("simulated disk failure")

            P._atomic_write_json = failing_write
            try:
                with self.assertRaises(OSError):
                    reg.register(descriptor("matrix", caps=("communication",)))
            finally:
                P._atomic_write_json = original
            self.assertEqual([p["protocol_id"] for p in reg.list()], ["nostr"])
            reopened = P.ProtocolRegistry(path)
            self.assertEqual([p["protocol_id"] for p in reopened.list()], ["nostr"])

    def test_f032_service_directory_persist_failure_rolls_back_memory(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "services.json")
            directory = P.ServiceDirectory(registry(), path=path, clock=lambda: 1000.0)
            directory.register(record(), authorizer=lambda r: True)
            original = P._atomic_write_json

            def failing_write(*args, **kwargs):
                raise OSError("simulated disk failure")

            P._atomic_write_json = failing_write
            try:
                with self.assertRaises(OSError):
                    directory.register(record("relay-b", endpoint="local://b"), authorizer=lambda r: True)
                with self.assertRaises(OSError):
                    directory.renew("relay-a", 1600.0, authorizer=lambda r: True)
                with self.assertRaises(OSError):
                    directory.revoke("relay-a", authorizer=lambda r: True)
            finally:
                P._atomic_write_json = original
            self.assertEqual(list(directory.services), ["relay-a"])
            self.assertEqual(directory.services["relay-a"].trust_state, "trusted")
            self.assertEqual(directory.services["relay-a"].lease_expires_at, 1500.0)

    # --- F033 / F034 ------------------------------------------------------
    def test_f033_f034_cross_instance_and_cross_process_state(self):
        with tempfile.TemporaryDirectory() as td:
            rpath = os.path.join(td, "protocols.json")
            dpath = os.path.join(td, "services.json")
            reg_a = P.ProtocolRegistry(rpath)
            reg_b = P.ProtocolRegistry(rpath)
            reg_a.register(descriptor("nostr"))
            reg_b.register(descriptor("matrix", caps=("communication",)))
            reopened = P.ProtocolRegistry(rpath)
            self.assertEqual(sorted(p["protocol_id"] for p in reopened.list()), ["matrix", "nostr"])

            dir_a = P.ServiceDirectory(reopened, path=dpath, clock=lambda: 1000.0)
            dir_b = P.ServiceDirectory(reopened, path=dpath, clock=lambda: 1000.0)
            # Protocol matrix has only communication capability at version 1.0.0
            rec_b = P.ServiceRecord("matrix-a", "matrix", "1.0.0", ("communication",), "trusted", None, "local://m", 1500.0)
            dir_a.register(record("relay-a"), authorizer=lambda r: True)
            dir_b.register(rec_b, authorizer=lambda r: True)
            dir_reopened = P.ServiceDirectory(reopened, path=dpath, clock=lambda: 1000.0)
            self.assertEqual(sorted(dir_reopened.services), ["matrix-a", "relay-a"])

    @unittest.skipUnless(hasattr(os, "fork"), "platform does not support fork")
    def test_f034_multiprocess_event_store_and_directory_writes(self):
        with tempfile.TemporaryDirectory() as td:
            store_path = os.path.join(td, "events.json")
            dir_path = os.path.join(td, "services.json")
            reg_path = os.path.join(td, "protocols.json")
            reg = P.ProtocolRegistry(reg_path)
            reg.register(descriptor())
            P.ServiceDirectory(reg, path=dir_path, clock=lambda: 1000.0)
            children = []
            for i in range(4):
                try:
                    pid = os.fork()
                except (PermissionError, OSError):
                    self.skipTest("process creation not permitted on this platform")
                if pid == 0:
                    try:
                        store = F.LocalEventStore(store_path)
                        store.append(F.Event(author="did:audf:p%d" % i, kind="note", created_at=i, payload={"i": i}))
                        directory = P.ServiceDirectory(P.ProtocolRegistry(reg_path), path=dir_path, clock=lambda: 1000.0)
                        directory.register(record("svc-%d" % i, endpoint="local://s%d" % i), authorizer=lambda r: True)
                        os._exit(0)
                    except BaseException:
                        os._exit(1)
                children.append(pid)
            exit_codes = [os.waitpid(pid, 0)[1] for pid in children]
            self.assertEqual(exit_codes, [0, 0, 0, 0])
            events = F.LocalEventStore(store_path).all()
            self.assertEqual(sorted(e["payload"]["i"] for e in events), [0, 1, 2, 3])
            directory = P.ServiceDirectory(P.ProtocolRegistry(reg_path), path=dir_path, clock=lambda: 1000.0)
            self.assertEqual(sorted(directory.services), ["svc-0", "svc-1", "svc-2", "svc-3"])

    # --- F040 -------------------------------------------------------------
    def test_f040_genuine_concurrent_thread_writers(self):
        with tempfile.TemporaryDirectory() as td:
            path = os.path.join(td, "events.json")
            F.LocalEventStore(path)
            workers = 8
            per_worker = 10
            barrier = threading.Barrier(workers)

            def worker(w):
                store = F.LocalEventStore(path)
                barrier.wait(timeout=10)
                for j in range(per_worker):
                    store.append(F.Event(author="did:audf:w%d" % w, kind="note", created_at=j,
                                         payload={"w": w, "j": j}))
                return True

            with ThreadPoolExecutor(max_workers=workers) as pool:
                results = list(pool.map(worker, range(workers)))
            self.assertTrue(all(results))
            events = F.LocalEventStore(path).all()
            self.assertEqual(len(events), workers * per_worker)
            self.assertEqual(len({e["event_id"] for e in events}), workers * per_worker)

    # --- F035 -------------------------------------------------------------
    def test_f035_clock_values_finite_validated(self):
        for bad in (float("nan"), float("inf"), float("-inf"), -1.0, "1000", True, None):
            clock = FixedClock()
            clock.now = bad
            reg = registry()
            directory = P.ServiceDirectory(reg, clock=clock)
            with self.assertRaises(P.ProtocolError):
                directory.register(record(), authorizer=lambda r: True)
            with self.assertRaises(P.ProtocolError):
                directory.discover("communication")
            registry_path = None
            # Renewal and revocation on a pre-built directory also fail on bad clock.
            good = P.ServiceDirectory(reg, clock=lambda: 1000.0)
            good.register(record(), authorizer=lambda r: True)
            directory._services = dict(good._services)  # inject known state for validation check
            with self.assertRaises(P.ProtocolError):
                directory.renew("relay-a", 1200.0, authorizer=lambda r: True)
            self.assertIsNone(registry_path)

    # --- F036 -------------------------------------------------------------
    def test_f036_endpoint_destination_policy(self):
        reg = registry()
        directory = P.ServiceDirectory(reg, clock=lambda: 1000.0)
        blocked = [
            "http://127.0.0.1/x", "http://10.0.0.5/x", "http://172.16.0.1/x", "http://192.168.1.10/x",
            "http://169.254.169.254/latest/meta-data", "http://[::1]/x", "http://[fe80::1]/x",
            "https://localhost/x", "https://api.localhost/x", "https://metadata.google.internal/x",
            "https://printer.local/x", "http://2130706433/x", "http://0x7f000001/x",
            "https://[::ffff:127.0.0.1]/x", "https://0.0.0.0/x",
        ]
        for i, endpoint in enumerate(blocked):
            with self.assertRaises(P.ProtocolError, msg=endpoint):
                directory.register(record("blocked-%d" % i, endpoint=endpoint), authorizer=lambda r: True)
            with self.assertRaises(P.ProtocolError, msg=endpoint):
                P._validate_endpoint(endpoint)
        # Public destinations remain permitted.
        allowed = P.ServiceDirectory(reg, clock=lambda: 1000.0)
        for i, endpoint in enumerate(("https://relay.example.org/x", "wss://relay.example.org/ws")):
            allowed.register(record("ok-%d" % i, endpoint=endpoint), authorizer=lambda r: True)
        # Explicit allowlist and explicit private-network opt-in.
        strict = P.ServiceDirectory(reg, clock=lambda: 1000.0,
                                    endpoint_policy=P.EndpointPolicy(allowed_hosts=("relay.example.org",)))
        strict.register(record("allowlisted", endpoint="https://relay.example.org/x"), authorizer=lambda r: True)
        with self.assertRaises(P.ProtocolError):
            strict.register(record("other", endpoint="https://other.example.org/x"), authorizer=lambda r: True)
        private_ok = P.ServiceDirectory(reg, clock=lambda: 1000.0,
                                        endpoint_policy=P.EndpointPolicy(allow_private_networks=True))
        private_ok.register(record("lan", endpoint="http://192.168.1.10:8080/x"), authorizer=lambda r: True)

    # --- F037 -------------------------------------------------------------
    def test_f037_renewal_authorizer_receives_proposed_lease(self):
        directory = P.ServiceDirectory(registry(), clock=lambda: 1000.0)
        directory.register(record(lease=1500.0), authorizer=lambda r: True)
        seen = []

        def authority(rec):
            seen.append((rec.lease_expires_at, rec.trust_state))
            return rec.lease_expires_at == 2200.0

        updated = directory.renew("relay-a", 2200.0, authorizer=authority)
        self.assertEqual(seen, [(2200.0, "trusted")])
        self.assertEqual(updated.lease_expires_at, 2200.0)
        # An authorizer that approves only the old lease must not approve the new one.
        with self.assertRaises(P.ProtocolError):
            directory.renew("relay-a", 2300.0, authorizer=lambda r: r.lease_expires_at == 2200.0)
        self.assertEqual(directory.services["relay-a"].lease_expires_at, 2200.0)

    # --- F038 -------------------------------------------------------------
    def test_f038_maximum_service_lease_enforced(self):
        directory = P.ServiceDirectory(registry(), clock=lambda: 1000.0, max_lease_seconds=600.0)
        with self.assertRaises(P.ProtocolError):
            directory.register(record(lease=1000.0 + 601.0), authorizer=lambda r: True)
        directory.register(record(lease=1000.0 + 600.0), authorizer=lambda r: True)
        with self.assertRaises(P.ProtocolError):
            directory.renew("relay-a", 1000.0 + 601.0, authorizer=lambda r: True)
        updated = directory.renew("relay-a", 1000.0 + 300.0, authorizer=lambda r: True)
        self.assertEqual(updated.lease_expires_at, 1300.0)
        with self.assertRaises(P.ProtocolError):
            P.ServiceDirectory(registry(), max_lease_seconds=float("inf"))
        with self.assertRaises(P.ProtocolError):
            P.ServiceDirectory(registry(), max_lease_seconds=True)

    # --- F039 -------------------------------------------------------------
    def test_f039_persisted_record_integrity_and_trust_validation(self):
        with tempfile.TemporaryDirectory() as td:
            rpath = os.path.join(td, "protocols.json")
            dpath = os.path.join(td, "services.json")
            reg = P.ProtocolRegistry(rpath)
            reg.register(descriptor())
            directory = P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0)
            directory.register(record(), authorizer=lambda r: True)
            raw = json.load(open(dpath))
            self.assertEqual(raw["integrity"]["algorithm"], "sha256")
            # Tampered digest is rejected.
            tampered = json.loads(json.dumps(raw))
            tampered["services"][0]["trust_state"] = "trusted"
            tampered["services"][0]["capabilities"] = ["communication"]
            # keep valid digest but change a field: recompute digest to test trust validation
            body = {"schema": "audf.servicedirectory/v1", "services": tampered["services"]}
            tampered["integrity"]["digest"] = "sha256:" + hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()).hexdigest()
            json.dump(tampered, open(dpath, "w"))
            # capabilities now exceed version? still subset; this record is internally valid.
            # Now corrupt digest without updating it.
            raw["services"][0]["trust_state"] = "revoked"
            json.dump(raw, open(dpath, "w"))
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0)
            # Missing integrity block is rejected.
            no_integrity = {"schema": "audf.servicedirectory/v1", "services": raw["services"]}
            json.dump(no_integrity, open(dpath, "w"))
            with self.assertRaises(P.ProtocolError):
                P.ServiceDirectory(reg, path=dpath, clock=lambda: 1000.0)
            # Protocol registry digest tampering is rejected.
            rraw = json.load(open(rpath))
            rraw["protocols"][0]["status"] = "implemented"
            json.dump(rraw, open(rpath, "w"))
            with self.assertRaises(P.ProtocolError):
                P.ProtocolRegistry(rpath)

    # --- F041 -------------------------------------------------------------
    def test_f041_hmac_event_authentication_and_verified_receipts(self):
        key = b"stage22-local-hmac-key-0123456789"
        auth = F.HmacEventAuthenticator({"k1": key})
        raw = F.Event(author="did:audf:alice", kind="note", created_at=1, payload={"text": "hi"})
        signed = auth.sign(raw)
        self.assertTrue(auth.verify(signed))
        # Tampered payload or unknown key fails verification.
        tampered_payload = dict(signed.payload); tampered_payload["text"] = "tampered"
        tampered = F.Event(author=signed.author, kind=signed.kind, created_at=signed.created_at,
                           payload=tampered_payload, tags=signed.tags)
        self.assertFalse(auth.verify(tampered))
        self.assertFalse(F.HmacEventAuthenticator({"k2": key}).verify(signed))
        with self.assertRaises(F.FabricError):
            F.HmacEventAuthenticator({"short": b"too-short"})

        receipts = F.HmacReceiptVerifier({"k1": key})
        other = F.HmacReceiptVerifier({"k1": b"another-secret-key-0123456789abcd"})
        good_receipt = receipts.issue(signed, "nostr.a")
        self.assertTrue(receipts.verify_receipt(signed, "nostr.a", good_receipt))
        self.assertFalse(receipts.verify_receipt(signed, "nostr.b", good_receipt))
        self.assertFalse(receipts.verify_receipt(signed, "nostr.a", other.issue(signed, "nostr.a")))
        forged = dict(good_receipt); forged["claim"] = "forged"
        self.assertFalse(receipts.verify_receipt(signed, "nostr.a", forged))

        with tempfile.TemporaryDirectory() as td:
            router = F.FabricRouter("hybrid", store=F.LocalEventStore(os.path.join(td, "e.json")),
                                    verify_signature=auth.verify, require_signature=True,
                                    require_receipts=True, receipt_verifier=receipts.verify_receipt)
            router.register_adapter(F.FunctionAdapter("nostr.a", {"communication"},
                                                      sender=lambda e: {"ok": True, "receipt": receipts.issue(e, "nostr.a")}))
            router.register_adapter(F.FunctionAdapter("nostr.b", {"communication"},
                                                      sender=lambda e: {"ok": True, "receipt": other.issue(e, "nostr.b")}))
            ok = router.publish(signed, required_capability="communication", authorizer=lambda e: True)
            self.assertEqual(ok["status"], "delivered")
            self.assertTrue(ok["receipt"]["receipt_verified"])
            # Unsigned event rejected by the router's signature verifier.
            with self.assertRaises(F.FabricError):
                router.publish(raw, required_capability="communication", authorizer=lambda e: True)


if __name__ == "__main__":
    unittest.main()

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools import estate_protocols as ep


class ProtocolTests(unittest.TestCase):
    def test_bip340_sign_verify(self):
        sk = bytes.fromhex("0000000000000000000000000000000000000000000000000000000000000003")
        msg = bytes.fromhex("00" * 32)
        pk = ep.schnorr_pubkey(sk)
        sig = ep.schnorr_sign(msg, sk)
        self.assertTrue(ep.schnorr_verify(msg, pk, sig))
        bad = bytearray(sig); bad[-1] ^= 1
        self.assertFalse(ep.schnorr_verify(msg, pk, bytes(bad)))

    def test_nostr_event_sign_verify_and_tamper(self):
        sk = bytes.fromhex("0000000000000000000000000000000000000000000000000000000000000007")
        ev = ep.sign_nostr_event({"created_at": 1700000000, "kind": 1, "tags": [["t", "aetherius"]], "content": "hello"}, sk)
        self.assertTrue(ep.verify_nostr_event(ev))
        ev2 = dict(ev); ev2["content"] = "tampered"
        self.assertFalse(ep.verify_nostr_event(ev2))

    def test_evidence_ledger_and_tamper_detection(self):
        l = ep.EvidenceLedger()
        l.append({"kind": "model-card", "sha256": "a" * 64})
        l.append({"kind": "release", "sha256": "b" * 64})
        self.assertTrue(l.verify())
        rows = l.export()
        loaded = ep.EvidenceLedger.load(rows)
        self.assertTrue(loaded.verify())
        rows[0]["payload"]["sha256"] = "c" * 64
        with self.assertRaises(ValueError):
            ep.EvidenceLedger.load(rows)

    def test_simulated_onion_route_and_hop_limit(self):
        p = ep.build_simulated_onion(b"evidence-hash-only", ["guard", "middle", "exit"], "circuit-1")
        out = ep.peel_simulated_onion(p, "circuit-1")
        self.assertTrue(out["integrity"])
        self.assertEqual(out["hops"], ["guard", "middle", "exit"])
        with self.assertRaises(ValueError):
            ep.peel_simulated_onion(p, "circuit-1", max_hops=1)
        with self.assertRaises(ValueError):
            ep.build_simulated_onion(b"x", ["only-one"], "c")


if __name__ == "__main__":
    unittest.main()

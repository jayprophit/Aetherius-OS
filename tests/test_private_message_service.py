import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.private_message_service import PrivateMessageService, MessageError
from tools.private_nostr_envelope import encrypt, decrypt

KEYS = {"alice": 3, "bob": 7, "eve": 11}
def enc(sender, recipient, pt):
    return encrypt(KEYS[sender], KEYS[recipient], pt, b"0123456789ab")
def dec(sender, recipient, ct):
    return decrypt(KEYS[recipient], KEYS[sender], ct)


class PrivateMessageTests(unittest.TestCase):
    def make(self):
        return PrivateMessageService(enc, dec, clock=lambda: 100)

    def test_roundtrip_only_ciphertext_stored(self):
        svc = self.make()
        env = svc.send("alice", "bob", "secret plans")
        self.assertNotIn("secret plans", env.ciphertext)
        self.assertEqual(env.status, "queued")
        self.assertEqual(svc.inbox("bob"), [])
        svc.relay_deliver(env.id)
        self.assertEqual([e.id for e in svc.inbox("bob")], [env.id])
        self.assertEqual(svc.read("bob", env.id), "secret plans")
        self.assertTrue(svc.envelopes[env.id].read)

    def test_not_delivered_and_wrong_recipient(self):
        svc = self.make()
        env = svc.send("alice", "bob", "hello")
        with self.assertRaises(MessageError):
            svc.read("bob", env.id)
        svc.relay_deliver(env.id)
        with self.assertRaises(PermissionError):
            svc.read("eve", env.id)
        self.assertEqual(svc.read("bob", env.id), "hello")

    def test_validation_and_delivery_idempotent(self):
        svc = self.make()
        with self.assertRaises(MessageError):
            svc.send("alice", "alice", "self")
        with self.assertRaises(MessageError):
            svc.send("alice", "bob", " ")
        e = svc.send("alice", "bob", "x")
        self.assertEqual(svc.relay_deliver(e.id).status, "delivered")
        self.assertEqual(svc.relay_deliver(e.id).status, "delivered")
        self.assertFalse(svc.live)
        self.assertTrue(svc.SIMULATION_ONLY)

    def test_thread_pending_and_delete(self):
        svc = self.make()
        e1 = svc.send("alice", "bob", "one"); e2 = svc.send("bob", "alice", "two")
        svc.relay_deliver(e1.id); svc.relay_deliver(e2.id)
        pending = svc.thread("alice", "bob")
        self.assertEqual([x["id"] for x in pending], [e2.id])
        svc.delete_envelope("alice", e1.id)
        with self.assertRaises(MessageError):
            svc.read("bob", e1.id)
        with self.assertRaises(PermissionError):
            svc.delete_envelope("eve", e2.id)

    def test_cipher_must_not_leak_or_return_plaintext(self):
        bad = PrivateMessageService(lambda s, r, p: p.decode(), dec)
        with self.assertRaises(MessageError):
            bad.send("alice", "bob", "leaked")


if __name__ == "__main__":
    unittest.main()

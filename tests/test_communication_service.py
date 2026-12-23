import sys, unittest, json, base64, copy
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.communication_service import CommunicationHub, SecureCommClient, TransportManager, CommunicationError, TransportError
from tools.private_nostr_envelope import public_key, encrypt_to_public, decrypt_from_public

KEYS = {"alice": 3, "bob": 7, "carol": 11, "dave": 13, "outsider": 17}


class PublicKeyCryptoTests(unittest.TestCase):
    def test_public_key_encryption_and_tamper_wrong_key(self):
        a_pub = public_key(KEYS["alice"]); b_pub = public_key(KEYS["bob"]); c_pub = public_key(KEYS["carol"])
        env = encrypt_to_public(KEYS["alice"], b_pub, b"end to end secret")
        self.assertEqual(decrypt_from_public(KEYS["bob"], a_pub, env), b"end to end secret")
        with self.assertRaises(ValueError):
            decrypt_from_public(KEYS["carol"], a_pub, env)
        raw = bytearray(base64.b64decode(env))
        raw[-1] ^= 1
        with self.assertRaises(ValueError):
            decrypt_from_public(KEYS["bob"], a_pub, base64.b64encode(bytes(raw)).decode())


class CommunicationServiceTests(unittest.TestCase):
    def make(self):
        hub = CommunicationHub()
        clients = {name: SecureCommClient(name, key, hub) for name, key in KEYS.items()}
        return hub, clients

    def test_transport_priority_fallback_and_no_live_network(self):
        hub, clients = self.make()
        endpoint = hub.transports.select(b"x")
        self.assertEqual(endpoint.kind, "wifi")
        r = clients["alice"].send_text("bob", "hello via wifi")
        self.assertEqual(r["transport"], "wifi")
        hub.transports.set_available("wifi", False)
        self.assertEqual(hub.transports.select(b"x").kind, "internet_relay")
        for k in ("internet_relay", "cellular", "bluetooth", "mesh"):
            hub.transports.set_available(k, False)
        self.assertEqual(hub.transports.select(b"x").kind, "satellite")
        self.assertFalse(r["live"])
        self.assertTrue(hub.SIMULATION_ONLY)

    def test_offline_queue_then_satellite_flush(self):
        hub, clients = self.make()
        for ep in hub.transports.endpoints.values():
            ep.available = False
        res = clients["alice"].send_text("bob", "waiting for satellite")
        self.assertEqual(res["status"], "queued_offline")
        self.assertEqual(clients["bob"].receive(), [])
        hub.transports.set_available("satellite", True)
        flushed = hub.flush_offline()
        self.assertEqual(flushed, {"delivered": 1, "remaining": 0})
        msgs = clients["bob"].receive()
        self.assertEqual(len(msgs), 1)
        self.assertEqual(msgs[0]["payload"]["text"], "waiting for satellite")
        self.assertEqual(msgs[0]["kind"], "message")

    def test_messages_and_attachments_ciphertext_only(self):
        hub, clients = self.make()
        clients["alice"].send_text("bob", "plaintext-marker-123")
        clients["alice"].send_attachment("bob", "report.bin", b"\x00\x01secret-bytes\xff")
        self.assertEqual(len(hub.inboxes["bob"]), 2)
        wire = json.dumps(hub.inboxes["bob"], sort_keys=True)
        self.assertNotIn("plaintext-marker-123", wire)
        self.assertNotIn("secret-bytes", wire)
        msgs = clients["bob"].receive()
        self.assertEqual(msgs[0]["payload"]["text"], "plaintext-marker-123")
        self.assertEqual(msgs[1]["payload"]["filename"], "report.bin")
        self.assertEqual(base64.b64decode(msgs[1]["payload"]["data_b64"]), b"\x00\x01secret-bytes\xff")
        with self.assertRaises(CommunicationError):
            clients["alice"].send_attachment("bob", "huge.bin", b"x" * 25000)
        with self.assertRaises(CommunicationError):
            clients["alice"].send_text("unknown", "hi")

    def test_group_encrypted_per_recipient(self):
        hub, clients = self.make()
        clients["alice"].create_group("g1", "Ops", ["bob", "carol"])
        receipts = clients["alice"].send_group_text("g1", "group-secret-xyz")
        self.assertEqual(len(receipts), 2)
        self.assertEqual(len(hub.inboxes["bob"]), 1)
        self.assertEqual(len(hub.inboxes["carol"]), 1)
        # Each recipient gets its own envelope/ciphertext.
        self.assertNotEqual(hub.inboxes["bob"][0]["ciphertext"], hub.inboxes["carol"][0]["ciphertext"])
        self.assertNotIn("group-secret-xyz", json.dumps(hub.inboxes, sort_keys=True))
        b = clients["bob"].receive()[0]
        c = clients["carol"].receive()[0]
        self.assertEqual(b["payload"]["text"], "group-secret-xyz")
        self.assertEqual(c["payload"]["text"], "group-secret-xyz")
        with self.assertRaises(PermissionError):
            clients["outsider"].send_group_text("g1", "intrude")
        self.assertEqual(clients["dave"].receive(), [])
        with self.assertRaises(CommunicationError):
            clients["alice"].send_group_text("missing", "hi")

    def test_call_signalling_media_and_end(self):
        hub, clients = self.make()
        call_id = clients["alice"].start_call("bob", "video")
        offer = clients["bob"].receive()[0]
        self.assertEqual(offer["payload"]["type"], "call_offer")
        self.assertEqual(hub.calls[call_id].media, "video")
        clients["bob"].answer_call("alice", call_id)
        ans = clients["alice"].receive()[0]
        self.assertEqual(ans["payload"]["type"], "call_answer")
        self.assertEqual(hub.calls[call_id].state, "connected")
        clients["alice"].send_media_frame(call_id, b"frame-one-secret", 1)
        clients["alice"].send_media_frame(call_id, b"frame-two-secret", 2)
        wire = json.dumps(hub.inboxes["bob"], sort_keys=True)
        self.assertNotIn("frame-one-secret", wire)
        self.assertNotIn("frame-two-secret", wire)
        frames = clients["bob"].receive()
        self.assertEqual([base64.b64decode(f["payload"]["data_b64"]) for f in frames], [b"frame-one-secret", b"frame-two-secret"])
        with self.assertRaises(CommunicationError):
            clients["alice"].send_media_frame(call_id, b"dup", 2)
        clients["bob"].end_call(call_id)
        self.assertEqual(hub.calls[call_id].state, "ended")
        clients["alice"].receive()
        with self.assertRaises(CommunicationError):
            clients["alice"].send_media_frame(call_id, b"after-end", 3)

    def test_call_access_control_and_tampered_media_rejected(self):
        hub, clients = self.make()
        call_id = clients["alice"].start_call("bob", "audio")
        clients["bob"].receive()
        with self.assertRaises(PermissionError):
            clients["outsider"].answer_call("alice", call_id)
        with self.assertRaises(PermissionError):
            clients["outsider"].send_media_frame(call_id, b"x", 1)
        clients["bob"].answer_call("alice", call_id)
        clients["alice"].receive()
        clients["alice"].send_media_frame(call_id, b"secret-frame", 1)
        env = hub.inboxes["bob"][0]
        tampered = copy.deepcopy(env)
        raw = bytearray(base64.b64decode(tampered["ciphertext"])); raw[-1] ^= 1
        tampered["ciphertext"] = base64.b64encode(bytes(raw)).decode()
        hub.inboxes["bob"][0] = tampered
        with self.assertRaises(ValueError):
            clients["bob"].receive()
        with self.assertRaises(CommunicationError):
            clients["alice"].start_call("alice", "audio")

    def test_sequence_and_validation(self):
        hub, clients = self.make()
        call_id = clients["alice"].start_call("bob", "audio")
        clients["bob"].receive()
        with self.assertRaises(CommunicationError):
            clients["alice"].send_media_frame(call_id, b"early", 1)  # not connected
        clients["bob"].answer_call("alice", call_id)
        clients["alice"].receive()
        with self.assertRaises(CommunicationError):
            clients["alice"].send_text("bob", "   ")
        with self.assertRaises(CommunicationError):
            clients["alice"].start_call("bob", "hologram")
        with self.assertRaises(PermissionError):
            clients["outsider"].end_call(call_id)


if __name__ == "__main__":
    unittest.main()

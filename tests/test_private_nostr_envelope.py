import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.private_nostr_envelope import encrypt, decrypt, encrypt_json, decrypt_json, NIP44_COMPATIBLE


class PrivateEnvelopeTests(unittest.TestCase):
    def test_roundtrip_with_deterministic_nonce(self):
        a, b = 3, 7
        nonce = bytes(range(12))
        env = encrypt(a, b, b"private hello", nonce)
        self.assertEqual(decrypt(b, a, env), b"private hello")
        self.assertFalse(NIP44_COMPATIBLE)

    def test_json_roundtrip_and_tamper_rejected(self):
        env = encrypt_json(11, 13, {"note": "secret", "count": 2}, bytes(12))
        self.assertEqual(decrypt_json(13, 11, env), {"note": "secret", "count": 2})
        raw = bytearray(__import__("base64").b64decode(env))
        raw[-1] ^= 1
        bad = __import__("base64").b64encode(bytes(raw)).decode()
        with self.assertRaises(ValueError):
            decrypt(13, 11, bad)

    def test_wrong_key_fails_authentication(self):
        env = encrypt(3, 7, b"hello", bytes(12))
        with self.assertRaises(ValueError):
            decrypt(7, 5, env)

    def test_nonce_changes_ciphertext(self):
        e1 = encrypt(3, 7, b"same", bytes(12))
        e2 = encrypt(3, 7, b"same", bytes([1] * 12))
        self.assertNotEqual(e1, e2)
        self.assertEqual(decrypt(7, 3, e2), b"same")


if __name__ == "__main__":
    unittest.main()

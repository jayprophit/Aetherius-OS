import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import audf_protocols as P  # noqa: E402


class TestAudfProtocols(unittest.TestCase):
    def setUp(self):
        self.reg = P.ProtocolRegistry()
        self.reg.register(P.ProtocolDescriptor("nostr", ("1.0.0", "1.1.0"), ("communication", "relay"), "adapter_interface_only"))
        self.reg.register(P.ProtocolDescriptor("matrix", ("1.0.0",), ("communication",), "adapter_interface_only"))

    def test_protocol_negotiation_selects_highest_common_version_and_capabilities(self):
        remote = P.ProtocolDescriptor("nostr", ("1.0.0", "1.1.0"), ("communication", "relay", "search"))
        out = P.negotiate_protocol(self.reg, "nostr", ["1.0.0", "1.1.0"], remote)
        self.assertEqual(out["version"], "1.1.0")
        self.assertEqual(out["capabilities"], ["communication", "relay"])
        with self.assertRaises(P.ProtocolError):
            P.negotiate_protocol(self.reg, "nostr", ["1.0.0"], P.ProtocolDescriptor("nostr", ("2.0.0",), ("communication",)))
        with self.assertRaises(P.ProtocolError):
            P.negotiate_protocol(self.reg, "nostr", ["1.0.0"], P.ProtocolDescriptor("matrix", ("1.0.0",), ("communication",)))

    def test_service_discovery_respects_trust_protocol_capability_and_revocation(self):
        d = P.ServiceDirectory(self.reg)
        d.register(P.ServiceRecord("relay-a", "nostr", "1.0.0", ("communication", "relay"), "trusted", "Aetherius-OS", "local://a"))
        d.register(P.ServiceRecord("relay-b", "nostr", "1.0.0", ("communication",), "unverified", "Aetherius-OS", "local://b"))
        d.register(P.ServiceRecord("matrix-a", "matrix", "1.0.0", ("communication",), "reviewed", "Aetherius-ONE", "local://m"))
        found = d.discover("communication")
        self.assertEqual([x["service_id"] for x in found], ["matrix-a", "relay-a"])
        self.assertEqual([x["service_id"] for x in d.discover("communication", require_trusted=False)], ["matrix-a", "relay-a", "relay-b"])
        self.assertEqual([x["service_id"] for x in d.discover("relay", protocol_id="nostr")], ["relay-a"])
        d.revoke("relay-a")
        with self.assertRaises(P.ProtocolError):
            d.discover("relay")
        with self.assertRaises(P.ProtocolError):
            d.register(P.ServiceRecord("bad", "nostr", "9.9.9", ("communication",)))

    def test_signed_update_manifest_threshold_unique_valid_signers_and_expiry(self):
        manifest = {"release_id": "AOS-1.0", "version": "1.0.0",
                    "artifact_sha256": "sha256:" + "a" * 64, "threshold": 2,
                    "expires_at": 200,
                    "signatures": [{"signer": "release-key-1", "signature": "s1"},
                                   {"signer": "release-key-1", "signature": "s1"},
                                   {"signer": "release-key-2", "signature": "s2"}]}
        verifiers = {"release-key-1": lambda m, s, sig: sig == "s1",
                     "release-key-2": lambda m, s, sig: sig == "s2"}
        out = P.verify_update_manifest(manifest, verifiers, now=100)
        self.assertEqual(out["verified_signers"], ["release-key-1", "release-key-2"])
        # duplicate signer is not counted twice
        dup = dict(manifest); dup["threshold"] = 3
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(dup, verifiers, now=100)
        badsig = dict(manifest); badsig["signatures"] = [{"signer": "release-key-1", "signature": "wrong"},
                                                         {"signer": "release-key-2", "signature": "s2"}]
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(badsig, verifiers, now=100)
        expired = dict(manifest); expired["expires_at"] = 50
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(expired, verifiers, now=100)
        badhash = dict(manifest); badhash["artifact_sha256"] = "md5:123"
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(badhash, verifiers, now=100)


if __name__ == "__main__":
    unittest.main()

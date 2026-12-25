import hashlib
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import audf_protocols as P  # noqa: E402


def nostr_descriptor(caps_1_0=("communication",), caps_1_1=("communication", "relay")):
    return P.ProtocolDescriptor(
        "nostr", ("1.0.0", "1.1.0"), ("communication", "relay"), "adapter_interface_only",
        capabilities_by_version={"1.0.0": tuple(caps_1_0), "1.1.0": tuple(caps_1_1)})


def digest(data=b"artifact"):
    return "sha256:" + hashlib.sha256(data).hexdigest()


def manifest(**overrides):
    m = {"release_id": "AOS-1.0", "version": "1.0.0", "artifact_sha256": digest(),
         "expires_at": 200,
         "signatures": [{"signer": "release-key-1", "signature": "s1", "key_id": "key-1"},
                        {"signer": "release-key-2", "signature": "s2", "key_id": "key-2"}]}
    m.update(overrides)
    return m


VERIFIERS = {"release-key-1": lambda m, s, sig: sig == "s1",
             "release-key-2": lambda m, s, sig: sig == "s2"}


def policy(**overrides):
    kwargs = dict(threshold=2, allowed_signers=("release-key-1", "release-key-2"), current_version="0.9.0")
    kwargs.update(overrides)
    return P.UpdatePolicy(**kwargs)


class TestAudfProtocols(unittest.TestCase):
    def setUp(self):
        self.reg = P.ProtocolRegistry()
        self.reg.register(nostr_descriptor())
        self.reg.register(P.ProtocolDescriptor("matrix", ("1.0.0",), ("communication",), "adapter_interface_only"))

    def test_protocol_negotiation_selects_highest_common_version_and_version_capabilities(self):
        remote = P.ProtocolDescriptor("nostr", ("1.0.0", "1.1.0"), ("communication", "relay", "search"),
                                      capabilities_by_version={"1.0.0": ("communication",), "1.1.0": ("communication", "relay", "search")})
        out = P.negotiate_protocol(self.reg, "nostr", ["1.0.0", "1.1.0"], remote)
        self.assertEqual(out["version"], "1.1.0")
        self.assertEqual(out["capabilities"], ["communication", "relay"])
        # Version 1.0.0 must not advertise the 1.1.0-only relay capability.
        only_old = P.negotiate_protocol(self.reg, "nostr", ["1.0.0"],
                                        P.ProtocolDescriptor("nostr", ("1.0.0",), ("communication", "relay"),
                                                             capabilities_by_version={"1.0.0": ("communication", "relay")}))
        self.assertEqual(only_old["capabilities"], ["communication"])
        with self.assertRaises(P.ProtocolError):
            P.negotiate_protocol(self.reg, "nostr", ["1.0.0"], P.ProtocolDescriptor("nostr", ("2.0.0",), ("communication",)))
        with self.assertRaises(P.ProtocolError):
            P.negotiate_protocol(self.reg, "nostr", ["1.0.0"], P.ProtocolDescriptor("matrix", ("1.0.0",), ("communication",)))
        with self.assertRaises(P.ProtocolError):
            P.ProtocolDescriptor("nostr", ("01.0.0",), ("communication",))  # noncanonical semver

    def test_service_discovery_requires_authenticated_registration_leases_and_revocation(self):
        now = [1000.0]
        d = P.ServiceDirectory(self.reg, clock=lambda: now[0])
        recorder = []

        def authority(rec):
            recorder.append(rec.service_id)
            return True

        d.register(P.ServiceRecord("relay-a", "nostr", "1.1.0", ("communication", "relay"), "trusted", "Aetherius-OS", "local://a", 1500.0),
                   authorizer=authority)
        d.register(P.ServiceRecord("relay-b", "nostr", "1.0.0", ("communication",), "unverified", "Aetherius-OS", "local://b", 1500.0),
                   authorizer=authority)
        d.register(P.ServiceRecord("matrix-a", "matrix", "1.0.0", ("communication",), "reviewed", "Aetherius-ONE", "local://m", 1500.0),
                   authorizer=authority)
        found = d.discover("communication")
        self.assertEqual([x["service_id"] for x in found], ["matrix-a", "relay-a"])
        self.assertEqual([x["service_id"] for x in d.discover("communication", require_trusted=False)],
                         ["matrix-a", "relay-a", "relay-b"])
        self.assertEqual([x["service_id"] for x in d.discover("relay", protocol_id="nostr")], ["relay-a"])
        # Registration without an authorizer is refused, as is denial.
        with self.assertRaises(P.ProtocolError):
            d.register(P.ServiceRecord("relay-c", "nostr", "1.0.0", ("communication",), "trusted", None, "local://c", 1500.0),
                       authorizer=None)
        with self.assertRaises(P.ProtocolError):
            d.register(P.ServiceRecord("relay-d", "nostr", "1.0.0", ("communication",), "trusted", None, "local://d", 1500.0),
                       authorizer=lambda rec: False)
        # A record cannot register without a lease, and expired leases are not discovered.
        with self.assertRaises(P.ProtocolError):
            d.register(P.ServiceRecord("relay-e", "nostr", "1.0.0", ("communication",), "trusted", None, "local://e"),
                       authorizer=authority)
        now[0] = 1600.0
        with self.assertRaises(P.ProtocolError):
            d.discover("communication")
        # Renewal and revocation are authenticated; revocation takes effect immediately.
        now[0] = 1000.0
        d.renew("relay-a", 2000.0, authorizer=lambda rec: True)
        with self.assertRaises(P.ProtocolError):
            d.renew("relay-a", 3000.0, authorizer=lambda rec: False)
        d.revoke("relay-a", authorizer=lambda rec: True)
        self.assertEqual([x["service_id"] for x in d.discover("communication")], ["matrix-a"])
        with self.assertRaises(P.ProtocolError):
            d.revoke("relay-a", authorizer=lambda rec: False)

    def test_endpoint_and_capability_validation(self):
        d = P.ServiceDirectory(self.reg, clock=lambda: 1000.0)
        for bad in ("javascript:alert(1)", "https://" + "user" + ":" + "pass" + "@evil.example/x", "file:///etc/passwd", "x" * 5000, "local://a b"):
            with self.assertRaises(P.ProtocolError):
                d.register(P.ServiceRecord("bad-" + str(abs(hash(bad)) % 100000), "nostr", "1.0.0", ("communication",), "trusted", None, bad, 2000.0),
                           authorizer=lambda rec: True)
        with self.assertRaises(P.ProtocolError):
            d.register(P.ServiceRecord("bad-cap", "nostr", "1.0.0", ("relay",), "trusted", None, "local://x", 2000.0),
                       authorizer=lambda rec: True)  # relay not available at version 1.0.0
        with self.assertRaises(P.ProtocolError):
            d.register(P.ServiceRecord("bad-ver", "nostr", "9.9.9", ("communication",), "trusted", None, "local://x", 2000.0),
                       authorizer=lambda rec: True)

    def test_signed_update_manifest_trusted_policy_threshold_expiry_rollback_and_digest(self):
        out = P.verify_update_manifest(manifest(), VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        self.assertEqual(out["verified_signers"], ["release-key-1", "release-key-2"])
        self.assertTrue(out["artifact_digest_verified"])
        self.assertEqual(out["threshold"], 2)

        # Manifest cannot supply or lower its own threshold (AUDF-F001).
        lowered = manifest(threshold=1)
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(lowered, VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        trusted_lower = P.verify_update_manifest(manifest(), VERIFIERS, policy(threshold=1, allowed_signers=("release-key-1", "release-key-2")),
                                                 now=100, artifact_bytes=b"artifact")
        self.assertEqual(trusted_lower["threshold"], 1)
        with self.assertRaises(P.ProtocolError):
            P.UpdatePolicy(threshold=3, allowed_signers=("release-key-1",))
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(), VERIFIERS, policy(threshold=3, allowed_signers=("a", "b", "c")), now=100, artifact_bytes=b"artifact")

        # Disallowed signers never count; duplicate key identities cannot satisfy a threshold.
        disallowed = manifest(signatures=[{"signer": "rogue", "signature": "s1", "key_id": "key-1"},
                                          {"signer": "release-key-2", "signature": "s2", "key_id": "key-2"}])
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(disallowed, VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        same_key = manifest(signatures=[{"signer": "release-key-1", "signature": "s1", "key_id": "shared-key"},
                                        {"signer": "release-key-2", "signature": "s2", "key_id": "shared-key"}])
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(same_key, VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        badsig = manifest(signatures=[{"signer": "release-key-1", "signature": "wrong", "key_id": "key-1"},
                                      {"signer": "release-key-2", "signature": "s2", "key_id": "key-2"}])
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(badsig, VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")

        # Expiry is mandatory, must be finite and within the trusted lifetime, and must not be past.
        missing = manifest(); missing.pop("expires_at")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(missing, VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        for bad_expiry in (float("nan"), float("inf"), float("-inf"), True, "200"):
            with self.assertRaises(P.ProtocolError):
                P.verify_update_manifest(manifest(expires_at=bad_expiry), VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(expires_at=50), VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(expires_at=10 ** 9), VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")

        # Rollback and downgrade protection.
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(version="0.9.0"), VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(version="0.5.0"), VERIFIERS, policy(minimum_version="0.8.0"), now=100, artifact_bytes=b"artifact")

        # Artifact bytes are verified against the declared digest.
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(), VERIFIERS, policy(), now=100, artifact_bytes=b"tampered")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(manifest(), VERIFIERS, policy(), now=100)  # bytes required by policy
        badhash = manifest(artifact_sha256="md5:123")
        with self.assertRaises(P.ProtocolError):
            P.verify_update_manifest(badhash, VERIFIERS, policy(), now=100, artifact_bytes=b"artifact")

    def test_registries_are_durable_across_reopen(self):
        with tempfile.TemporaryDirectory() as td:
            rpath = os.path.join(td, "protocols.json")
            dpath = os.path.join(td, "services.json")
            reg = P.ProtocolRegistry(rpath)
            reg.register(nostr_descriptor())
            now = [1000.0]
            directory = P.ServiceDirectory(reg, path=dpath, clock=lambda: now[0])
            directory.register(P.ServiceRecord("relay-a", "nostr", "1.1.0", ("communication", "relay"), "trusted", None, "local://a", 2000.0),
                               authorizer=lambda rec: True)
            reg2 = P.ProtocolRegistry(rpath)
            self.assertEqual(reg2.get("nostr").versions, ("1.0.0", "1.1.0"))
            directory2 = P.ServiceDirectory(reg2, path=dpath, clock=lambda: now[0])
            self.assertEqual(directory2.services["relay-a"].trust_state, "trusted")
            self.assertEqual([x["service_id"] for x in directory2.discover("relay")], ["relay-a"])
            directory2.revoke("relay-a", authorizer=lambda rec: True)
            directory3 = P.ServiceDirectory(reg2, path=dpath, clock=lambda: now[0])
            self.assertEqual(directory3.services["relay-a"].trust_state, "revoked")


if __name__ == "__main__":
    unittest.main()

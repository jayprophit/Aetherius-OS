import sys, unittest, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.mesh_network import MeshNetwork, MeshError
from tools.private_nostr_envelope import public_key, encrypt_to_public, decrypt_from_public


class MeshNetworkTests(unittest.TestCase):
    def line(self):
        net = MeshNetwork()
        for n in "ABCD":
            net.add_node(n)
        net.add_link("A", "B", 0.9, 10)
        net.add_link("B", "C", 0.9, 10)
        net.add_link("C", "D", 0.9, 10)
        return net

    def test_multihop_opaque_delivery_with_e2e_encryption(self):
        net = self.line()
        secret = b"mesh-e2e-hidden-message"
        env = encrypt_to_public(3, public_key(7), secret)
        res = net.send("A", "D", env.encode(), mtu=64, metric="balanced")
        self.assertTrue(res["delivered"])
        self.assertEqual(res["status"], "delivered")
        self.assertEqual(decrypt_from_public(7, public_key(3), net.nodes["D"].received[res["msg_id"]].decode()), secret)
        wire_audit = json.dumps(net.audit, default=str)
        self.assertNotIn("mesh-e2e-hidden-message", wire_audit)
        self.assertFalse(res["live"])
        self.assertTrue(net.SIMULATION_ONLY)

    def test_shortest_quality_path_and_alternate_route(self):
        net = MeshNetwork()
        for n in "ABCD":
            net.add_node(n)
        net.add_link("A", "B", 0.95, 10)
        net.add_link("B", "D", 0.95, 10)
        net.add_link("A", "C", 0.25, 40)
        net.add_link("C", "D", 0.25, 40)
        self.assertEqual(net.discover_path("A", "D"), ["A", "B", "D"])
        net.set_link_online("B", "D", False)
        self.assertEqual(net.discover_path("A", "D"), ["A", "C", "D"])
        net.set_online("B", False)
        self.assertEqual(net.discover_path("A", "D"), ["A", "C", "D"])
        self.assertIsNone(net.discover_path("A", "B"))

    def test_fragmentation_and_reassembly(self):
        net = self.line()
        payload = bytes((i * 37) % 256 for i in range(1000))
        res = net.send("A", "D", payload, mtu=128, ttl=20)
        self.assertTrue(res["delivered"])
        self.assertEqual(res["fragments"], 8)
        self.assertEqual(net.nodes["D"].received[res["msg_id"]], payload)
        with self.assertRaises(MeshError):
            net.send("A", "D", payload, mtu=0)
        with self.assertRaises(MeshError):
            net.send("A", "A", b"x")

    def test_duplicate_and_ttl_loop_protection(self):
        net = self.line()
        packet = {"msg_id": "m1", "src": "A", "dst": "C", "index": 0, "total": 1, "data": b"opaque", "ttl": 4, "hops": ["A"]}
        first = net.relay("A", packet)
        self.assertEqual(first["status"], "delivered")
        self.assertEqual(net.relay("A", packet)["status"], "duplicate")
        self.assertEqual(net.nodes["C"].received["m1"], b"opaque")
        ttl_pkt = {"msg_id": "m2", "src": "A", "dst": "C", "index": 0, "total": 1, "data": b"opaque", "ttl": 1, "hops": ["A"]}
        self.assertEqual(net.relay("A", ttl_pkt)["status"], "dropped_ttl")

    def test_store_and_forward_offline_destination_then_flush(self):
        net = self.line()
        net.set_online("D", False)
        early = net.send("A", "D", b"store-carry-forward", mtu=10)
        self.assertEqual(early["status"], "stored")
        self.assertGreater(sum(len(n.buffers) for n in net.nodes.values()), 0)
        self.assertNotIn(early["msg_id"], net.nodes["D"].received)
        net.set_online("D", True)
        flushed = net.flush_buffers()
        self.assertGreater(flushed["delivered_fragments"], 0)
        self.assertEqual(flushed["remaining_buffered"], 0)
        self.assertEqual(net.nodes["D"].received[early["msg_id"]], b"store-carry-forward")

    def test_invalid_network_inputs_and_offline_source(self):
        net = MeshNetwork()
        net.add_node("A")
        with self.assertRaises(MeshError):
            net.add_node("A")
        with self.assertRaises(MeshError):
            net.add_link("A", "A")
        with self.assertRaises(MeshError):
            net.send("A", "missing", b"x")
        with self.assertRaises(MeshError):
            net.send("A", "A", b"x")
        net.add_node("B", online=False)
        net.add_link("A", "B", 0.8, 5)
        res = net.send("A", "B", b"later")
        self.assertEqual(res["status"], "stored")
        net.set_online("A", False)
        net.flush_buffers()
        self.assertEqual(net.nodes["B"].received, {})


if __name__ == "__main__":
    unittest.main()

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.cross_chain_consensus_sim import Chain, CrossChainConsensus, ConsensusError


def setup(validators=("v1", "v2", "v3", "v4")):
    a = Chain("chain-a", list(validators)); b = Chain("chain-b", list(validators)); c = Chain("chain-c", list(validators))
    for ch in (a, b, c):
        ch.mine("state-1")
    cc = CrossChainConsensus({"chain-a": a, "chain-b": b, "chain-c": c})
    cc.seed_balance("chain-a", "alice", 1000)
    return cc, a, b, c


class CrossChainTests(unittest.TestCase):
    def test_quorum_attestation_lock_and_confirm(self):
        cc, a, b, c = setup()
        src_block = a.blocks[-1]
        msg = cc.lock_and_attest("chain-a", "chain-b", "alice", "AETH", 250, src_block.hash,
                                 ["v1", "v2", "v3"])
        self.assertEqual(msg.status, "locked")
        self.assertEqual(cc.balance("chain-a", "alice"), 750)
        tgt_block = b.mine("state-2")
        cc.observe_header("chain-b", tgt_block)
        done = cc.attest_target(msg.message_id, tgt_block.height, tgt_block.hash, ["v2", "v3", "v4"])
        self.assertEqual(done.status, "confirmed")
        self.assertEqual(cc.balance("chain-b", "bridge:" + msg.message_id[:12]), 250)
        with self.assertRaises(ConsensusError):
            cc.attest_target(msg.message_id, tgt_block.height, tgt_block.hash, ["v2", "v3", "v4"])

    def test_insufficient_quorum_and_bad_signer_rejected(self):
        cc, a, b, c = setup()
        blk = a.blocks[-1]
        with self.assertRaises(ConsensusError):
            cc.lock_and_attest("chain-a", "chain-b", "alice", "AETH", 10, blk.hash, ["v1", "v2"])
        with self.assertRaises(ConsensusError):
            cc.lock_and_attest("chain-a", "chain-b", "alice", "AETH", 10, blk.hash, ["v1", "v2", "evil"])

    def test_multi_chain_three_way_and_balance_limits(self):
        cc, a, b, c = setup()
        m1 = cc.lock_and_attest("chain-a", "chain-b", "alice", "AETH", 100, a.blocks[-1].hash, ["v1", "v2", "v3"])
        m2 = cc.lock_and_attest("chain-a", "chain-c", "alice", "AETH", 200, a.blocks[-1].hash, ["v2", "v3", "v4"])
        self.assertEqual(cc.balance("chain-a", "alice"), 700)
        with self.assertRaises(ConsensusError):
            cc.lock_and_attest("chain-a", "chain-b", "alice", "AETH", 5000, a.blocks[-1].hash, ["v1", "v2", "v3"])
        bb = b.mine("state-b2"); cb = c.mine("state-c2")
        cc.observe_header("chain-b", bb); cc.observe_header("chain-c", cb)
        self.assertEqual(cc.attest_target(m1.message_id, bb.height, bb.hash, ["v1", "v3", "v4"]).status, "confirmed")
        self.assertEqual(cc.attest_target(m2.message_id, cb.height, cb.hash, ["v1", "v2", "v4"]).status, "confirmed")

    def test_reorg_finality_failure_and_review(self):
        cc, a, b, c = setup()
        a.mine("state-2")
        tgt = b.mine("state-b2")
        cc.observe_header("chain-a", a.blocks[-1]); cc.observe_header("chain-b", tgt)
        msg = cc.lock_and_attest("chain-a", "chain-b", "alice", "AETH", 50, a.blocks[-1].hash, ["v1", "v2", "v3"])
        cc.attest_target(msg.message_id, tgt.height, tgt.hash, ["v1", "v2", "v3"])
        # simulate reorg on target chain; confirmed bridging message is moved to reorg_review
        cc.simulate_reorg("chain-b", 1, "fork-state")
        self.assertEqual(msg.status, "reorg_review")


if __name__ == "__main__":
    unittest.main()

"""SIMULATION ONLY: cross-chain consensus and bridge mechanism prototype.

No real cryptography, validators, assets, wallets, networks or chains are used.
This models quorum attestation, light-client header checks, replay protection,
finality and reorg rejection so the future blockchain design can be tested
before any chain integration (owner-gated; inspired by ordos.io direction).
"""
from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass, field
from typing import Any


class ConsensusError(ValueError):
    pass


def _h(*parts: Any) -> str:
    return hashlib.sha256("|".join(str(p) for p in parts).encode()).hexdigest()


@dataclass
class Block:
    height: int
    state_root: str
    prev_hash: str
    hash: str


@dataclass
class Chain:
    chain_id: str
    validators: list[str]
    blocks: list[Block] = field(default_factory=list)
    balances: dict[str, int] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not self.validators:
            raise ConsensusError("chain needs validators")
        if not self.blocks:
            g = _h("genesis", self.chain_id)
            self.blocks.append(Block(0, g, "0" * 64, _h(self.chain_id, 0, g, "0" * 64)))

    @property
    def quorum(self) -> int:
        return (2 * len(self.validators)) // 3 + 1

    def mine(self, state_root: str, validators_sign: list[str] | None = None) -> Block:
        if not state_root.strip():
            raise ConsensusError("state root required")
        prev = self.blocks[-1]
        height = prev.height + 1
        bh = _h(self.chain_id, height, state_root, prev.hash)
        # deterministic simulated attestation check; signed validator subset must meet quorum
        signers = list(validators_sign if validators_sign is not None else self.validators[:self.quorum])
        if len(set(signers)) < self.quorum or any(v not in self.validators for v in signers):
            raise ConsensusError("block lacks validator quorum")
        block = Block(height, state_root, prev.hash, bh)
        self.blocks.append(block)
        return block

    def block_by_hash(self, bh: str) -> Block:
        for b in self.blocks:
            if b.hash == bh:
                return b
        raise ConsensusError("unknown block")

    def verify_chain(self) -> bool:
        prev = "0" * 64
        for i, b in enumerate(self.blocks):
            if b.height != i or b.prev_hash != prev:
                return False
            if b.hash != _h(self.chain_id, b.height, b.state_root, b.prev_hash):
                return False
            prev = b.hash
        return True


@dataclass
class Message:
    message_id: str
    source_chain: str
    target_chain: str
    source_block: str
    asset: str
    amount: int
    status: str = "locked"


class CrossChainConsensus:
    """Quorum-attested bridge simulation across >=2 chains (supports 3+ chains)."""

    SIMULATION_ONLY = True

    def __init__(self, chains: dict[str, Chain]):
        if len(chains) < 2:
            raise ConsensusError("cross-chain consensus needs at least two chains")
        self.chains = chains
        self.light_headers: dict[str, dict[str, str]] = {cid: {} for cid in chains}
        self.messages: dict[str, Message] = {}
        self.replay: set[str] = set()
        for cid, c in chains.items():
            for b in c.blocks:
                self.light_headers[cid][b.hash] = b.state_root
        self.balances: dict[tuple[str, str], int] = {}
        self.processed_attestations: set[tuple[str, str]] = set()
        self.consensus_log: list[dict[str, Any]] = []

    def seed_balance(self, chain_id: str, account: str, amount: int) -> None:
        if chain_id not in self.chains or amount < 0:
            raise ConsensusError("invalid seed")
        self.balances[(chain_id, account)] = amount

    def balance(self, chain_id: str, account: str) -> int:
        return self.balances.get((chain_id, account), 0)

    def observe_header(self, chain_id: str, block: Block) -> None:
        if chain_id not in self.chains:
            raise ConsensusError("unknown chain")
        self.chains[chain_id].block_by_hash(block.hash)
        self.light_headers[chain_id][block.hash] = block.state_root

    def _attestation_valid(self, chain: Chain, block_hash: str, height: int, signers: list[str]) -> bool:
        if len(set(signers)) < chain.quorum:
            return False
        if any(s not in chain.validators for s in signers):
            return False
        # simulated threshold signature fingerprints bound to chain/block/height/validator
        sigs = {_h(chain.chain_id, block_hash, height, s, "SIM-ATTEST") for s in set(signers)}
        return len(sigs) >= chain.quorum and len(sigs) == len(set(signers))

    def lock_and_attest(self, source: str, target: str, sender: str, asset: str, amount: int,
                        source_block_hash: str, signers: list[str]) -> Message:
        if source not in self.chains or target not in self.chains or source == target:
            raise ConsensusError("invalid source/target chain")
        if amount <= 0:
            raise ConsensusError("amount must be positive")
        src = self.chains[source]
        block = src.block_by_hash(source_block_hash)
        if block.hash not in self.light_headers[source]:
            raise ConsensusError("source header not observed")
        if not self._attestation_valid(src, block.hash, block.height, signers):
            raise ConsensusError("source attestation quorum not met")
        key_src = (source, sender)
        if self.balances.get(key_src, 0) < amount:
            raise ConsensusError("insufficient practice balance")
        self.balances[key_src] -= amount
        mid = _h(source, target, block.hash, sender, asset, amount, len(self.messages) + 1)
        if mid in self.replay:
            raise ConsensusError("replay detected")
        msg = Message(mid, source, target, block.hash, asset, amount)
        self.messages[mid] = msg
        self.consensus_log.append({"event": "locked", "message": mid, "source": source, "target": target,
                                   "block": block.hash, "signers": sorted(set(signers))})
        return msg

    def attest_target(self, message_id: str, target_height: int, target_block_hash: str,
                      signers: list[str]) -> Message:
        msg = self.messages.get(message_id)
        if not msg or msg.status != "locked":
            raise ConsensusError("message not locked/pending")
        tgt = self.chains[msg.target_chain]
        block = tgt.block_by_hash(target_block_hash)
        if block.height != target_height:
            raise ConsensusError("target height mismatch")
        if not self._attestation_valid(tgt, block.hash, block.height, signers):
            raise ConsensusError("target attestation quorum not met")
        if message_id in self.replay:
            raise ConsensusError("replay detected")
        # finality check: must not be superseded by reorg (simple canonical chain continuity)
        if not tgt.verify_chain() or block != tgt.blocks[block.height]:
            raise ConsensusError("target reorg/finality failure")
        key = (message_id, target_block_hash)
        if key in self.processed_attestations:
            raise ConsensusError("duplicate attestation")
        self.processed_attestations.add(key)
        msg.status = "confirmed"
        self.replay.add(message_id)
        recipient = "bridge:" + msg.message_id[:12]
        self.balances[(msg.target_chain, recipient)] = self.balances.get((msg.target_chain, recipient), 0) + msg.amount
        self.consensus_log.append({"event": "confirmed", "message": message_id, "target": msg.target_chain,
                                   "height": target_height, "block": target_block_hash,
                                   "signers": sorted(set(signers))})
        return msg

    def simulate_reorg(self, chain_id: str, fork_height: int, new_state_root: str) -> list[Block]:
        """Simulation-only: replace canonical suffix; previously confirmed messages on orphaned blocks are flagged."""
        c = self.chains.get(chain_id)
        if not c or fork_height < 0 or fork_height >= len(c.blocks):
            raise ConsensusError("invalid reorg height")
        kept = c.blocks[:fork_height + 1]
        prev = kept[-1]
        orphaned = c.blocks[fork_height + 1:]
        c.blocks = kept
        new_blocks = []
        for i, old in enumerate(orphaned):
            nb = c.mine(new_state_root + f":{i}", c.validators[:c.quorum])
            new_blocks.append(nb)
            prev = nb
        orphaned_hashes = {b.hash for b in orphaned}
        for m in self.messages.values():
            if m.status == "confirmed" and (m.source_block in orphaned_hashes or m.target_chain == chain_id):
                # conservative: any confirmed message anchored to orphaned target chain needs re-validation
                if m.source_chain == chain_id or m.target_chain == chain_id:
                    m.status = "reorg_review"
        self.consensus_log.append({"event": "reorg_simulated", "chain": chain_id, "orphaned": len(orphaned)})
        return new_blocks


__all__ = ["ConsensusError", "Block", "Chain", "Message", "CrossChainConsensus"]

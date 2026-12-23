"""Multi-hop mesh network simulation with fragmentation, dedupe and store-and-forward.

SIMULATION ONLY: no radio, sockets, Bluetooth, LoRa, WiFi Direct or real devices.
Relays treat payload bytes as opaque ciphertext; they do not receive keys and
must never log payload bytes. Use with tools.private_nostr_envelope encryption
for end-to-end confidential messages.
"""
from __future__ import annotations

import hashlib
import heapq
import json
from dataclasses import dataclass, field
from typing import Any


class MeshError(ValueError):
    pass


@dataclass
class MeshLink:
    quality: float = 1.0
    latency_ms: int = 10
    online: bool = True

    def cost(self, metric: str = "balanced") -> float:
        q = max(0.01, min(1.0, self.quality))
        lat = max(0.1, self.latency_ms / 10.0)
        if metric == "quality":
            return 1.0 / q
        if metric == "latency":
            return lat
        if metric == "balanced":
            return lat + (1.0 - q) * 5.0
        raise MeshError("unknown routing metric")


@dataclass
class MeshNode:
    node_id: str
    online: bool = True
    battery: float = 100.0
    links: dict[str, MeshLink] = field(default_factory=dict)
    seen: set[tuple[str, int]] = field(default_factory=set)
    buffers: list[dict[str, Any]] = field(default_factory=list)
    fragments: dict[str, dict[int, bytes]] = field(default_factory=dict)
    received: dict[str, bytes] = field(default_factory=dict)


class MeshNetwork:
    SIMULATION_ONLY = True
    live = False

    def __init__(self, max_buffer_per_node: int = 2000, max_message_bytes: int = 1_048_576):
        self.nodes: dict[str, MeshNode] = {}
        self.audit: list[dict[str, Any]] = []
        self.max_buffer_per_node = max_buffer_per_node
        self.max_message_bytes = max_message_bytes
        self._seq = 0

    def add_node(self, node_id: str, online: bool = True, battery: float = 100.0) -> MeshNode:
        if not node_id.strip() or node_id in self.nodes:
            raise MeshError("node id required and unique")
        if not 0.0 <= battery <= 100.0:
            raise MeshError("battery must be 0..100")
        node = MeshNode(node_id, bool(online), float(battery))
        self.nodes[node_id] = node
        self.audit.append({"event": "node_added", "node": node_id})
        return node

    def add_link(self, a: str, b: str, quality: float = 1.0, latency_ms: int = 10, online: bool = True) -> None:
        if a == b or a not in self.nodes or b not in self.nodes:
            raise MeshError("two distinct existing nodes required")
        if not 0.0 <= quality <= 1.0 or latency_ms < 0:
            raise MeshError("invalid link quality/latency")
        self.nodes[a].links[b] = MeshLink(float(quality), int(latency_ms), bool(online))
        self.nodes[b].links[a] = MeshLink(float(quality), int(latency_ms), bool(online))

    def set_online(self, node_id: str, online: bool) -> None:
        if node_id not in self.nodes:
            raise MeshError("unknown node")
        self.nodes[node_id].online = bool(online)

    def set_link_online(self, a: str, b: str, online: bool) -> None:
        if a not in self.nodes or b not in self.nodes or b not in self.nodes[a].links:
            raise MeshError("link not found")
        self.nodes[a].links[b].online = bool(online)
        self.nodes[b].links[a].online = bool(online)

    def discover_path(self, src: str, dst: str, metric: str = "balanced", hop_limit: int = 16) -> list[str] | None:
        if src not in self.nodes or dst not in self.nodes:
            raise MeshError("unknown node")
        if hop_limit < 1:
            raise MeshError("hop_limit must be positive")
        if not self.nodes[src].online or not self.nodes[dst].online:
            return None
        if src == dst:
            return [src]
        heap: list[tuple[float, tuple[str, ...], str]] = [(0.0, (src,), src)]
        best: dict[str, tuple[float, tuple[str, ...]]] = {src: (0.0, (src,))}
        while heap:
            cost, path, cur = heapq.heappop(heap)
            if best.get(cur, (float("inf"), ()))[0] < cost - 1e-12:
                continue
            if cur == dst:
                return list(path)
            if len(path) - 1 >= hop_limit:
                continue
            for nb in sorted(self.nodes[cur].links):
                link = self.nodes[cur].links[nb]
                node = self.nodes[nb]
                if not link.online or not node.online or node.battery <= 0.0:
                    continue
                if nb in path:
                    continue
                nc = cost + link.cost(metric)
                np = path + (nb,)
                old = best.get(nb)
                if old is None or (nc, np) < (old[0] - 1e-12, old[1]) or abs(nc - old[0]) <= 1e-12 and np < old[1]:
                    best[nb] = (nc, np)
                    heapq.heappush(heap, (nc, np, nb))
        return None

    def _buffer(self, node: MeshNode, packet: dict[str, Any]) -> bool:
        if len(node.buffers) >= self.max_buffer_per_node:
            self.audit.append({"event": "buffer_full", "node": node.node_id, "msg": packet["msg_id"]})
            return False
        node.buffers.append({**packet, "hops": list(packet["hops"])})
        self.audit.append({"event": "stored", "node": node.node_id, "msg": packet["msg_id"], "fragment": packet["index"]})
        return True

    def relay(self, start_node: str, packet: dict[str, Any], metric: str = "balanced", resume: bool = False) -> dict[str, Any]:
        """Relay one opaque fragment from start_node toward packet['dst'].

        resume=True is used when flushing a packet previously buffered at start_node.
        """
        if start_node not in self.nodes:
            raise MeshError("unknown start node")
        if packet.get("dst") not in self.nodes:
            raise MeshError("unknown destination")
        for key in ("msg_id", "src", "dst", "index", "total", "data", "ttl", "hops"):
            if key not in packet:
                raise MeshError("malformed packet: missing " + key)
        if not isinstance(packet["data"], (bytes, bytearray)):
            raise MeshError("packet data must be bytes")
        p = {**packet, "data": bytes(packet["data"]), "hops": list(packet["hops"])}
        current = start_node
        first = True
        if not self.nodes[current].online:
            self._buffer(self.nodes[current], p)
            return {"status": "stored", "at": current, "msg_id": p["msg_id"], "fragment": p["index"]}
        while True:
            node = self.nodes[current]
            if not node.online or node.battery <= 0.0:
                prev = p["hops"][-2] if len(p["hops"]) > 1 and p["hops"][-1] == current else None
                if prev and prev in self.nodes:
                    self._buffer(self.nodes[prev], p)
                else:
                    self._buffer(node, p)
                return {"status": "stored", "at": current, "msg_id": p["msg_id"], "fragment": p["index"]}
            key = (str(p["msg_id"]), int(p["index"]))
            if not (resume and first):
                if key in node.seen:
                    self.audit.append({"event": "duplicate_dropped", "node": current, "msg": p["msg_id"], "fragment": p["index"]})
                    return {"status": "duplicate", "at": current, "msg_id": p["msg_id"], "fragment": p["index"]}
                node.seen.add(key)
            first = False
            if current == p["dst"]:
                dst = self.nodes[current]
                frags = dst.fragments.setdefault(str(p["msg_id"]), {})
                frags[int(p["index"])] = p["data"]
                total = int(p["total"])
                if len(frags) == total and all(i in frags for i in range(total)):
                    full = b"".join(frags[i] for i in range(total))
                    dst.received[str(p["msg_id"])] = full
                    del dst.fragments[str(p["msg_id"])]
                    self.audit.append({"event": "delivered", "node": current, "msg": p["msg_id"], "bytes": len(full)})
                    return {"status": "delivered", "at": current, "msg_id": p["msg_id"], "bytes": len(full)}
                return {"status": "fragment_stored", "at": current, "msg_id": p["msg_id"], "fragment": p["index"]}
            if int(p["ttl"]) <= 0:
                self.audit.append({"event": "dropped_ttl", "node": current, "msg": p["msg_id"]})
                return {"status": "dropped_ttl", "at": current, "msg_id": p["msg_id"]}
            path = self.discover_path(current, str(p["dst"]), metric=metric)
            if not path or len(path) < 2:
                self._buffer(node, p)
                return {"status": "stored", "at": current, "msg_id": p["msg_id"], "fragment": p["index"]}
            next_hop = path[1]
            p["ttl"] = int(p["ttl"]) - 1
            p["hops"].append(next_hop)
            current = next_hop

    def send(self, src: str, dst: str, payload: bytes, msg_id: str | None = None, ttl: int = 16,
             mtu: int = 512, metric: str = "balanced") -> dict[str, Any]:
        """Fragment and route opaque payload bytes; never logs payload content."""
        if src not in self.nodes or dst not in self.nodes:
            raise MeshError("unknown source or destination")
        if src == dst:
            raise MeshError("source and destination must differ")
        if not isinstance(payload, (bytes, bytearray)):
            raise MeshError("payload must be bytes")
        if len(payload) > self.max_message_bytes:
            raise MeshError("payload too large")
        if mtu < 1 or ttl < 1:
            raise MeshError("mtu and ttl must be positive")
        self._seq += 1
        msg_id = msg_id or "mesh-" + hashlib.sha256(f"{src}|{dst}|{self._seq}|{len(payload)}".encode()).hexdigest()[:16]
        if msg_id in self.nodes[dst].received:
            return {"status": "delivered", "msg_id": msg_id, "fragments": 0, "bytes": len(payload), "deduplicated": True}
        chunks = [bytes(payload[i:i + mtu]) for i in range(0, len(payload), mtu)] or [b""]
        results = []
        for idx, chunk in enumerate(chunks):
            packet = {"msg_id": msg_id, "src": src, "dst": dst, "index": idx, "total": len(chunks),
                      "data": chunk, "ttl": int(ttl), "hops": [src]}
            results.append(self.relay(src, packet, metric=metric))
        delivered = msg_id in self.nodes[dst].received
        statuses = {r["status"] for r in results}
        status = "delivered" if delivered else ("stored" if "stored" in statuses else
                                               ("dropped_ttl" if "dropped_ttl" in statuses else sorted(statuses)[0]))
        self.audit.append({"event": "send", "msg": msg_id, "src": src, "dst": dst, "fragments": len(chunks),
                           "bytes": len(payload), "status": status})
        return {"status": status, "msg_id": msg_id, "fragments": len(chunks), "bytes": len(payload),
                "delivered": delivered, "live": False}

    def flush_buffers(self, metric: str = "balanced", max_passes: int = 8) -> dict[str, int]:
        """Retry store-and-forward buffers after links/nodes return."""
        delivered = 0
        stored = 0
        for _ in range(max_passes):
            progress = False
            for node_id in sorted(self.nodes):
                node = self.nodes[node_id]
                if not node.online or not node.buffers:
                    continue
                pending = node.buffers
                node.buffers = []
                for packet in pending:
                    res = self.relay(node_id, packet, metric=metric, resume=True)
                    progress = True
                    if res["status"] == "fragment_stored" or res["status"] == "delivered":
                        delivered += 1
                    elif res["status"] == "stored":
                        stored += 1
            if not progress:
                break
        return {"delivered_fragments": delivered, "stored_fragments": stored,
                "remaining_buffered": sum(len(n.buffers) for n in self.nodes.values())}


__all__ = ["MeshError", "MeshLink", "MeshNode", "MeshNetwork"]

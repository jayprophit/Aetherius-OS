"""Smart network selection: scored profiles, health/failover, offline queue (simulation).

SIMULATION ONLY: scores configured transport metrics and simulates transmissions.
No sockets, radio, Tor, satellite or cloud calls are performed. Payload bytes are
never logged or stored in audit; only sizes/status/path names.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


class SmartNetworkError(ValueError):
    pass


PROFILE_WEIGHTS: dict[str, dict[str, float]] = {
    "balanced": {"latency": 0.25, "cost": 0.25, "signal": 0.25, "congestion": 0.15, "battery": 0.10},
    "realtime": {"latency": 0.50, "signal": 0.25, "congestion": 0.15, "cost": 0.10, "battery": 0.00},
    "bulk": {"latency": 0.15, "cost": 0.35, "signal": 0.10, "congestion": 0.25, "battery": 0.15},
    "emergency": {"latency": 0.25, "cost": 0.05, "signal": 0.45, "congestion": 0.10, "battery": 0.15},
    "low_power": {"latency": 0.15, "cost": 0.10, "signal": 0.25, "congestion": 0.00, "battery": 0.50},
    "private": {"latency": 0.20, "cost": 0.15, "signal": 0.20, "congestion": 0.15, "battery": 0.30},
}
PROFILE_MIN_SIGNAL = {"balanced": 0.05, "realtime": 0.22, "bulk": 0.05, "emergency": 0.10, "low_power": 0.10, "private": 0.20}
PROFILE_MAX_LATENCY = {"realtime": 800, "emergency": 5000, "balanced": 10000, "bulk": 20000, "low_power": 20000, "private": 10000}
TRUSTED_KINDS = {"wifi", "bluetooth", "mesh_fixed", "ethernet", "cellular", "satellite"}


@dataclass
class NetworkPath:
    kind: str
    available: bool = True
    latency_ms: float = 50.0
    cost_per_mb: float = 1.0
    signal: float = 0.8          # 0..1
    congestion: float = 0.1      # 0..1
    battery_cost: float = 1.0    # 0..10
    max_payload: int = 65536
    trusted: bool = True
    failures: int = 0
    bytes_sent: int = 0
    frames_sent: int = 0

    def validate(self) -> None:
        if not self.kind.strip():
            raise SmartNetworkError("path kind required")
        if self.latency_ms < 0 or self.cost_per_mb < 0 or self.battery_cost < 0:
            raise SmartNetworkError("negative metric")
        if not 0.0 <= self.signal <= 1.0 or not 0.0 <= self.congestion <= 1.0:
            raise SmartNetworkError("signal/congestion must be 0..1")
        if self.max_payload < 1:
            raise SmartNetworkError("max_payload must be positive")


class SmartNetworkController:
    SIMULATION_ONLY = True
    live = False
    FAILURE_BREAKER = 2

    def __init__(self, paths: dict[str, NetworkPath] | None = None):
        self.paths: dict[str, NetworkPath] = {}
        for kind, p in (paths or {}).items():
            if kind != p.kind:
                raise SmartNetworkError("path key/kind mismatch")
            p.validate()
            self.paths[kind] = p
        self.offline: list[tuple[int, str]] = []
        self.audit: list[dict[str, Any]] = []
        self._seq = 0

    @classmethod
    def default(cls) -> "SmartNetworkController":
        return cls({
            "wifi": NetworkPath("wifi", latency_ms=10, cost_per_mb=0.5, signal=0.9, congestion=0.1, battery_cost=1.0),
            "internet_relay": NetworkPath("internet_relay", latency_ms=30, cost_per_mb=1.0, signal=0.95, congestion=0.15, battery_cost=1.2, trusted=False),
            "cellular": NetworkPath("cellular", latency_ms=60, cost_per_mb=2.0, signal=0.7, congestion=0.2, battery_cost=2.0, max_payload=16384),
            "bluetooth": NetworkPath("bluetooth", latency_ms=15, cost_per_mb=0.0, signal=0.65, congestion=0.05, battery_cost=0.5, max_payload=4096),
            "mesh": NetworkPath("mesh", latency_ms=100, cost_per_mb=0.0, signal=0.55, congestion=0.1, battery_cost=0.8, max_payload=4096),
            "satellite": NetworkPath("satellite", latency_ms=1500, cost_per_mb=10.0, signal=0.5, congestion=0.05, battery_cost=5.0, max_payload=2048),
        })

    def update_metrics(self, kind: str, **metrics: Any) -> NetworkPath:
        if kind not in self.paths:
            raise SmartNetworkError("unknown path")
        p = self.paths[kind]
        allowed = {"available", "latency_ms", "cost_per_mb", "signal", "congestion", "battery_cost", "max_payload", "trusted"}
        for k, v in metrics.items():
            if k not in allowed:
                raise SmartNetworkError("unknown metric " + k)
            setattr(p, k, v)
        p.validate()
        return p

    def report_failure(self, kind: str) -> None:
        if kind not in self.paths:
            raise SmartNetworkError("unknown path")
        p = self.paths[kind]
        p.failures += 1
        if p.failures >= self.FAILURE_BREAKER:
            p.available = False
            self.audit.append({"event": "circuit_open", "path": kind, "failures": p.failures})
        else:
            self.audit.append({"event": "failure", "path": kind, "failures": p.failures})

    def heal(self, kind: str, available: bool = True) -> None:
        if kind not in self.paths:
            raise SmartNetworkError("unknown path")
        p = self.paths[kind]
        p.failures = 0
        p.available = bool(available)
        self.audit.append({"event": "healed", "path": kind, "available": p.available})

    def eligibility(self, path: NetworkPath, profile: str, payload_bytes: int) -> str | None:
        if profile not in PROFILE_WEIGHTS:
            raise SmartNetworkError("unknown profile")
        if not path.available or path.failures >= self.FAILURE_BREAKER:
            return "unavailable"
        if payload_bytes < 0 or payload_bytes > path.max_payload:
            return "payload_too_large"
        if path.signal < PROFILE_MIN_SIGNAL[profile]:
            return "weak_signal"
        if path.latency_ms > PROFILE_MAX_LATENCY[profile]:
            return "latency_too_high"
        if profile == "private" and not path.trusted:
            return "untrusted_path"
        if profile == "emergency" and path.signal < 0.35:
            return "signal_too_weak_for_emergency"
        return None

    def score(self, path: NetworkPath, profile: str, payload_bytes: int = 0) -> float:
        if profile not in PROFILE_WEIGHTS:
            raise SmartNetworkError("unknown profile")
        reason = self.eligibility(path, profile, payload_bytes)
        if reason:
            return float("inf")
        w = PROFILE_WEIGHTS[profile]
        latency_n = min(1.0, path.latency_ms / 1000.0)
        cost_n = min(1.0, path.cost_per_mb / 10.0)
        battery_n = min(1.0, path.battery_cost / 10.0)
        signal_penalty = 1.0 - path.signal
        congestion = path.congestion
        base = (w["latency"] * latency_n + w["cost"] * cost_n + w["battery"] * battery_n +
                w["signal"] * signal_penalty + w["congestion"] * congestion)
        return round(base + path.failures * 0.25, 9)

    def rank(self, profile: str = "balanced", payload_bytes: int = 0) -> list[tuple[str, float]]:
        rows = [(kind, self.score(p, profile, payload_bytes)) for kind, p in self.paths.items()]
        return sorted(((k, s) for k, s in rows if s < float("inf")), key=lambda kv: (kv[1], kv[0]))

    def transmit(self, payload: bytes, profile: str = "balanced", max_attempts: int = 3) -> dict[str, Any]:
        if not isinstance(payload, (bytes, bytearray)):
            raise SmartNetworkError("payload must be bytes")
        if profile not in PROFILE_WEIGHTS:
            raise SmartNetworkError("unknown profile")
        if max_attempts < 1:
            raise SmartNetworkError("max_attempts must be positive")
        size = len(payload)
        self._seq += 1
        ranked = self.rank(profile, size)
        attempts = []
        for kind, score in ranked[:max_attempts]:
            p = self.paths[kind]
            attempts.append(kind)
            p.bytes_sent += size
            p.frames_sent += 1
            p.failures = 0  # successful simulated transmission resets failure streak
            receipt = {"status": "sent", "path": kind, "bytes": size, "profile": profile,
                       "score": score, "attempts": attempts, "live": False, "seq": self._seq}
            self.audit.append({"event": "sent", "path": kind, "bytes": size, "profile": profile})
            return receipt
        self.offline.append((size, profile))
        self.audit.append({"event": "queued_offline", "bytes": size, "profile": profile})
        return {"status": "queued_offline", "bytes": size, "profile": profile, "attempts": attempts, "live": False}

    def flush_offline(self, limit: int | None = None) -> dict[str, int]:
        sent = 0
        remaining: list[tuple[int, str]] = []
        items = self.offline if limit is None else self.offline[:limit]
        rest = [] if limit is None else self.offline[limit:]
        for size, profile in items:
            ranked = self.rank(profile, size)
            if ranked:
                kind, score = ranked[0]
                p = self.paths[kind]
                p.bytes_sent += size; p.frames_sent += 1; p.failures = 0
                sent += 1
                self.audit.append({"event": "flushed", "path": kind, "bytes": size, "profile": profile})
            else:
                remaining.append((size, profile))
        self.offline = remaining + rest
        return {"sent": sent, "remaining": len(self.offline)}

    def summary(self) -> dict[str, Any]:
        return {"paths": {k: {"available": p.available, "failures": p.failures, "frames_sent": p.frames_sent,
                              "bytes_sent": p.bytes_sent} for k, p in sorted(self.paths.items())},
                "offline": len(self.offline), "simulation_only": True, "live": False}


__all__ = ["SmartNetworkError", "PROFILE_WEIGHTS", "PROFILE_MIN_SIGNAL", "PROFILE_MAX_LATENCY", "TRUSTED_KINDS",
           "NetworkPath", "SmartNetworkController"]

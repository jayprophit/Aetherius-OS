#!/usr/bin/env python3
"""Validate/simulate/probe the Aetherius estate service, plugin and protocol layer.

Usage:
  python3 tools/estate_activation.py --validate
  python3 tools/estate_activation.py --simulate
  python3 tools/estate_activation.py --live [--workspace /path/to/estate]
Stdlib only. This tool never starts services, never uses secrets, never sends
blockchain transactions and never publishes Nostr events.
"""
from __future__ import annotations

import argparse
import json
import socket
import sys
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO = Path(__file__).resolve().parent.parent
MANIFEST = REPO / "registry" / "estate-services.json"
REQUIRED_PROTOCOLS = ("nostr", "blockchain", "onion_router")
LOOPBACK = {"127.0.0.1", "::1", "localhost"}


def load() -> dict[str, Any]:
    return json.loads(MANIFEST.read_text(encoding="utf-8"))


def validate(m: dict[str, Any], workspace: Path | None = None) -> list[str]:
    problems: list[str] = []
    services = m.get("services") or []
    if not services:
        problems.append("no services declared")
    ids = [s.get("id") for s in services]
    if len(ids) != len(set(ids)):
        problems.append("duplicate service id")
    ports = [s.get("port") for s in services]
    if len(ports) != len(set(ports)):
        dups = [p for p, n in Counter(ports).items() if n > 1]
        problems.append("duplicate ports: " + str(dups))
    idset = set(ids)
    for s in services:
        sid = s.get("id", "?")
        p = s.get("port")
        if not isinstance(p, int) or not 1 <= p <= 65535:
            problems.append(f"{sid}: invalid port {p}")
        if s.get("host") not in LOOPBACK:
            problems.append(f"{sid}: host must be loopback, got {s.get('host')}")
        for dep in s.get("dependencies", []):
            if dep not in idset:
                problems.append(f"{sid}: unknown dependency {dep}")
        if not s.get("health"):
            problems.append(f"{sid}: missing health declaration")
        sec = (s.get("security") or "").lower()
        if any(x in sec for x in ("0.0.0.0", "public bind", "no auth", "secret value")):
            problems.append(f"{sid}: unsafe security declaration")
    # cycle check via DFS
    graph = {s["id"]: list(s.get("dependencies", [])) for s in services if "id" in s}
    state: dict[str, int] = {}

    def dfs(n: str) -> bool:
        if state.get(n) == 1:
            return True
        if state.get(n) == 2:
            return False
        state[n] = 1
        for d in graph.get(n, []):
            if dfs(d):
                return True
        state[n] = 2
        return False

    if any(dfs(n) for n in graph):
        problems.append("dependency cycle detected")
    # plugins
    plugins = m.get("plugins") or []
    if not plugins:
        problems.append("no plugins declared")
    for pl in plugins:
        if not pl.get("repo") or not pl.get("files"):
            problems.append(f"plugin {pl.get('id', '?')}: missing repo or files")
        if workspace:
            base = workspace / pl["repo"] / pl.get("path", "").rstrip("/")
            missing = []
            for f in pl["files"]:
                # files entries may be names inside path or relative paths (skills/x/SKILL.md)
                cand1 = base / f
                cand2 = workspace / pl["repo"] / f
                if not (cand1.exists() or cand2.exists()):
                    missing.append(f)
            if missing:
                problems.append(f"plugin {pl['id']}: missing files in workspace: {missing[:5]}")
    protocols = m.get("protocols") or {}
    for key in REQUIRED_PROTOCOLS:
        if key not in protocols or not protocols[key].get("status"):
            problems.append(f"missing protocol: {key}")
    return problems


def simulate(m: dict[str, Any]) -> dict[str, Any]:
    services = m["services"]
    deps = {s["id"]: list(s.get("dependencies", [])) for s in services}
    order: list[str] = []
    done: set[str] = set()
    while len(order) < len(services):
        progressed = False
        for sid in sorted(deps):
            if sid not in done and all(d in done for d in deps[sid]):
                order.append(sid); done.add(sid); progressed = True
        if not progressed:
            raise SystemExit("simulation blocked: dependency cycle or missing dependency")
    simulated = {sid: {"state": "READY", "simulated": True} for sid in order}
    ports = {s["id"]: s["port"] for s in services}
    return {"services": len(services), "active_simulated": len(simulated),
            "start_order": order, "ports": ports, "plugins": len(m.get("plugins", [])),
            "protocols": sorted(m.get("protocols", {}).keys())}


def fetch(url: str, headers: dict[str, str] | None = None, timeout: float = 15.0) -> tuple[int, bytes]:
    h = {"User-Agent": "aetherius-estate-check/1.0"}
    if headers:
        h.update(headers)
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=timeout) as r:
            return r.status, r.read(200000)
    except Exception as e:
        return getattr(e, "code", 0) or -1, str(e).encode()


def local_port_open(host: str, port: int, timeout: float = 0.25) -> bool:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        return s.connect_ex((host, port)) == 0
    except OSError:
        return False
    finally:
        s.close()


def live(m: dict[str, Any], workspace: Path | None) -> dict[str, Any]:
    out: dict[str, Any] = {"public": {}, "local": {}, "protocols": {}}
    public = {
        "aetherius_os": "https://jayprophit.github.io/Aetherius-OS/",
        "ide_workspace": "https://jayprophit.github.io/IDE-Workspace/",
        "genesis_ui": "https://jayprophit.github.io/IDE-Workspace/genesis-ui.html",
        "nostr_damus_nip11": "https://relay.damus.io/",
        "bitcoin_height": "https://mempool.space/api/blocks/tip/height",
    }
    for k, u in public.items():
        st, b = fetch(u, {"Accept": "application/nostr+json"} if "nostr" in k else None)
        out["public"][k] = {"url": u, "status": st, "bytes": len(b)}
        if k == "nostr_damus_nip11" and st == 200:
            try:
                d = json.loads(b)
                out["public"][k]["nip11"] = {x: d.get(x) for x in ("name", "software", "version", "limitation")}
            except Exception:
                out["public"][k]["nip11"] = "non-JSON response (relay may serve HTML to browsers)"
        if k == "bitcoin_height" and st == 200:
            out["public"][k]["height"] = b.decode("utf-8", "replace").strip()[:20]
    # Ethereum read-only JSON-RPC live height
    st, b = fetch("https://cloudflare-eth.com", {"Content-Type": "application/json"}, timeout=15)
    if st != 200:
        st, b = fetch("https://eth.llamarpc.com", {"Content-Type": "application/json"}, timeout=15)
    # POST helper for JSON-RPC
    try:
        req = urllib.request.Request("https://cloudflare-eth.com", data=json.dumps({"jsonrpc":"2.0","id":1,"method":"eth_blockNumber","params":[]}).encode(), headers={"Content-Type":"application/json","User-Agent":"aetherius-estate-check/1.0"})
        with urllib.request.urlopen(req, timeout=15) as r:
            d = json.loads(r.read())
            out["public"]["ethereum_height"] = {"status": r.status, "block": int(d.get("result", "0x0"), 16)}
    except Exception as e:
        out["public"]["ethereum_height"] = {"status": 0, "error": str(e)[:160]}
    # local ports (honest: expected closed when stack is not running on this device)
    opened = []
    for s in m["services"]:
        if local_port_open(s["host"], s["port"]):
            opened.append(s["id"])
    out["local"] = {"probed": len(m["services"]), "listening": opened,
                    "note": "0 listening is expected on the iPad unless the local/self-host stack is running; never treated as active without a probe."}
    out["protocols"] = {
        "nostr": "NIP-01 event id + BIP340 sign/verify implemented in tools/estate_protocols.py; live NIP-11 read-only probe above; no publishing/keys",
        "blockchain": "internal hash-chained EvidenceLedger implemented; read-only public height probe above; no wallet/transactions",
        "onion_router": "SIMULATED_ONLY (3-hop deterministic); live Tor/Arti unavailable on iPad and not bypassed",
    }
    if workspace:
        out["plugins_checked"] = len([p for p in m.get("plugins", [])])
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--simulate", action="store_true")
    ap.add_argument("--live", action="store_true")
    ap.add_argument("--workspace")
    args = ap.parse_args()
    m = load()
    ws = Path(args.workspace) if args.workspace else None
    rc = 0
    if args.validate or not (args.simulate or args.live):
        problems = validate(m, ws)
        print(json.dumps({"mode": "validate", "services": len(m["services"]), "plugins": len(m["plugins"]),
                          "problems": problems}, indent=1))
        if problems:
            rc = 1
    if args.simulate:
        print(json.dumps({"mode": "simulate", **simulate(m)}, indent=1))
    if args.live:
        print(json.dumps({"mode": "live", **live(m, ws)}, indent=1))
    return rc


if __name__ == "__main__":
    sys.exit(main())

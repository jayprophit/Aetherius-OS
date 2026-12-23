#!/usr/bin/env python3
"""Safely import tracked first-party apps and the PDF book into Aetherius-OS.

Targets:
  apps/LedgerLands
  apps/football-card-game
  apps/aetherion-engine
  books/Architecture of Shadows Book

Excludes env files, caches, compiled files, logs/private data, and files with
credential shapes. Writes _AETHERIUS_IMPORT.json in each target.
"""
from __future__ import annotations

import hashlib
import io
import json
import os
import re
import shutil
import tarfile
import time
import urllib.request
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "aetherius-app-book-import"}
if TOKEN:
    HEADERS["Authorization"] = "Bearer " + TOKEN
API = "https://api.github.com"

TARGETS = {
    "LedgerLands": "apps/LedgerLands",
    "football-card-game": "apps/football-card-game",
    "aetherion-engine": "apps/aetherion-engine",
    "THE-ARCHITECTURE-OF-SHADOWS": "books/Architecture of Shadows Book",
}
EXCLUDE_DIRS = {"__pycache__", ".next", "node_modules", "coverage", ".pytest_cache", ".git", ".mypy_cache", ".ruff_cache", "target", "dist"}
EXCLUDE_SUFFIXES = {".pyc", ".pyo"}
SECRET_PATTERNS = [
    re.compile(rb"sk-or-v1-[A-Za-z0-9_-]{16,}"), re.compile(rb"\bsk-[A-Za-z0-9]{20,}"),
    re.compile(rb"sk-ant-[A-Za-z0-9_-]{16,}"), re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(rb"github_pat_[A-Za-z0-9_]{20,}"), re.compile(rb"\bhf_[A-Za-z0-9]{30,}"),
    re.compile(rb"\bAIza[0-9A-Za-z_-]{30,}"), re.compile(rb"\bxox[baprs]-[A-Za-z0-9-]{10,}"),
    re.compile(rb"\bAKIA[0-9A-Z]{16}"), re.compile(rb"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}"),
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH |PGP |DSA )?PRIVATE KEY-----"),
    re.compile(rb"\bBearer\s+[A-Za-z0-9_\-\.]{24,}"), re.compile(rb"https?://[^\s/:@]+:[^\s/@]+@[^\s/]+"),
]
MAX_BYTES = 20 * 1024 * 1024


def api_json(path: str):
    req = urllib.request.Request(API + path, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def should_exclude(path: str, data: bytes) -> str | None:
    parts = PurePosixPath(path).parts
    if any(p in EXCLUDE_DIRS for p in parts):
        return "cache_or_dependency_dir"
    if PurePosixPath(path).suffix.lower() in EXCLUDE_SUFFIXES:
        return "compiled_cache"
    name = PurePosixPath(path).name
    if name == ".env" or (name.startswith(".env.") and name not in (".env.example", ".env.sample")):
        return "env_file"
    if len(data) > MAX_BYTES:
        return "oversize"
    for pat in SECRET_PATTERNS:
        if pat.search(data):
            return "secret_pattern"
    return None


def main() -> int:
    stamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    for repo, target_rel in TARGETS.items():
        meta = api_json(f"/repos/jayprophit/{repo}")
        branch = meta.get("default_branch") or "main"
        commit = api_json(f"/repos/jayprophit/{repo}/commits/{branch}")
        sha = (commit or {}).get("sha")
        url = f"https://codeload.github.com/jayprophit/{repo}/tar.gz/refs/heads/{branch}"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=180) as resp:
            blob = resp.read()
        dest = ROOT / target_rel
        if dest.exists():
            shutil.rmtree(dest)
        dest.mkdir(parents=True)
        prefix = f"{repo}-{branch}/"
        files, excluded = [], []
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tf:
            for member in tf.getmembers():
                if not member.isfile() or not member.name.startswith(prefix):
                    continue
                rel = member.name[len(prefix):].lstrip("/")
                pp = PurePosixPath(rel)
                if not rel or pp.is_absolute() or any(p == ".." for p in pp.parts):
                    continue
                fh = tf.extractfile(member)
                if fh is None:
                    continue
                data = fh.read()
                reason = should_exclude(rel, data)
                if reason:
                    excluded.append({"path": rel, "reason": reason})
                    continue
                out = dest / rel
                out.parent.mkdir(parents=True, exist_ok=True)
                out.write_bytes(data)
                if member.mode & 0o111:
                    try: out.chmod(0o755)
                    except OSError: pass
                files.append({"path": rel, "bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()})
        manifest = {
            "repository": f"jayprophit/{repo}", "source_url": meta.get("html_url"),
            "source_head_sha": sha, "default_branch": branch, "license": (meta.get("license") or {}).get("spdx_id"),
            "language": meta.get("language"), "imported_at": stamp, "target": target_rel,
            "files_imported": len(files), "files_excluded": len(excluded),
            "exclusions": sorted(excluded, key=lambda x: x["path"]), "files": sorted(files, key=lambda x: x["path"]),
            "note": "Safe tracked import into Aetherius-OS; excludes env/caches/secret-shaped content. Source licence terms retained.",
        }
        (dest / "_AETHERIUS_IMPORT.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        print(f"imported {repo} -> {target_rel}: files={len(files)} excluded={len(excluded)} sha={sha}")

    gitignore = ROOT / ".gitignore"
    if gitignore.exists():
        lines = gitignore.read_text().splitlines()
        remove = set(TARGETS.values())
        remove |= {p + "/" for p in TARGETS.values()}
        kept = [ln for ln in lines if ln.strip() not in remove]
        marker = "# First-party apps/book safely absorbed into Aetherius-OS (tracked)"
        if marker not in kept:
            kept += ["", marker]
            for t in TARGETS.values():
                kept += [f"!{t}/", f"!{t}/**"]
        gitignore.write_text("\n".join(kept) + "\n")
        print("updated .gitignore for tracked apps/book")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

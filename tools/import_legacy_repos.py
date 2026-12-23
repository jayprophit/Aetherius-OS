#!/usr/bin/env python3
"""Safely ingest legacy repositories into Aetherius-OS before de-duplication.

Downloads each legacy repo tarball from GitHub, excludes secrets/logs/caches,
stores a provenance-preserving source snapshot under legacy-imports/<repo>/,
and writes per-repo manifests plus a cross-repo dedupe report.

Source code is preserved for audit/history; it is not automatically wired into
the Aetherius-OS build. No credentials or .env files are written.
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
from collections import defaultdict
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "legacy-imports"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
API = "https://api.github.com"
HEADERS = {"Accept": "application/vnd.github+json", "User-Agent": "aetherius-legacy-import"}
if TOKEN:
    HEADERS["Authorization"] = "Bearer " + TOKEN

REPOS = [
    "aetherion-engine",
    "aetherial-platform",
    "Web-platform-with-E-commerce-E-learning-social-media-job-hunting-post-articles-blockchain-ai",
    "self-building-ai",
    "VirtualAssistant",
    "Niche_platform",
    "Crossplatform---multiplatform",
    "aetherium",
    "Veyra",
    "QVA-merged",
    "Quantum-OS",
    "Aetherial",
]

EXCLUDE_DIRS = {"__pycache__", ".next", "node_modules", "coverage", ".pytest_cache", ".git", ".mypy_cache", ".ruff_cache", "target"}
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
MAX_FILE_BYTES = 5 * 1024 * 1024  # avoid accidentally committing giant binaries


def api_json(path: str):
    req = urllib.request.Request(API + path, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def should_exclude(path: str, data: bytes) -> str | None:
    parts = PurePosixPath(path).parts
    if any(p in EXCLUDE_DIRS for p in parts):
        return "cache_or_dependency_dir"
    if PurePosixPath(path).suffix.lower() in EXCLUDE_SUFFIXES:
        return "compiled_cache"
    name = PurePosixPath(path).name
    if name == ".env" or (name.startswith(".env.") and name not in (".env.example", ".env.sample")):
        return "env_file"
    low = path.lower()
    if low.startswith("private/logs/") or low.startswith("private/data/"):
        return "private_log_or_data"
    if len(data) > MAX_FILE_BYTES:
        return "oversize_binary_or_asset"
    for pat in SECRET_PATTERNS:
        if pat.search(data):
            return "secret_pattern"
    return None


def safe_member_path(member: tarfile.TarInfo, prefix: str) -> str | None:
    name = member.name
    if not name.startswith(prefix):
        return None
    rel = name[len(prefix):].lstrip("/")
    if not rel:
        return None
    pp = PurePosixPath(rel)
    if pp.is_absolute() or any(p == ".." for p in pp.parts):
        return None
    return rel


def main() -> int:
    DEST.mkdir(parents=True, exist_ok=True)
    summary = {"generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
               "repos": {}, "total_files": 0}
    all_hashes: dict[str, list[str]] = defaultdict(list)
    for repo in REPOS:
        meta = api_json(f"/repos/jayprophit/{repo}")
        branch = meta.get("default_branch") or "main"
        commit = api_json(f"/repos/jayprophit/{repo}/commits/{branch}")
        sha = (commit or {}).get("sha")
        url = f"https://codeload.github.com/jayprophit/{repo}/tar.gz/refs/heads/{branch}"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=120) as resp:
            blob = resp.read()
        outdir = DEST / repo
        if outdir.exists():
            shutil.rmtree(outdir)
        outdir.mkdir(parents=True)
        excluded: list[dict[str, str]] = []
        files: list[dict[str, object]] = []
        prefix = f"{repo}-{branch}/"
        with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tf:
            for member in tf.getmembers():
                if not member.isfile():
                    continue
                rel = safe_member_path(member, prefix)
                if rel is None:
                    continue
                fh = tf.extractfile(member)
                if fh is None:
                    continue
                data = fh.read()
                reason = should_exclude(rel, data)
                if reason:
                    excluded.append({"path": rel, "reason": reason})
                    continue
                target = outdir / rel
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                if member.mode & 0o111:
                    try:
                        target.chmod(0o755)
                    except OSError:
                        pass
                h = hashlib.sha256(data).hexdigest()
                files.append({"path": rel, "bytes": len(data), "sha256": h})
                all_hashes[h].append(f"{repo}/{rel}")
        files.sort(key=lambda x: str(x["path"]).lower())
        excluded.sort(key=lambda x: x["path"])
        manifest = {
            "repository": f"jayprophit/{repo}", "source_url": meta.get("html_url"),
            "default_branch": branch, "source_head_sha": sha,
            "archived_at_import": bool(meta.get("archived")),
            "license": (meta.get("license") or {}).get("spdx_id"),
            "description": meta.get("description"), "language": meta.get("language"),
            "imported_at": summary["generated_at"], "absorbed_into": "Aetherius-OS",
            "snapshot_path": f"legacy-imports/{repo}",
            "files_imported": len(files), "files_excluded": len(excluded),
            "exclusions": excluded, "files": files,
            "note": "Safe source snapshot for absorption/audit; excluded secrets/caches/logs are not copied. License terms of source repo retained.",
        }
        (outdir / "_ABSORPTION.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n")
        summary["repos"][repo] = {
            "source_head_sha": sha, "license": manifest["license"],
            "files_imported": len(files), "files_excluded": len(excluded),
            "bytes_imported": sum(int(f["bytes"]) for f in files),
            "source_url": manifest["source_url"], "language": manifest["language"],
        }
        summary["total_files"] += len(files)
        print(f"imported {repo}: files={len(files)} excluded={len(excluded)} head={sha}")
    # Cross-repo exact duplicate content groups (informational de-dupe map)
    groups = {h: paths for h, paths in sorted(all_hashes.items()) if len(paths) > 1}
    dup_entries = [{"sha256": h, "copies": len(paths), "paths": sorted(paths)} for h, paths in groups.items()]
    summary["duplicate_content_groups"] = len(dup_entries)
    summary["duplicate_entries"] = dup_entries
    (DEST / "INDEX.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    print(f"TOTAL files={summary['total_files']} duplicate_groups={len(dup_entries)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

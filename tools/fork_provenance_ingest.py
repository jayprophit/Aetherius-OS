#!/usr/bin/env python3
"""Ingest live provenance for every fork into project/layer intake manifests.

Runs in GitHub Actions with GITHUB_TOKEN (Contents write + API read).
It records upstream parent, owner, licence, head SHA and size, never copies
upstream code and never stores credentials. Output is derived from the live
GitHub API and the existing canonical assignment map.
"""
from __future__ import annotations

import concurrent.futures
import json
import os
import time
import urllib.error
import urllib.request
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
API = "https://api.github.com"
TOKEN = os.environ.get("GITHUB_TOKEN", "")
HEADERS = {
    "Accept": "application/vnd.github+json",
    "User-Agent": "aetherius-fork-ingest",
    "X-GitHub-Api-Version": "2022-11-28",
}
if TOKEN:
    HEADERS["Authorization"] = "Bearer " + TOKEN

PROJECT_DIRS = {
    "Aetherius-OS": "Aetherius-OS", "Genesis": "Genesis", "Genesis-Model": "Genesis-Model",
    "Poietek": "Poietek", "Universal-Bridge": "Universal-Bridge",
    "Materials-Atlas-Table-Codex---MAT": "Materials-Atlas-Table-Codex---MAT",
    "Pi-Agent": "Pi-Agent", "IDE-Workspace": "IDE-Workspace", "Agent-Bridge": "Agent-Bridge",
    "hive-mind-rea-template": "hive-mind-rea-template", "Aetherius_One": "Aetherius_One",
}


def api_get(path: str, retries: int = 3) -> Any:
    url = path if path.startswith("http") else API + path
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            if exc.code in (403, 429) and attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            if exc.code == 404:
                return None
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
                continue
            raise
    return None


def main() -> int:
    assignment = json.loads((DOCS / "FORK-ABSORPTION-MAP.json").read_text())
    by_name = {f["name"]: f for f in assignment["forks"]}
    def fetch_one(name: str) -> tuple[str, dict[str, Any] | None, dict[str, Any] | None]:
        detail = api_get(f"/repos/jayprophit/{name}")
        if not detail or not detail.get("fork"):
            return name, None, None
        branch = detail.get("default_branch") or "main"
        commit = api_get(f"/repos/jayprophit/{name}/commits/{branch}")
        return name, detail, commit

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        fetched = list(pool.map(fetch_one, sorted(by_name)))

    entries: list[dict[str, Any]] = []
    missing_live: list[str] = []
    new_live: list[str] = []
    live_forks: dict[str, dict[str, Any]] = {}
    for name, detail, commit in fetched:
        if not detail or not detail.get("fork"):
            missing_live.append(name)
            continue
        live_forks[name] = detail
        base = detail
        parent = detail.get("parent") or {}
        source = detail.get("source") or parent
        branch = detail.get("default_branch") or base.get("default_branch") or "main"
        sha = (commit or {}).get("sha")
        maprow = by_name.get(name, {})
        entries.append({
            "name": name,
            "project": maprow.get("project") or "UNASSIGNED",
            "layer": maprow.get("layer") or "UNASSIGNED",
            "use": maprow.get("use"),
            "how": maprow.get("how"),
            "mode": maprow.get("mode"),
            "fork_url": base.get("html_url"),
            "fork_default_branch": branch,
            "fork_head_sha": sha,
            "fork_license": (detail.get("license") or {}).get("spdx_id"),
            "parent_full_name": parent.get("full_name"),
            "parent_url": parent.get("html_url"),
            "parent_owner": (parent.get("owner") or {}).get("login"),
            "parent_default_branch": parent.get("default_branch"),
            "parent_license": (parent.get("license") or {}).get("spdx_id"),
            "parent_archived": parent.get("archived"),
            "source_full_name": source.get("full_name"),
            "source_url": source.get("html_url"),
            "language": detail.get("language"),
            "size_kb": detail.get("size"),
            "fork_pushed_at": detail.get("pushed_at"),
            "fork_created_at": detail.get("created_at"),
            "parent_pushed_at": parent.get("pushed_at"),
            "archived": bool(detail.get("archived")),
            "provenance_status": "PROVENANCE_INGESTED_NOT_VENDORED",
            "upstream_code_imported": False,
        })
    other_user = [e for e in entries if e["parent_owner"] and e["parent_owner"] != "jayprophit"]
    own_parent = [e for e in entries if e["parent_owner"] == "jayprophit"]
    by_project: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for e in entries:
        by_project[e["project"]].append(e)
    generated = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    index = {
        "generated_at": generated,
        "live_forks": len(live_forks),
        "assigned_forks": len(by_name),
        "provenance_ingested": len(entries),
        "other_user_upstream_forks": len(other_user),
        "own_upstream_forks": len(own_parent),
        "missing_live": missing_live,
        "new_unassigned": new_live,
        "licenses": dict(sorted(Counter((e["parent_license"] or e["fork_license"] or "NOASSERTION") for e in entries).items())),
        "projects": {p: len(v) for p, v in sorted(by_project.items())},
        "status_note": "Live upstream provenance ingested (parent URL/owner/licence/head SHA). Source code has NOT been vendored or copied. Licence, security, build and test gates still apply before adoption.",
        "entries": entries,
    }
    (DOCS / "FORK-PROVENANCE-INDEX.json").write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n")

    # Write per-project source manifests inside Aetherius-OS docs for downstream sync.
    proj_root = DOCS / "project-fork-intake"
    for proj, rows in sorted(by_project.items()):
        d = proj_root / proj
        d.mkdir(parents=True, exist_ok=True)
        payload = {
            "generated_at": generated,
            "project": proj,
            "fork_count": len(rows),
            "provenance_status": "PROVENANCE_INGESTED_NOT_VENDORED",
            "entries": sorted(rows, key=lambda x: x["name"].lower()),
        }
        (d / "UPSTREAM-PROVENANCE.json").write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")

    md = [
        "# Fork Provenance Index — live upstream ingestion",
        "",
        f"**Generated:** {generated} · **Live forks:** {len(live_forks)} · **Provenance ingested:** {len(entries)} · "
        f"**Other users' upstream repos:** {len(other_user)} · **Own upstream forks:** {len(own_parent)}",
        "",
        "> Provenance ingestion records **parent repository, owner, licence, head commit SHA, sizes and URLs** for each fork. "
        "**No upstream source code has been vendored or copied** into Aetherius. Licence, security, purpose and test review remain required before adoption.",
        "",
        f"- Missing live forks from assignment map: {len(missing_live)}",
        f"- New live forks unassigned: {len(new_live)}",
        "",
        "## Per-project provenance ingestion",
        "",
        "| Project | Forks ingested |",
        "|---|---:|",
    ]
    for p, rows in sorted(by_project.items()):
        md.append(f"| {p} | {len(rows)} |")
    md += ["", "## Licence distribution", "", "| Upstream licence | Forks |", "|---|---:|"]
    for lic, n in index["licenses"].items():
        md.append(f"| {lic} | {n} |")
    md += ["", "## Upstream other-user repositories (sample by project)", ""]
    for p, rows in sorted(by_project.items()):
        md += [f"### {p}", ""]
        for e in sorted(rows, key=lambda x: x["name"].lower())[:12]:
            parent = e["parent_full_name"] or "(parent metadata unavailable)"
            sha = (e["fork_head_sha"] or "unknown")[:12]
            md.append(f"- `{e['name']}` ← `{parent}` · `{e['parent_license'] or e['fork_license'] or 'NOASSERTION'}` · head `{sha}` · layer `{e['layer']}`")
        if len(rows) > 12:
            md.append(f"- … {len(rows) - 12} more in `project-fork-intake/{p}/UPSTREAM-PROVENANCE.json`")
        md.append("")
    md += ["## Machine-readable files", "",
           "- `docs/FORK-PROVENANCE-INDEX.json` — every fork with upstream parent metadata, SHA, licence and routing.",
           "- `docs/project-fork-intake/<project>/UPSTREAM-PROVENANCE.json` — per-project upstream source manifest.",
           "- `docs/FORK-ABSORPTION-MAP.json` — canonical assignment map (project/layer/use/how).", ""]
    (DOCS / "FORK-PROVENANCE-INDEX.md").write_text("\n".join(md))
    print(f"PROVENANCE_INGESTED forks={len(entries)} other_user={len(other_user)} own_upstream={len(own_parent)} missing={len(missing_live)} new={len(new_live)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

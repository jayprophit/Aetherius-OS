#!/usr/bin/env python3
"""Verify fork intake assignments: 353 unique forks, 11 projects, index consistency."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
EXPECTED_PROJECTS = {
    "Aetherius-OS", "Genesis", "Genesis-Model", "Poietek", "Universal-Bridge",
    "Materials-Atlas-Table-Codex---MAT", "Pi-Agent", "IDE-Workspace", "Agent-Bridge",
    "hive-mind-rea-template", "Aetherius_One",
}


def main() -> int:
    problems: list[str] = []
    mp = DOCS / "FORK-ABSORPTION-MAP.json"
    ip = DOCS / "FORK-INTAKE-INDEX.json"
    own = DOCS / "FORK-INTAKE.json"
    if not mp.exists() or not ip.exists() or not own.exists():
        print("ERROR: missing canonical map, intake index or own intake manifest")
        return 1
    m = json.loads(mp.read_text())
    idx = json.loads(ip.read_text())
    own_doc = json.loads(own.read_text())
    forks = m.get("forks", [])
    names = [f["name"] for f in forks]
    if len(names) != len(set(names)):
        problems.append("duplicate fork names in canonical map")
    if len(forks) != 353:
        problems.append(f"expected 353 forks, got {len(forks)}")
    projects = idx.get("projects", {})
    if set(projects) != EXPECTED_PROJECTS:
        problems.append("project set mismatch")
    if any(f.get("project") not in EXPECTED_PROJECTS for f in forks):
        problems.append("fork assigned to unknown project")
    idx_names: list[str] = []
    for proj, meta in projects.items():
        listed = meta.get("fork_names", [])
        idx_names.extend(listed)
        actual = sorted(f["name"] for f in forks if f["project"] == proj)
        if sorted(listed) != actual:
            problems.append(f"{proj}: fork_names mismatch")
        if meta.get("fork_count") != len(actual):
            problems.append(f"{proj}: count mismatch")
        layers: dict[str, int] = {}
        for f in forks:
            if f["project"] == proj:
                layers[f["layer"]] = layers.get(f["layer"], 0) + 1
        if meta.get("layers") != dict(sorted(layers.items())):
            problems.append(f"{proj}: layer counts mismatch")
    if len(idx_names) != 353 or len(set(idx_names)) != 353:
        problems.append("index does not contain 353 unique assignments")
    if sorted(idx_names) != sorted(names):
        problems.append("index fork names differ from canonical map")
    if own_doc.get("project") != "Aetherius-OS":
        problems.append("own manifest is not Aetherius-OS")
    if own_doc.get("fork_count") != projects.get("Aetherius-OS", {}).get("fork_count"):
        problems.append("own count mismatch")
    canonical_own_hash = hashlib.sha256((DOCS / "FORK-INTAKE.json").read_bytes()).hexdigest()
    if canonical_own_hash != projects.get("Aetherius-OS", {}).get("manifest_sha256"):
        problems.append("Aetherius-OS manifest hash differs from index")
    if idx.get("total_forks") != len(forks) or idx.get("assignment_unique") != len(set(names)):
        problems.append("index totals mismatch")
    # Pending-repo staged copies must match the index hashes exactly.
    for pending in ("Poietek", "Universal-Bridge"):
        pfile = DOCS / "project-fork-intake" / pending / "FORK-INTAKE.json"
        pmd = DOCS / "project-fork-intake" / pending / "FORK-INTAKE.md"
        if not pfile.exists() or not pmd.exists():
            problems.append(f"missing staged copy for {pending}")
        elif hashlib.sha256(pfile.read_bytes()).hexdigest() != projects.get(pending, {}).get("manifest_sha256"):
            problems.append(f"staged copy hash mismatch for {pending}")
        else:
            pdoc = json.loads(pfile.read_text())
            if pdoc.get("fork_count") != projects[pending]["fork_count"]:
                problems.append(f"staged count mismatch for {pending}")
        pprov = DOCS / "project-fork-intake" / pending / "UPSTREAM-PROVENANCE.json"
        if not pprov.exists():
            problems.append(f"missing staged provenance for {pending}")
    # Live upstream provenance ingestion (workflow output).
    pp = DOCS / "FORK-PROVENANCE-INDEX.json"
    if not pp.exists():
        problems.append("missing FORK-PROVENANCE-INDEX.json")
    else:
        prov = json.loads(pp.read_text())
        pe = prov.get("entries", [])
        if prov.get("live_forks") != len(forks) or len(pe) != len(forks):
            problems.append("provenance count mismatch")
        if prov.get("other_user_upstream_forks") != len(forks):
            problems.append("not all forks have other-user upstream provenance")
        if prov.get("missing_live") or prov.get("new_unassigned"):
            problems.append("provenance missing/unassigned entries")
        pnames = sorted(e.get("name") for e in pe)
        if pnames != sorted(names):
            problems.append("provenance fork names differ from canonical map")
        for e in pe:
            mf = next((f for f in forks if f["name"] == e.get("name")), None)
            if not mf or e.get("project") != mf["project"] or e.get("layer") != mf["layer"]:
                problems.append(f"provenance routing mismatch: {e.get('name')}")
                break
            if not e.get("parent_url") or not e.get("parent_full_name") or not e.get("fork_head_sha"):
                problems.append(f"incomplete provenance: {e.get('name')}")
                break
        ownprov = json.loads((DOCS / "UPSTREAM-PROVENANCE.json").read_text()) if (DOCS / "UPSTREAM-PROVENANCE.json").exists() else {}
        if ownprov.get("fork_count") != projects.get("Aetherius-OS", {}).get("fork_count"):
            problems.append("own provenance manifest count mismatch")
    if problems:
        print("FORK INTAKE ERRORS:")
        for p in problems:
            print(" -", p)
        return 1
    print(f"FORK INTAKE OK: {len(forks)} forks assigned uniquely across {len(projects)} projects")
    for proj in sorted(projects):
        print(f"  {proj}: {projects[proj]['fork_count']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

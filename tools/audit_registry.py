#!/usr/bin/env python3
"""Validate the audit registry files (stdlib only).
Usage: python3 tools/audit_registry.py [--check]
Does not ingest conversations, does not modify canonical requirement IDs.
"""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
EXT = ROOT / "docs/audit/EXT-TECHNOLOGY-REGISTER.yaml"

def main() -> int:
    problems = []
    text = EXT.read_text(encoding="utf-8")
    ids = re.findall(r"^      - id: (EXT-\d\d-\d{3})$", text, re.M)
    names = re.findall(r"^        name: (\".*\")$", text, re.M)
    if len(ids) != 200:
        problems.append(f"expected 200 EXT candidates, found {len(ids)}")
    if len(set(ids)) != len(ids):
        problems.append("duplicate EXT ids")
    expected = [f"EXT-{c:02d}-{i:03d}" for c in range(1, 21) for i in range(1, 11)]
    if ids != expected:
        problems.append("EXT ids not in canonical order")
    if text.count("implementation_status: UNVERIFIED") != len(ids):
        problems.append("every EXT candidate must remain UNVERIFIED until reconciled")
    if text.count("approved_dependency: false") != len(ids):
        problems.append("every EXT candidate must remain unapproved dependency")
    for required in ["docs/audit/README.md", "docs/audit/AUDIT-RECORD-SCHEMA.yaml"]:
        if not (ROOT / required).exists():
            problems.append("missing " + required)
    # Master registry v1.0 (1187 GMR entries, 31 sections)
    mr_path = ROOT / "docs/audit/MASTER-REGISTRY-v1.0.json"
    gmr = 0
    if not mr_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-v1.0.json")
    else:
        import collections
        data = json.loads(mr_path.read_text(encoding="utf-8"))
        items = data.get("items", [])
        gmr = len(items)
        if data.get("entries") != gmr:
            problems.append(f"master registry header entries {data.get('entries')} != items {gmr}")
        if gmr != 1187:
            problems.append(f"expected 1187 master registry entries, got {gmr}")
        if len({x["id"] for x in items}) != gmr:
            problems.append("duplicate GMR ids")
        sections = collections.defaultdict(list)
        allowed = {"Implemented","Partial","Missing","Unverified","Research","New candidate"}
        for x in items:
            if x.get("reported_status") not in allowed:
                problems.append("unknown status for " + x.get("id", "?"))
            sections[x["section"]].append(int(x["id"].rsplit("-", 1)[1]))
        if len(sections) != 31:
            problems.append(f"expected 31 GMR sections, got {len(sections)}")
        for sec, nums in sections.items():
            if sorted(nums) != list(range(1, max(nums) + 1)):
                problems.append(f"GMR section {sec} has gaps/duplicates")
    print(json.dumps({"mode": "audit-registry", "ext_candidates": len(ids),
                      "gmr_entries": gmr, "problems": problems}, indent=1))
    return 1 if problems else 0
if __name__ == "__main__":
    raise SystemExit(main())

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
    print(json.dumps({"mode": "audit-registry", "ext_candidates": len(ids),
                      "problems": problems}, indent=1))
    return 1 if problems else 0
if __name__ == "__main__":
    raise SystemExit(main())

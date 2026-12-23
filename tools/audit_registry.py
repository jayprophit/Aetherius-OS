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
    ext_path = ROOT / "docs/audit/MASTER-REGISTRY-EXT-032-072.json"
    ext_n = 0
    if not ext_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-EXT-032-072.json")
    else:
        ed = json.loads(ext_path.read_text(encoding="utf-8"))
        eitems = ed.get("items", [])
        ext_n = len(eitems)
        if ext_n != 1835 or ed.get("entries") != 1835:
            problems.append(f"expected 1835 extension entries, got {ext_n}")
        if len({x["id"] for x in eitems}) != ext_n:
            problems.append("duplicate extension GMR ids")
        esecs = collections.defaultdict(list)
        for x in eitems:
            if x.get("reported_status") not in allowed:
                problems.append("unknown extension status for " + x.get("id", "?"))
            if not x.get("id", "").startswith("GMR-0"):
                problems.append("bad extension id " + x.get("id", "?"))
            esecs[x["section"]].append(int(x["id"].rsplit("-", 1)[1]))
        if len(esecs) != 41:
            problems.append(f"expected 41 extension sections, got {len(esecs)}")
        for sec, nums in esecs.items():
            if sorted(nums) != list(range(1, max(nums) + 1)):
                problems.append(f"extension section {sec} has gaps/duplicates")
    comb_path = ROOT / "docs/audit/MASTER-REGISTRY-v1.1.json"
    comb_n = 0
    if not comb_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-v1.1.json")
    else:
        cd = json.loads(comb_path.read_text(encoding="utf-8"))
        comb_n = len(cd.get("items", []))
        if comb_n != gmr + ext_n or cd.get("entries") != comb_n:
            problems.append(f"combined registry mismatch: {comb_n} vs {gmr}+{ext_n}")
        if len({x["id"] for x in cd.get("items", [])}) != comb_n:
            problems.append("duplicate combined GMR ids")
    os_path = ROOT / "docs/audit/MASTER-REGISTRY-OS-073-126.json"
    os_cats_n = os_innov_n = 0
    if not os_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-OS-073-126.json")
    else:
        od = json.loads(os_path.read_text(encoding="utf-8"))
        cats = od.get("os_categories_detail", [])
        innov = od.get("innovations", [])
        os_cats_n, os_innov_n = len(cats), len(innov)
        if os_cats_n != 40:
            problems.append(f"expected 40 OS categories, got {os_cats_n}")
        if sum(c.get("feature_count", 0) for c in cats) != 1535:
            problems.append("OS 073-112 feature counts do not sum to 1535")
        if os_innov_n != 112:
            problems.append(f"expected 112 OS innovations, got {os_innov_n}")
        if len({x["id"] for x in innov}) != os_innov_n:
            problems.append("duplicate OS innovation ids")
        if any(x.get("reported_status") != "Proposed" for x in innov):
            problems.append("OS innovations must remain Proposed until verified")
    v12_path = ROOT / "docs/audit/MASTER-REGISTRY-v1.2.json"
    v12_n = v12_declared = 0
    if not v12_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-v1.2.json")
    else:
        v12 = json.loads(v12_path.read_text(encoding="utf-8"))
        v12_n = len(v12.get("items", []))
        v12_declared = v12.get("declared_total_entries", 0)
        if v12_n != comb_n + os_innov_n:
            problems.append(f"v1.2 explicit entries {v12_n} != {comb_n}+{os_innov_n}")
        if v12_declared != v12_n + 1535:
            problems.append("v1.2 declared total does not include 1535 pending OS details")
    add_path = ROOT / "docs/audit/MASTER-REGISTRY-EXT-127-400.json"
    add_n = 0
    if not add_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-EXT-127-400.json")
    else:
        ad = json.loads(add_path.read_text(encoding="utf-8"))
        aitems = ad.get("entries_detail", [])
        add_n = len(aitems)
        if add_n != 274 or ad.get("entries") != 274:
            problems.append(f"expected 274 additional entries GMR-127..400, got {add_n}")
        expected_ids = {f"GMR-{i}" for i in range(127, 401)}
        got_ids = {x.get("id") for x in aitems}
        if got_ids != expected_ids:
            problems.append(f"GMR-127..400 id mismatch: missing {sorted(expected_ids-got_ids)[:5]} extra {sorted(got_ids-expected_ids)[:5]}")
        if any(x.get("implementation_status") != "Unverified" for x in aitems):
            problems.append("additional entries must remain Unverified")
    v13_path = ROOT / "docs/audit/MASTER-REGISTRY-v1.3.json"
    v13_n = v13_declared = 0
    if not v13_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-v1.3.json")
    else:
        v13 = json.loads(v13_path.read_text(encoding="utf-8"))
        v13_n = len(v13.get("items", []))
        v13_declared = v13.get("declared_total_entries", 0)
        if v13_n != v12_n + add_n:
            problems.append(f"v1.3 explicit entries {v13_n} != {v12_n}+{add_n}")
        if v13_declared != v13_n + 1535:
            problems.append("v1.3 declared total mismatch")
        if v13.get("categories") != 400:
            problems.append("v1.3 should record 400 numbered entries")
    gen_path = ROOT / "docs/audit/GENESIS-INSPIRATION-REGISTRY-401-425.json"
    gen_cats = gen_caps = gen_refs = 0
    if not gen_path.exists():
        problems.append("missing docs/audit/GENESIS-INSPIRATION-REGISTRY-401-425.json")
    else:
        gd = json.loads(gen_path.read_text(encoding="utf-8"))
        gen_cats = len(gd.get("category_detail", []))
        gen_caps = sum(c.get("capability_count", 0) for c in gd.get("category_detail", []))
        gen_refs = len(gd.get("reference_entries", []))
        if gen_cats != 25 or gen_caps != 321:
            problems.append(f"expected 25 Genesis inspiration categories / 321 capabilities, got {gen_cats}/{gen_caps}")
        if len(gd.get("maturity_levels", [])) != 14:
            problems.append("expected 14 Genesis maturity levels G0-G13")
        if gen_refs < 100:
            problems.append(f"expected reference inspiration entries captured, got {gen_refs}")
    v14_path = ROOT / "docs/audit/MASTER-REGISTRY-v1.4.json"
    v14_n = v14_declared = 0
    if not v14_path.exists():
        problems.append("missing docs/audit/MASTER-REGISTRY-v1.4.json")
    else:
        v14 = json.loads(v14_path.read_text(encoding="utf-8"))
        v14_n = len(v14.get("items", []))
        v14_declared = v14.get("declared_total_entries", 0)
        if v14_n != v13_n + gen_cats:
            problems.append(f"v1.4 explicit entries {v14_n} != {v13_n}+{gen_cats}")
        if v14.get("numbered_entries") != 425:
            problems.append("v1.4 numbered entries should be 425")
    print(json.dumps({"mode": "audit-registry", "ext_candidates": len(ids),
                      "gmr_entries": gmr, "platform_entries": ext_n,
                      "combined_v11_entries": comb_n,
                      "os_categories": os_cats_n, "os_innovations": os_innov_n,
                      "combined_v12_explicit": v12_n, "combined_v12_declared": v12_declared,
                      "additional_entries_127_400": add_n,
                      "combined_v13_explicit": v13_n, "combined_v13_declared": v13_declared,
                      "genesis_inspiration_categories": gen_cats, "genesis_inspiration_capabilities_declared": gen_caps, "genesis_reference_entries": gen_refs,
                      "combined_v14_explicit": v14_n, "combined_v14_declared": v14_declared,
                      "problems": problems}, indent=1))
    return 1 if problems else 0
if __name__ == "__main__":
    raise SystemExit(main())

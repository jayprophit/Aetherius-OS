#!/usr/bin/env python3
"""Headless knowledge projection for Aetherius (Stage 22 Track C).

Generates Obsidian-compatible Markdown notes, JSONL graph nodes/edges and a
GraphML export directly from authoritative JSON registries, plus a durable
pending-synchronisation queue with content digests. Nothing is written back to
Obsidian or Graphify; all generated records are explicitly marked as awaiting
synchronisation until a real sync is verified.

Usage:
    python tools/knowledge_headless.py --repo-root . --out docs/second-brain
"""
from __future__ import annotations
import argparse
import hashlib
import json
import os
import time
import xml.sax.saxutils as sax


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _slug(value):
    return "".join(c if c.isalnum() or c in "-_" else "-" for c in value).strip("-")


def _sha(text):
    return "sha256:" + hashlib.sha256(text.encode("utf-8")).hexdigest()


def _write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def _frontmatter(fields):
    lines = ["---"]
    for k, v in fields.items():
        if isinstance(v, list):
            lines.append(f"{k}:")
            for item in v:
                lines.append(f"  - {item}")
        elif isinstance(v, bool):
            lines.append(f"{k}: {'true' if v else 'false'}")
        elif v is None:
            lines.append(f"{k}: null")
        else:
            lines.append(f"{k}: {json.dumps(v)}")
    lines.append("---")
    return "\n".join(lines)


def generate(repo_root, out_dir):
    findings_path = os.path.join(repo_root, "docs", "security", "audf-findings.v1.json")
    retirement_path = os.path.join(repo_root, "migrations", "retirement", "retirement-register.v1.json")
    findings = _load(findings_path)
    retirement = _load(retirement_path)
    out_dir = os.path.join(repo_root, out_dir)
    notes_dir = os.path.join(out_dir, "notes")
    graph_dir = os.path.join(out_dir, "graph")
    os.makedirs(notes_dir, exist_ok=True)
    os.makedirs(graph_dir, exist_ok=True)
    generated_at = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    nodes = []
    edges = []
    outputs = []

    def emit(path, content):
        rel = os.path.relpath(path, out_dir)
        _write(path, content)
        outputs.append(rel)
        return rel

    def node(node_id, node_type, label, props, note_rel=None):
        nodes.append({"id": node_id, "type": node_type, "label": label,
                      "properties": props, "note": note_rel})

    def edge(src, dst, rel_type, evidence):
        edges.append({"source": src, "relation": rel_type, "target": dst, "evidence": evidence})

    # Work packages (from Aetherius_One registry if available in a merged checkout; here derived from findings)
    for finding in findings["findings"]:
        fid = finding["id"]
        note_name = f"{fid}.md"
        fm = {"id": fid, "type": "audf_finding", "status": finding["status"], "severity": finding["severity"],
              "independent_verification": finding["independent_verification"], "source": "jayprophit/Aetherius-OS",
              "baseline_reproduced": finding["baseline_reproduced"], "synchronisation": "pending_obsidian_graphify_sync"}
        body = [
            _frontmatter(fm),
            f"# {fid} — {finding['title']}",
            "",
            f"- Status: `{finding['status']}` (implementer-reported; independent acceptance `{finding['independent_verification']}`)",
            f"- Severity: `{finding['severity']}`",
            f"- Remediation area: `{finding['remediation_area']}`",
            f"- Regression test: `{finding['regression_test']}`",
            f"- Baseline observation: {finding['baseline_observation']}",
            "",
            "## Remediation summary",
            finding["remediation_summary"],
            "",
            "## Links",
            "- [[AUDINARY-FINDINGS-INDEX]]" if False else "- [[AUDF-FINDINGS-INDEX]]",
            "- [[RETIREMENT-INDEX]]",
            "- [[WPK-H]]" if int(fid.split("-F")[-1]) <= 28 else "- [[WPK-I]]",
            "",
        ]
        note_rel = emit(os.path.join(notes_dir, note_name), "\n".join(body))
        node(fid, "audf_finding", finding["title"], {"status": finding["status"], "severity": finding["severity"]}, note_rel)
        wp = "WPK-H" if int(fid.split("-F")[-1]) <= 28 else "WPK-I"
        edge(fid, wp, "REMEDIATED_BY_WORK_PACKAGE", "audf-findings.v1.json")

    for wp in ("WPK-H", "WPK-I"):
        ids = [f["id"] for f in findings["findings"]
               if (int(f["id"].split("-F")[-1]) <= 28) == (wp == "WPK-H")]
        note_rel = emit(os.path.join(notes_dir, wp + ".md"), "\n".join([
            _frontmatter({"id": wp, "type": "work_package", "synchronisation": "pending_obsidian_graphify_sync"}),
            f"# {wp}",
            "",
            f"- Findings: {', '.join('[[%s]]' % i for i in ids)}",
            "- Registry: `jayprophit/Aetherius_One registry/WORK_PACKAGES.json`",
            "- Independent acceptance: pending",
            "",
        ]))
        node(wp, "work_package", wp, {"findings": len(ids)}, note_rel)

    for repo in retirement["repositories"]:
        rid = repo["id"]
        name = f"{rid}-{_slug(repo['source'].split('/')[-1])}"
        note_rel = emit(os.path.join(notes_dir, name + ".md"), "\n".join([
            _frontmatter({"id": rid, "type": "repository_retirement", "status": repo["status"],
                          "source_repository": repo["source"], "destination_repository": repo["destination"],
                          "synchronisation": "pending_obsidian_graphify_sync"}),
            f"# {rid} — {repo['source']} → {repo['destination']}",
            "",
            f"- Status: `{repo['status']}`",
            f"- Gate summary: `{json.dumps(repo['gate_summary'], sort_keys=True)}`",
            f"- Blockers: {'; '.join(repo['blockers']) if repo['blockers'] else 'none recorded'}",
            "- [[RETIREMENT-INDEX]]",
            "",
            "## Gates",
            "",
        ] + [f"- {g}: {v['result']} — {v['evidence']}" for g, v in repo["gates"].items()] + [""]))
        node(rid, "repository_retirement", repo["source"], {"status": repo["status"], "destination": repo["destination"]}, note_rel)
        edge(rid, "RETIREMENT-INDEX", "DOCUMENTED_IN", "retirement-register.v1.json")

    emit(os.path.join(notes_dir, "AUDF-FINDINGS-INDEX.md"), "\n".join([
        _frontmatter({"id": "AUDF-FINDINGS-INDEX", "type": "index", "synchronisation": "pending_obsidian_graphify_sync"}),
        "# AUDF findings index",
        "",
        f"- Total: {findings['total']}",
        f"- Status counts: `{json.dumps(findings['status_counts'], sort_keys=True)}`",
        "- Independent acceptance: pending (0 verified)",
        "",
    ] + [f"- [[{f['id']}]] — {f['title']} (`{f['severity']}`, `{f['status']}`)" for f in findings["findings"]] + [""]))
    emit(os.path.join(notes_dir, "RETIREMENT-INDEX.md"), "\n".join([
        _frontmatter({"id": "RETIREMENT-INDEX", "type": "index", "synchronisation": "pending_obsidian_graphify_sync"}),
        "# Repository retirement index",
        "",
        f"- Tracked: {retirement['summary']['tracked']}; deleted and verified: {retirement['summary']['deleted_and_verified']}",
        f"- Status counts: `{json.dumps(retirement['summary']['status_counts'], sort_keys=True)}`",
        "",
    ] + [f"- [[{r['id']}-{_slug(r['source'].split('/')[-1])}]] — {r['source']} (`{r['status']}`)" for r in retirement["repositories"]] + [""]))
    node("AUDF-FINDINGS-INDEX", "index", "AUDF findings index", {"total": findings["total"]})
    node("RETIREMENT-INDEX", "index", "Repository retirement index", {"tracked": retirement["summary"]["tracked"]})

    emit(os.path.join(out_dir, "README.md"), "\n".join([
        "# Headless Second Brain projection",
        "",
        f"Generated {generated_at} from authoritative JSON registries by `tools/knowledge_headless.py`.",
        "All notes are Obsidian-compatible and explicitly marked `synchronisation: pending_obsidian_graphify_sync`.",
        "No Obsidian vault or Graphify installation was modified; sync is pending verification.",
        "",
    ]))

    # Graph exports
    with open(os.path.join(graph_dir, "nodes.jsonl"), "w", encoding="utf-8") as f:
        for n in nodes:
            f.write(json.dumps(n, sort_keys=True) + "\n")
    with open(os.path.join(graph_dir, "edges.jsonl"), "w", encoding="utf-8") as f:
        for e in edges:
            f.write(json.dumps(e, sort_keys=True) + "\n")
    gml = ['<?xml version="1.0" encoding="UTF-8"?>', '<graphml xmlns="http://graphml.graphdrawing.org/xmlns">',
           '  <graph id="aetherius" edgedefault="directed">']
    for n in nodes:
        gml.append('    <node id="%s"><data key="type">%s</data><data key="label">%s</data></node>'
                   % (sax.escape(n["id"]), sax.escape(n["type"]), sax.escape(str(n["label"]))))
    for i, e in enumerate(edges):
        gml.append('    <edge id="e%d" source="%s" target="%s"><data key="relation">%s</data></edge>'
                   % (i, sax.escape(e["source"]), sax.escape(e["target"]), sax.escape(e["relation"])))
    gml += ["  </graph>", "</graphml>", ""]
    emit(os.path.join(graph_dir, "graph.graphml"), "\n".join(gml))
    outputs.extend(["graph/nodes.jsonl", "graph/edges.jsonl"])

    # Pending sync queue with content digests
    queue = []
    for rel in sorted(set(outputs)):
        path = os.path.join(out_dir, rel)
        with open(path, encoding="utf-8") as f:
            content = f.read()
        queue.append({"path": rel, "sha256": _sha(content), "bytes": len(content.encode("utf-8")),
                      "target": "obsidian" if rel.startswith("notes/") or rel == "README.md" else "graphify",
                      "status": "pending_obsidian_graphify_sync"})
    queue_doc = {"schema": "aetherius.knowledge-sync-queue/v1", "generated_at": generated_at,
                 "source_registries": ["docs/security/audf-findings.v1.json",
                                       "migrations/retirement/retirement-register.v1.json"],
                 "sync_verified": False, "items": queue}
    _write(os.path.join(out_dir, "sync-queue.json"), json.dumps(queue_doc, indent=2, sort_keys=True) + "\n")
    return {"notes": len([q for q in queue if q["target"] == "obsidian"]),
            "graph_items": len([q for q in queue if q["target"] == "graphify"]),
            "nodes": len(nodes), "edges": len(edges), "queue_items": len(queue), "generated_at": generated_at}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--out", default="docs/second-brain")
    args = parser.parse_args()
    summary = generate(args.repo_root, args.out)
    print(json.dumps(summary, sort_keys=True))


if __name__ == "__main__":
    main()

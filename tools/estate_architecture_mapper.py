"""Map the structured estate (apps, tools, tests, registries, imports, kernel)
to the 17 architecture layers and report evidence coverage (stdlib only).

Maps structural artefacts to layers; does not equate a file/registry row with
implemented or independently verified functionality.
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from tools.architecture_registry import LAYERS, DEPLOYMENT_PROFILES, NAMESPACE_LAYERS

TOOL_LAYER_RULES: list[tuple[tuple[str, ...], str]] = [
    (("os_kernel_sim",), "kernel"),
    (("mesh_network", "smart_network", "communication_service", "private_message_service", "cross_chain_consensus_sim"), "networking_and_distributed_computing"),
    (("private_nostr_envelope", "governance_policy", "onboarding_network_id"), "security_privacy_sovereignty"),
    (("generative_protocols", "ai_model_registry"), "aetherius_one_ai_intelligence"),
    (("resource_fabric",), "system_services"),
]

def classify_tool(name: str) -> str:
    for prefixes, layer in TOOL_LAYER_RULES:
        if any(name.startswith(p) or p in name for p in prefixes):
            return layer
    if name in ("architecture_registry", "ecosystem_governance", "audit_registry", "verify_fork_intake", "verify_research_registers", "estate_architecture_mapper"):
        return "security_privacy_sovereignty"
    return "system_services"


def count_test_defs(path: Path) -> int:
    if not path.exists():
        return 0
    text = path.read_text(errors="replace")
    return len(re.findall(r"(?m)^\s*(?:async\s+)?def test_|^\s*it\s*\(|^\s*test\s*\(", text))


def scan(root: Path) -> dict[str, Any]:
    apps = []
    apps_root = root / "apps"
    if apps_root.is_dir():
        for d in sorted(p for p in apps_root.iterdir() if p.is_dir()):
            pkg = d / "package.json"
            if not pkg.exists():
                continue
            name = None
            try:
                name = json.loads(pkg.read_text()).get("name")
            except Exception:
                pass
            tests = sorted((d / "tests").glob("*.test.ts")) if (d / "tests").is_dir() else []
            tc = sum(count_test_defs(t) for t in tests)
            layer = "store_and_application_ecosystem"
            if "athletics" in d.name or "health" in d.name or "medical" in d.name or "research" in d.name:
                layer = "scientific_engineering_stack"
            elif "platform" in d.name or "service" in d.name or "identity" in d.name or "ledger" in d.name:
                layer = "system_services"
            elif "network" in d.name or "messaging" in d.name or "meeting" in d.name:
                layer = "networking_and_distributed_computing"
            apps.append({"id": d.name, "package": name, "layer": layer, "test_files": [str(t.relative_to(root)) for t in tests], "test_cases": tc})

    tools = []
    tests_root = root / "tests"
    for p in sorted((root / "tools").glob("*.py")) if (root / "tools").is_dir() else []:
        t = tests_root / f"test_{p.stem}.py"
        tools.append({"id": p.stem, "file": str(p.relative_to(root)), "layer": classify_tool(p.stem),
                      "test_file": str(t.relative_to(root)) if t.exists() else None,
                      "test_cases": count_test_defs(t) if t.exists() else 0})

    imported = []
    legacy = root / "legacy-imports"
    if legacy.is_dir():
        for d in sorted(p for p in legacy.iterdir() if p.is_dir()):
            m = d / "_ABSORPTION.json"
            if m.exists():
                try:
                    md = json.loads(m.read_text())
                    imported.append({"id": d.name, "files": md.get("files_imported"), "license": md.get("license"), "layer": "system_services"})
                except Exception:
                    imported.append({"id": d.name, "files": None, "license": None, "layer": "system_services"})

    kernel_tests = sorted((root / "kernel" / "compute" / "tests").glob("test_*.py")) if (root / "kernel" / "compute" / "tests").is_dir() else []
    py_tests = sorted(tests_root.glob("test_*.py")) if tests_root.is_dir() else []
    registries = []
    audit_dir = root / "docs" / "audit"
    if audit_dir.is_dir():
        for name in ("MASTER-REGISTRY-v1.0.json", "MASTER-REGISTRY-EXT-032-072.json", "MASTER-REGISTRY-OS-073-126.json",
                     "MASTER-REGISTRY-EXT-127-400.json", "GENESIS-INSPIRATION-REGISTRY-401-425.json", "MASTER-REGISTRY-v1.4.json"):
            p = audit_dir / name
            if p.exists():
                registries.append({"file": str(p.relative_to(root)), "bytes": p.stat().st_size, "layer": "security_privacy_sovereignty"})

    layer_stats: dict[str, dict[str, int]] = {lid: {"components": 0, "test_files": 0, "test_cases": 0} for lid, _ in LAYERS}
    for a in apps:
        layer_stats[a["layer"]]["components"] += 1
        layer_stats[a["layer"]]["test_files"] += len(a["test_files"])
        layer_stats[a["layer"]]["test_cases"] += a["test_cases"]
    for t in tools:
        layer_stats[t["layer"]]["components"] += 1
        layer_stats[t["layer"]]["test_files"] += 1 if t["test_file"] else 0
        layer_stats[t["layer"]]["test_cases"] += t["test_cases"]
    layer_stats["physical_and_virtual_hardware"]["components"] += len(imported)
    layer_stats["kernel"]["components"] += len(list((root / "kernel" / "compute" / "aetherius_kernel").glob("*.py"))) if (root / "kernel" / "compute" / "aetherius_kernel").is_dir() else 0
    layer_stats["kernel"]["test_files"] += len(kernel_tests)
    layer_stats["kernel"]["test_cases"] += sum(count_test_defs(t) for t in kernel_tests)

    return {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "scope": "STRUCTURAL_MAPPING_ONLY_NOT_FEATURE_COMPLETION",
        "totals": {"apps": len(apps), "tools": len(tools), "legacy_imports": len(imported),
                   "python_test_files": len(py_tests), "python_test_cases": sum(count_test_defs(t) for t in py_tests),
                   "kernel_test_files": len(kernel_tests), "kernel_test_cases": sum(count_test_defs(t) for t in kernel_tests),
                   "registries": len(registries)},
        "layers": layer_stats,
        "uncovered_layers": [k for k, v in layer_stats.items() if v["components"] == 0 and v["test_files"] == 0],
        "deployment_profiles": list(DEPLOYMENT_PROFILES),
        "namespaces": list(NAMESPACE_LAYERS.keys()),
        "apps": apps,
        "tools": tools,
        "legacy_imports": imported,
        "registries": registries,
    }


def render_markdown(data: dict[str, Any]) -> str:
    md = ["# Estate → Aetherius architecture map", "",
          f"**Generated:** {data['generated_at']} · **Scope:** `{data['scope']}`", "",
          "> This maps structural artefacts to the 17 architecture layers. A mapped file, registry row or test does **not** establish implemented/independently verified feature completion. Audit metrics remain separate.", "",
          "## Totals", "",
          f"- Apps: {data['totals']['apps']}",
          f"- Tools: {data['totals']['tools']}",
          f"- Legacy imports: {data['totals']['legacy_imports']}",
          f"- Python test files / cases: {data['totals']['python_test_files']} / {data['totals']['python_test_cases']}",
          f"- Kernel test files / cases: {data['totals']['kernel_test_files']} / {data['totals']['kernel_test_cases']}",
          f"- Registry artefacts: {data['totals']['registries']}", "",
          "## Layer coverage", "", "| Layer | Components | Test files | Test cases |", "|---|---:|---:|---:|"]
    for lid, _ in LAYERS:
        s = data["layers"][lid]
        md.append(f"| `{lid}` | {s['components']} | {s['test_files']} | {s['test_cases']} |")
    md += ["", "## Uncovered / unpopulated structural layers", ""]
    md += [f"- `{x}`" for x in data["uncovered_layers"]] or ["None in structural scan."]
    md += ["", "## Honest interpretation", "",
           "- Layer coverage counts files/apps/tools, not completed capabilities.",
           "- The 620/620 acceptance target and historical audit figures remain separate.",
           "- Layers with 0 components require actual implementation work; they are listed above rather than filled with phantom entries."]
    return "\n".join(md) + "\n"


def main() -> int:
    data = scan(ROOT)
    out = ROOT / "docs" / "architecture-map"
    out.mkdir(parents=True, exist_ok=True)
    (out / "ESTATE-ARCHITECTURE-MAP.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")
    (out / "ESTATE-ARCHITECTURE-MAP.md").write_text(render_markdown(data))
    print(json.dumps({"layers": len(data["layers"]), "apps": data["totals"]["apps"], "tools": data["totals"]["tools"],
                      "uncovered_layers": data["uncovered_layers"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

"""HarmonyOS ecosystem reference baseline mapped to Aetherius OS architecture.

Owner-supplied HarmonyOS/OpenHarmony/EMUI/HMS/ArkUI/ArkTS/HDF inventory.
Reference baseline only: NOT implementation or HarmonyOS parity.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

PLATFORM_ENTRIES = [
    "HarmonyOS", "HarmonyOS NEXT", "OpenHarmony", "EMUI", "HarmonyOS PC", "HarmonyOS for tablets",
    "HarmonyOS for wearables", "HarmonyOS Smart Cockpit", "HarmonyOS Connect", "Huawei Mobile Services (HMS)",
    "ArkUI", "ArkTS", "Ark Compiler",
]

LEARN_FROM_HARMONY = [
    "distributed_communication_fabric", "universal_device_capability_registry", "cross_device_application_continuity",
    "distributed_hardware_abstraction", "adaptive_application_framework", "distributed_data_management",
    "atomic_services", "unified_device_trust", "modular_operating_system_deployment", "integrated_intelligent_services",
]

BEYOND_HARMONYOS = [
    "Distributed CPU computing", "Distributed GPU computing", "Distributed NPU computing", "Distributed memory research",
    "Hybrid local and cloud computing", "Offline-first operation", "Universal Agent Bridge", "Multi-agent orchestration",
    "Native local AI models", "Autonomous engineering environment", "Universal application compatibility",
    "WebAssembly runtime", "Container runtime", "Virtual machine manager", "Browser-based OS interface",
    "Decentralised identity", "Peer-to-peer networking", "Nostr integration", "Federated services",
    "Personal knowledge graph", "Semantic filesystem", "Versioned filesystem", "Universal automation engine",
    "Robotics framework", "Digital twins", "Scientific computing", "Quantum computing interfaces",
    "Ternary computing research", "Energy-aware scheduling", "Universal accessibility engine", "User-owned data vault",
    "AI action auditing", "Resource and budget governance", "Emergency agent shutdown", "Universal marketplace",
]

RESEARCH_RESOURCES = [
    "HarmonyOS architecture", "Huawei Developer", "OpenHarmony", "OpenHarmony source code", "ArkUI",
    "Developer best practices", "Developer kit availability", "AppGallery", "Huawei Cloud", "MindSpore", "Huawei support",
]

REGISTRY_FIELDS = [
    "Capability ID", "Parent subsystem", "Capability name", "Description", "Source platform", "Source evidence",
    "Target devices", "Target environments", "Dependencies", "Security requirements", "Privacy requirements",
    "Offline capability", "Implementation status", "Test status", "Independent verification", "Known limitations",
    "Performance requirements", "Acceptance criteria", "Version history",
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("HOS-01", "HarmonyOS operating system ecosystem", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-02", "Native applications and system utilities", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-03", "Complete settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-04", "HarmonyOS system architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("HOS-05", "Distributed computing and Super Device architecture", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("HOS-06", "Application development architecture", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("HOS-07", "HarmonyOS developer kits and APIs", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("HOS-08", "Artificial intelligence and intelligent computing", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("HOS-09", "Security architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("HOS-10", "Filesystem, database and data management", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-11", "Graphics, multimedia and user experience", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-12", "Tablet-specific functionality", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-13", "Smartphone-specific functionality", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-14", "Computer and desktop functionality", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-15", "Wearable operating system", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-16", "Smart television and entertainment systems", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-17", "Automotive operating system", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-18", "Smart home, IoT and embedded systems", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("HOS-19", "Cloud infrastructure and Huawei Mobile Services", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-20", "Enterprise, government and industrial capabilities", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-21", "Third-party application ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-22", "Technologies Aetherius OS should learn from HarmonyOS", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-23", "Capabilities to consider beyond HarmonyOS", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("HOS-24", "Official research and development resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("HOS-25", "Recommended Aetherius OS requirements registry", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 25 or len(set(ids)) != 25:
        problems.append("expected 25 unique HarmonyOS sections")
    if len(PLATFORM_ENTRIES) != 13:
        problems.append("expected 13 platform/technology entries")
    if len(LEARN_FROM_HARMONY) != 10:
        problems.append("expected 10 learn-from patterns")
    if len(BEYOND_HARMONYOS) != 35:
        problems.append(f"expected 35 beyond-Harmony capabilities, got {len(BEYOND_HARMONYOS)}")
    if len(RESEARCH_RESOURCES) != 11:
        problems.append("expected 11 research resources")
    if len(REGISTRY_FIELDS) != 19:
        problems.append("expected 19 registry fields")
    for sid, title, layer, ns, owner, status in SECTIONS:
        if layer not in layers:
            problems.append(f"{sid}: unknown layer {layer}")
        if ns not in NAMESPACE_LAYERS:
            problems.append(f"{sid}: unknown namespace {ns}")
        elif NAMESPACE_LAYERS[ns] != layer:
            problems.append(f"{sid}: namespace {ns} maps to {NAMESPACE_LAYERS[ns]}, not {layer}")
        if status not in VALID_STATUS:
            problems.append(f"{sid}: invalid status")
        if not title.strip() or not owner.strip():
            problems.append(f"{sid}: missing title/owner")
    if problems:
        raise ValueError("; ".join(problems))
    return {"sections": len(SECTIONS), "platform_entries": len(PLATFORM_ENTRIES), "learn_patterns": len(LEARN_FROM_HARMONY),
            "beyond_harmony_capabilities": len(BEYOND_HARMONYOS), "research_resources": len(RESEARCH_RESOURCES),
            "registry_fields": len(REGISTRY_FIELDS), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a HarmonyOS parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# HarmonyOS ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No HarmonyOS/OpenHarmony parity or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Platform/technology entries: {v['platform_entries']} · Learn-from patterns: {v['learn_patterns']} · Beyond-Harmony capabilities: {v['beyond_harmony_capabilities']} · Research resources: {v['research_resources']} · Registry fields: {v['registry_fields']}", "",
          "## Platform and technology entries", "", ", ".join(PLATFORM_ENTRIES), "",
          "Architecture references include HDF driver framework, system ability services and ArkUI/ArkTS/Ark Compiler.", "",
          "## Section crosswalk", "", "| Ref ID | HarmonyOS inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Learn-from-Harmony patterns", "", ", ".join(f"`{x}`" for x in LEARN_FROM_HARMONY), "",
           "## Beyond-Harmony proposals", "", ", ".join(BEYOND_HARMONYOS), "",
           "## Recommended registry fields", "", ", ".join(REGISTRY_FIELDS), "",
           "## Explicit limitations", "",
           "- Mapping is reference/capability inventory only; HarmonyOS/OpenHarmony/EMUI/HMS features are not claimed implemented.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local prototypes (kernel/HAL simulation, distributed/mesh networking simulation, dev workspace, AI registry/protocols, security/governance tooling) — not parity.",
           "- HarmonyOS editions, Android-compatibility differences and native HarmonyOS NEXT are distinct; no universal compatibility claim is made.",
           "- Proprietary Huawei services/kits and hardware-linked capabilities are reference only.",
           "- Proposed distributed CPU/GPU/NPU/memory research beyond HarmonyOS is research direction, not working pooled compute."]
    return "\n".join(md) + "\n"


__all__ = ["PLATFORM_ENTRIES", "LEARN_FROM_HARMONY", "BEYOND_HARMONYOS", "RESEARCH_RESOURCES", "REGISTRY_FIELDS", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]

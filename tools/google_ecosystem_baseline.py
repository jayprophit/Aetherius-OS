"""Google ChromeOS, Android and wider Google ecosystem reference baseline.

Owner-supplied inventory mapped to Aetherius layers/namespaces/owners.
Reference baseline only: NOT implementation or parity. ChromeOS/Android both
use Linux-based cores but have different frameworks; Fuchsia uses Zircon.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

PLATFORMS = [
    "ChromeOS", "ChromeOS Flex", "ChromiumOS", "Android", "Android for tablets", "Android for foldables",
    "Android Go", "Android Automotive OS", "Android Auto", "Android TV", "Google TV", "Wear OS",
    "Android XR", "Fuchsia", "Google Cast", "Google Nest platform", "Google Play", "Chrome browser platform",
    "Progressive Web Apps", "Google Cloud", "Google Workspace", "Google Home",
]

PROPOSED_AOS_G = [f"AOS-G-{i:03d}" for i in range(1, 101)]

RESEARCH_SOURCES = [
    "Google Products", "ChromiumOS", "ChromeOS Help", "Android Open Source Project", "Android Developers",
    "Chromium Project", "Chrome for Developers", "Fuchsia Documentation", "Google Cloud Documentation",
    "Firebase Documentation", "Google Workspace Developers", "Google AI", "Google DeepMind", "Google Research",
    "Google Quantum AI", "TensorFlow", "Flutter", "Google Home Developers", "Google Maps Platform",
    "Kubernetes", "Kaggle",
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("GOOG-01", "Google operating systems and platforms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-02", "Core operating system applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-03", "Desktop environment and graphical interface", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-04", "Communication applications and mechanisms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-05", "Office, productivity and collaboration", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-06", "Artificial intelligence and intelligent assistants", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-07", "Internet, search and information services", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-08", "Entertainment, gaming and media", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-09", "Education, research and learning", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-10", "Financial, commercial and business applications", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-11", "Health, fitness and wellbeing", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-12", "Mapping, navigation and transportation", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-13", "ChromeOS system settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-14", "Android smartphone and tablet settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-15", "Display, graphics and visual settings", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-16", "Audio, voice and input settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-17", "Accessibility systems", "ui_ux", "ACC", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-18", "Kernel and hardware abstraction", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-19", "Android system architecture", "universal_runtime", "RUN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-20", "ChromeOS system architecture", "universal_runtime", "RUN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-21", "Application execution and compatibility", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-22", "File systems and storage infrastructure", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-23", "Security architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-24", "Network and connectivity mechanisms", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-25", "Cross-device continuity", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-26", "Developer applications and frameworks", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("GOOG-27", "Advanced settings and debugging", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-28", "Chrome browser configuration and infrastructure", "universal_runtime", "RUN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-29", "Plugins, extensions and modularity", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-30", "Google Cloud services", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-31", "Firebase mobile and web infrastructure", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-32", "Supported hardware categories", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-33", "Hardware management mechanisms", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-34", "Smart-home and IoT applications", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-35", "Automotive computing", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-36", "Extended reality and spatial computing", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-37", "Enterprise and educational administration", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-38", "Updates, recovery and system maintenance", "system_services", "REL", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-39", "Google research technologies", "scientific_engineering_stack", "SCI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-40", "Discontinued or superseded Google technologies", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-41", "Unified operating system capabilities AOS-G-001–020", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GOOG-42", "Integrated AI operating system capabilities AOS-G-021–045", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("GOOG-43", "Unified commercial and social ecosystem AOS-G-046–075", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GOOG-44", "Scientific, engineering and sustainability AOS-G-076–100", "scientific_engineering_stack", "SCI", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GOOG-45", "Recommended project responsibilities", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-46", "Official research and technical reference sources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GOOG-47", "Master inventory coverage", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 47 or len(set(ids)) != 47:
        problems.append("expected 47 unique Google sections")
    if len(PLATFORMS) != 22 or len(set(PLATFORMS)) != 22:
        problems.append("expected 22 unique Google platforms")
    if len(PROPOSED_AOS_G) != 100:
        problems.append("expected 100 AOS-G proposals")
    if len(RESEARCH_SOURCES) != 21 or len(set(RESEARCH_SOURCES)) != 21:
        problems.append("expected 21 research sources")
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
    return {"sections": len(SECTIONS), "platforms": len(PLATFORMS), "aos_g_proposals": len(PROPOSED_AOS_G), "research_sources": len(RESEARCH_SOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Google/ChromeOS/Android parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Google ChromeOS, Android & Google ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Google/ChromeOS/Android parity or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Platforms: {v['platforms']} · Proposed AOS-G capabilities: {v['aos_g_proposals']} · Research sources: {v['research_sources']}", "",
          "## Platforms", "", ", ".join(PLATFORMS), "",
          "## Section crosswalk", "", "| Ref ID | Google inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Proposed AOS-G capability IDs (provisional, not canonical replacements)", "",
           "`AOS-G-001` … `AOS-G-100` (20 unified OS, 25 AI, 30 commercial/social, 25 scientific/engineering/sustainability).", "",
           "## Explicit limitations", "",
           "- Reference/inventory mapping only, not evidence that ChromeOS, Android, Firebase, Google Cloud or Gemini features are implemented.",
           "- ChromeOS and Android share Linux-based foundations but differ in frameworks; Fuchsia uses Zircon — no single-runtime claim is made.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local prototypes (communication/calls simulation, AI registry/protocols, kernel/HAL simulation, security/governance tooling, networking/mesh simulation, IDE workspace, cross-device simulation) — not parity.",
           "- Proposed AOS-G-001–100 and project responsibility assignments require reconciliation with existing canonical requirement IDs.",
           "- Optional/hardware/region/edition-dependent services and discontinued products are reference only."]
    return "\n".join(md) + "\n"


__all__ = ["PLATFORMS", "PROPOSED_AOS_G", "RESEARCH_SOURCES", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]

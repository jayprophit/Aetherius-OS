"""Apple ecosystem reference baseline mapped to Aetherius architecture.

Owner-supplied Apple inventory (macOS/iOS/iPadOS/watchOS/tvOS/visionOS/HomePod/
embedded/iCloud/CarPlay/CarPlay Ultra) captured as a *reference baseline*.
Mapping a section to an owner/layer is NOT implementation or parity.
"""
from __future__ import annotations

from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

PLATFORMS = ["macOS", "iOS", "iPadOS", "watchOS", "tvOS", "visionOS", "HomePod software", "embedded firmware", "iCloud", "CarPlay", "CarPlay Ultra"]

# source-derived counts of first-party application rows by inventory sub-table
APP_GROUP_COUNTS = {
    "1.1_core_os_apps": 49,
    "1.2_office_productivity": 13,
    "1.3_professional_creative": 11,
    "1.4_entertainment_media": 12,
    "1.5_development_technical": 22,
    "1.6_commercial_admin": 11,
    "1.7_macos_system_utilities": 29,
}

# (section id, Apple inventory section, architecture layer, namespace, proposed Aetherius owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("APPLE-01", "Apple first-party applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-02", "Complete operating system settings and configurations", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-03", "Security, privacy and cybersecurity", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-04", "Artificial intelligence and intelligent assistance", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("APPLE-05", "Cross-device interoperability and Continuity", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-06", "Cloud computing and online infrastructure", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-07", "Communications and social interaction", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("APPLE-08", "E-commerce, payments and digital identity", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-09", "Education and e-learning", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-10", "Health, fitness and wellbeing", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-11", "Navigation, transport and automotive systems", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-12", "Photography, video, audio and multimedia mechanisms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-13", "Smart home, IoT and connected devices", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-14", "Gaming infrastructure", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-15", "Accessibility and assistive technology", "ui_ux", "ACC", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-16", "Parental controls and family governance", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-17", "Automation, scripting and extensibility", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-18", "Enterprise and professional device administration", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-19", "Operating system kernel and foundational architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("APPLE-20", "Developer frameworks, APIs and SDKs", "development_environment", "IDE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-21", "Virtualisation, emulation and compatibility", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-22", "Backup, restoration and disaster recovery", "system_services", "REL", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-23", "Hardware and sensor integration", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-24", "Application distribution and software lifecycle", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-25", "Other Apple ecosystem capabilities", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-26", "Legacy Apple technologies worth studying", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-27", "Capabilities Aetherius OS could incorporate beyond Apple", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("APPLE-28", "Recommended feature registry structure", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("APPLE-29", "Official research and reference sources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 29 or len(set(ids)) != 29:
        problems.append("expected 29 unique Apple reference sections")
    for sid, title, layer, ns, owner, status in SECTIONS:
        if layer not in layers:
            problems.append(f"{sid}: unknown layer {layer}")
        if ns not in NAMESPACE_LAYERS:
            problems.append(f"{sid}: unknown namespace {ns}")
        if NAMESPACE_LAYERS.get(ns) != layer:
            problems.append(f"{sid}: namespace {ns} maps to {NAMESPACE_LAYERS.get(ns)}, not {layer}")
        if status not in VALID_STATUS:
            problems.append(f"{sid}: invalid status")
        if not owner.strip() or not title.strip():
            problems.append(f"{sid}: missing owner/title")
    if sum(APP_GROUP_COUNTS.values()) != 147:
        problems.append("app group counts should total 147 from supplied tables")
    if problems:
        raise ValueError("; ".join(problems))
    return {"sections": len(SECTIONS), "platforms": len(PLATFORMS), "first_party_app_rows": sum(APP_GROUP_COUNTS.values()), "problems": []}


def catalog() -> list[dict[str, str]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status,
             "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    from collections import Counter
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "All sections are reference/inventory mappings, not a parity claim, unless specific implementation evidence is separately recorded in the governance registry.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Apple ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Apple parity or implementation completion is claimed.**", "",
          f"Platforms covered: {', '.join(PLATFORMS)}. First-party Apple application rows captured: {v['first_party_app_rows']} across 7 groups. Inventory sections: 29.", "",
          "## Application groups (source row counts)", "", "| Group | Rows |", "|---|---:|"]
    for k, n in APP_GROUP_COUNTS.items():
        md.append(f"| `{k}` | {n} |")
    md += ["", "## Section crosswalk", "", "| Ref ID | Apple inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Explicit limitations", "",
           "- This is a baseline/reference mapping, not a claim that Aetherius OS implements Apple features.",
           "- Apple private binaries, undocumented internals and hardware-dependent features are not reproduced.",
           "- Each capability still needs its own permanent requirement ID, acceptance criteria, implementation evidence and independent verification.",
           "- `PARTIAL_LOCAL_ANALOGUE` identifies only rough local analogues (e.g. messaging/calls simulation, kernel/HAL simulation, AI orchestration modules), not feature parity.",
           "- Apple feature parity items are gaps until implemented and verified under the ecosystem governance registry."]
    return "\n".join(md) + "\n"


__all__ = ["PLATFORMS", "APP_GROUP_COUNTS", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]

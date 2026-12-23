"""Microsoft ecosystem reference baseline mapped to Aetherius OS architecture.

Owner-supplied Microsoft inventory: Windows/mobile/embedded/server/cloud/Azure/
Xbox/Microsoft 365/Copilot/GitHub/enterprise/library/historical technologies.
Mapping a section is NOT implementation or parity.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

PLATFORMS = [
    "Windows 11", "Windows 10", "Windows Server", "Windows Enterprise", "Windows Education",
    "Windows Pro", "Windows Home", "Windows Pro for Workstations", "Windows IoT Enterprise",
    "Windows IoT Core", "Windows LTSC", "Windows on ARM", "Windows PE", "Windows RE",
    "Windows 365", "Azure Virtual Desktop", "Windows Phone", "Windows 10 Mobile", "Windows Mobile",
    "Windows CE", "Windows RT", "Windows Embedded", "Windows Mixed Reality", "Windows Holographic",
    "Xbox System Software", "Azure Linux", "Azure Sphere OS", "SONiC", "MS-DOS",
]

BEYOND_MICROSOFT_EXTENSIONS = [f"EXT-{i:03d}" for i in range(1, 51)]

# Proposed requirement prefixes from inventory section 39 (reconciliation required; not allocated)
PROPOSED_PREFIXES = [
    "AOS-KRN", "AOS-BOT", "AOS-HAL", "AOS-DRV", "AOS-MEM", "AOS-FS", "AOS-STO", "AOS-NET",
    "AOS-SEC", "AOS-IDN", "AOS-PRV", "AOS-UI", "AOS-UX", "AOS-ACC", "AOS-CFG", "AOS-SVC",
    "AOS-APP", "AOS-PKG", "AOS-EXT", "AOS-API", "AOS-VRT", "AOS-CMP", "AOS-DEV", "AOS-AI",
    "AOS-AGT", "AOS-AUT", "AOS-CLD", "AOS-EDG", "AOS-IOT", "AOS-ROB", "AOS-QNT", "AOS-TRN",
    "AOS-MOB", "AOS-TAB", "AOS-WEB", "AOS-WEA", "AOS-ENT", "AOS-FIN", "AOS-COM", "AOS-EDU",
    "AOS-SOC", "AOS-JOB", "AOS-GAM", "AOS-MED", "AOS-HLT", "AOS-SCI", "AOS-ENG", "AOS-DEC",
    "AOS-BCN", "AOS-SUS", "AOS-BKP", "AOS-REC", "AOS-MON", "AOS-TST", "AOS-GOV", "AOS-LIC",
    "AOS-UPD", "AOS-RND",
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("MS-01", "Microsoft operating systems and platforms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-02", "Native Windows applications and utilities", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-03", "Microsoft productivity and office applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-04", "Microsoft mobile and tablet ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-05", "Complete Windows Settings hierarchy", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-06", "Control Panel and traditional configurations", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-07", "Advanced administrative and diagnostic tools", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-08", "Command-line applications and system commands", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-09", "Windows kernel and operating system architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("MS-10", "Memory, storage and file systems", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-11", "Desktop environment and graphical interfaces", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-12", "Security, privacy and identity architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("MS-13", "Background system services", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-14", "Networking and communications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("MS-15", "Hardware and device management", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-16", "Graphics, audio, video and multimedia engines", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-17", "Virtualisation, containers and compatibility", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-18", "Artificial intelligence ecosystem", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("MS-19", "Software development ecosystem", "development_environment", "IDE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-20", "Microsoft PowerToys", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-21", "Sysinternals advanced utilities", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-22", "Application marketplace and distribution", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-23", "Plugins, extensions and interoperability", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-24", "Enterprise, server and infrastructure ecosystem", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-25", "Microsoft Azure cloud ecosystem", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-26", "Business, financial and commercial applications", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-27", "Education, research and scientific computing", "scientific_engineering_stack", "SCI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-28", "Gaming and entertainment ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-29", "Social media, communication and employment", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-30", "Cross-device continuity mechanisms", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-31", "Microsoft Surface and hardware ecosystem", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-32", "Internet of Things, edge computing and industrial systems", "networking_and_distributed_computing", "NET", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-33", "Historical Microsoft technologies", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-34", "Backup, recovery and disaster management", "system_services", "REL", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-35", "Licensing, governance and commercial mechanisms", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-36", "Operating system automation mechanisms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-37", "Overall Microsoft ecosystem architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-38", "Areas Microsoft does not comprehensively unify (EXT-001–050)", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("MS-39", "Recommended Aetherius OS requirements classification", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("MS-40", "Official Microsoft reference libraries", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 40 or len(set(ids)) != 40:
        problems.append("expected 40 unique Microsoft sections")
    if len(PLATFORMS) != 29 or len(set(PLATFORMS)) != 29:
        problems.append("expected 29 unique platforms")
    if BEYOND_MICROSOFT_EXTENSIONS != [f"EXT-{i:03d}" for i in range(1, 51)]:
        problems.append("EXT list mismatch")
    if len(PROPOSED_PREFIXES) != 58 or len(set(PROPOSED_PREFIXES)) != 58:
        problems.append(f"expected 58 unique prefixes, got {len(PROPOSED_PREFIXES)}")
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
    return {"sections": len(SECTIONS), "platforms": len(PLATFORMS), "beyond_microsoft_extensions": len(BEYOND_MICROSOFT_EXTENSIONS), "proposed_prefixes": len(PROPOSED_PREFIXES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Microsoft ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Microsoft parity or implementation completion is claimed.**", "",
          f"Platforms captured: {v['platforms']}. Inventory sections: {v['sections']}. Beyond-Microsoft extensions: {v['beyond_microsoft_extensions']} (EXT-001–EXT-050). Proposed prefix families: {v['proposed_prefixes']} (reconciliation required).", "",
          "## Section crosswalk", "", "| Ref ID | Microsoft inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Proposed requirement prefixes (not allocated)", "", ", ".join(f"`{p}`" for p in PROPOSED_PREFIXES), "",
           "## Explicit limitations", "",
           "- This is a reference/capability inventory map, not evidence that Windows or Microsoft capabilities are implemented.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local analogues (kernel/HAL simulation, security/governance tooling, networking/mesh simulations, AI registry/protocol modules).",
           "- Existing permanent requirement IDs must be reconciled before using the proposed AOS-* prefixes; no duplicate registry was created.",
           "- Microsoft private binaries, undocumented internals and hardware-only features are not reproduced.",
           "- Capabilities outside Microsoft (EXT-001–EXT-050) are proposed extensions, not implemented features."]
    return "\n".join(md) + "\n"


__all__ = ["PLATFORMS", "BEYOND_MICROSOFT_EXTENSIONS", "PROPOSED_PREFIXES", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]

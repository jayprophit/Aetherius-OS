"""Linux ecosystem reference baseline mapped to Aetherius OS architecture.

Owner-supplied Linux inventory: distributions, desktops/mobile, kernel, boot,
services, settings, apps, dev ecosystem, package managers, virtualisation,
storage, security, AI, automation, servers, hardware/IoT, command line,
extensions and experimental computing.

Reference mapping only: NOT implementation or Linux parity.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

DISTRIBUTION_CATEGORIES = [
    "general_desktop", "advanced_desktop", "user_friendly_desktop", "enterprise", "mobile", "gaming",
    "security", "privacy", "lightweight", "declarative", "atomic_immutable", "cloud_containers",
    "embedded", "single_board", "multimedia", "automotive", "scientific_hpc", "education", "related_linux_kernel",
]

ARCHITECTURAL_DOMAINS = [
    "native_os", "universal_runtime", "aetherius_one", "genesis", "agent_bridge", "ide_workspace",
    "application_ecosystem", "device_ecosystem", "data_infrastructure", "security_infrastructure",
    "advanced_computing", "continuous_improvement",
]

RESEARCH_REGISTRIES = [
    "Linux Kernel Documentation", "Kernel.org", "ArchWiki application inventory", "ArchWiki system administration",
    "GNU software directory", "GNOME Applications", "KDE Applications", "Plasma Mobile", "Ubuntu Touch",
    "Flathub", "Snapcraft", "Debian Packages", "Fedora Packages", "Freedesktop.org", "Wayland", "systemd",
    "Yocto Project", "Buildroot", "Linux Foundation", "CNCF", "ROS", "Awesome Selfhosted",
]

BEYOND_LINUX_EXTENSIONS = [f"EXT-{i:03d}" for i in range(1, 71)]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("LNX-01", "Linux distributions and ecosystems", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-02", "Desktop and mobile environments", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-03", "Operating-system layers", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-04", "Kernel mechanisms", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-05", "Firmware, boot and installation", "firmware_boot_installation", "BOOT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-06", "System services and background mechanisms", "system_services", "SYS", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-07", "System settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-08", "Appearance and personalisation", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-09", "Display and graphics settings", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-10", "Network and connectivity settings", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-11", "Sound, camera and multimedia settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-12", "Input and peripheral settings", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-13", "Battery, energy and thermal settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-14", "Accessibility", "ui_ux", "ACC", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-15", "Essential system applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-16", "Smartphone and tablet applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-17", "Office and document applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-18", "Internet and web applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-19", "Communication and collaboration", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-20", "Photography, graphics and design", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-21", "Video, television and streaming", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-22", "Audio and music production", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-23", "Gaming and interactive entertainment", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-24", "Engineering, CAD and manufacturing", "scientific_engineering_stack", "ENG", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-25", "Science and research", "scientific_engineering_stack", "SCI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-26", "Education and e-learning", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-27", "Integrated development environments", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-28", "Programming languages and runtimes", "universal_runtime", "RUN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-29", "Development mechanisms", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-30", "Application frameworks and graphical infrastructure", "universal_runtime", "RUN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-31", "Application stores and package management", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-32", "Virtualisation and emulation", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-33", "Filesystems and storage", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-34", "Linux filesystem hierarchy", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-35", "Configuration mechanisms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-36", "Backup, synchronisation and disaster recovery", "system_services", "REL", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-37", "Security architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-38", "Privacy and identity management", "security_privacy_sovereignty", "PRIV", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-39", "Artificial intelligence applications", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-40", "Automation mechanisms", "system_services", "SYS", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("LNX-41", "Server infrastructure", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-42", "Business, finance and commerce", "store_and_application_ecosystem", "STORE", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-43", "Social media and digital communities", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-44", "Hardware support and device management", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-45", "IoT, smart home and robotics", "networking_and_distributed_computing", "NET", "Agent-Bridge", "REFERENCE_BASELINE_ONLY"),
    ("LNX-46", "Device convergence and continuity", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-47", "Command-line tools and administration", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-48", "Extensions, plugins and extensibility", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-49", "Advanced and experimental computing", "universal_runtime", "RUN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("LNX-50", "Missing or fragmented capabilities (EXT-001–EXT-070)", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 50 or len(set(ids)) != 50:
        problems.append("expected 50 unique Linux sections")
    if len(BEYOND_LINUX_EXTENSIONS) != 70:
        problems.append("expected 70 EXT ids")
    if len(DISTRIBUTION_CATEGORIES) != 19:
        problems.append("expected 19 Linux distribution categories")
    if len(ARCHITECTURAL_DOMAINS) != 12:
        problems.append("expected 12 architectural domains")
    if len(RESEARCH_REGISTRIES) != 22 or len(set(RESEARCH_REGISTRIES)) != 22:
        problems.append("expected 22 unique research registries")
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
    return {"sections": len(SECTIONS), "distribution_categories": len(DISTRIBUTION_CATEGORIES),
            "beyond_linux_extensions": len(BEYOND_LINUX_EXTENSIONS), "architectural_domains": len(ARCHITECTURAL_DOMAINS),
            "research_registries": len(RESEARCH_REGISTRIES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner,
             "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a Linux parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Linux ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Linux parity or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Distribution categories: {v['distribution_categories']} · Beyond-Linux extensions: {v['beyond_linux_extensions']} · Architectural domains: {v['architectural_domains']} · Research registries: {v['research_registries']}", "",
          "## Section crosswalk", "", "| Ref ID | Linux inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Beyond-Linux extension IDs", "", ", ".join(f"`{e}`" for e in BEYOND_LINUX_EXTENSIONS), "",
           "## Architectural domains", "", ", ".join(f"`{d}`" for d in ARCHITECTURAL_DOMAINS), "",
           "## Explicit limitations", "",
           "- This is a reference/capability inventory map, not evidence that Linux capabilities are implemented in Aetherius OS.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local artefacts (kernel/HAL sim, service/governance tooling, mesh/network simulations, AI registry/protocol modules, IDE workspace, command automation)—not parity.",
           "- Individual package availability, licensing, hardware compatibility and maturity require separate verification.",
           "- EXT-001–EXT-070 and architectural domains are proposed integration directions, not implemented features.",
           "- Any future master OS registry must deduplicate Linux, Microsoft, Apple and other inventories preserving existing permanent IDs."]
    return "\n".join(md) + "\n"


__all__ = ["DISTRIBUTION_CATEGORIES", "ARCHITECTURAL_DOMAINS", "RESEARCH_REGISTRIES", "BEYOND_LINUX_EXTENSIONS", "SECTIONS", "VALID_STATUS", "validate", "catalog", "gap_summary", "render_markdown"]

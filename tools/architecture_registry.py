"""Executable Master Aetherius Architecture Registry crosswalk (stdlib only).

Validates the 17 architecture layers, 9 deployment profiles and 29 proposed
requirement namespaces, and crosswalks RequirementRecord entries from
ecosystem_governance to layers/namespaces without inventing completion.
"""
from __future__ import annotations

from typing import Any

from tools.ecosystem_governance import RequirementRegistry, RequirementRecord, default_authority_registry, MATURITY_LEVELS


class ArchitectureRegistryError(ValueError):
    pass


LAYERS: tuple[tuple[str, str], ...] = (
    ("physical_and_virtual_hardware", "CPU, GPU, NPU, FPGA, QPU, memory, storage, connectivity, sensors, peripherals"),
    ("firmware_boot_installation", "UEFI/BIOS/ARM boot, bootloader, secure/measured boot, installer, images, updates, recovery"),
    ("kernel", "process, scheduling, memory, interrupts, syscalls, IPC, drivers, VFS, networking, isolation, virtualisation, power, reliability, observability"),
    ("hardware_abstraction", "CPU/GPU/accelerator discovery, capability negotiation, graphics, drivers, sensors, power profiles"),
    ("virtualisation_compatibility", "KVM/QEMU, Firecracker, Wine/Proton, Box64/FEX, Waydroid, WASM, containers, Kubernetes"),
    ("universal_runtime", "systems/app/AI/scientific/hardware/quantum/GPU runtimes, SDKs, package management, lifecycle, permissions"),
    ("system_services", "service/process/user/identity/session/settings/event/package/permission/device/search/accessibility/backup/policy engines"),
    ("data_and_storage", "filesystems, SQL/analytics/vector/graph/object storage, CRDTs, provenance, versioning, encryption, portability"),
    ("networking_and_distributed_computing", "IPv6/QUIC/WebRTC/gRPC/NATS/MQTT/WireGuard/libp2p/Matter/Kubernetes/Ray/Raft/industrial"),
    ("security_privacy_sovereignty", "boot/TPM, kernel isolation, sandboxing, passkeys, firewall, encryption, secrets, AI tool gates, supply chain, PQC"),
    ("aetherius_one_ai_intelligence", "model registry/routing, inference, multimodal, agents, memory, RAG, planning, evaluation, safety, budgets"),
    ("genesis_persistent_intelligence", "Organism, Model, Human with shared identity/memory/governance/evidence and Agent Bridge external action boundary"),
    ("agent_bridge_interoperability", "controlled interfaces for OS/apps/web/files/dev/db/hardware/robotics/IoT/cloud/finance/science/workers with audit"),
    ("ui_ux", "adaptive desktop/tablet/mobile/spatial, compositor/window manager/launcher/taskbar/dock/accessibility/design system"),
    ("store_and_application_ecosystem", "apps/games/models/agents/skills/plugins/drivers/themes/workflows/datasets/templates/courses/assets/VMs/containers"),
    ("development_environment", "editor/LSP/DAP/terminal/Git/build/test/AI/notebooks/design/electronics/CAD/cloud/security/CI-CD"),
    ("scientific_engineering_stack", "maths/HPC/data/ML, physics/chemistry/materials/biology, CAD/BIM/CFD/FEA, electronics/FPGA, robotics, geo, astronomy, quantum"),
)

DEPLOYMENT_PROFILES: tuple[str, ...] = (
    "bare_metal", "vm_guest", "host_application", "browser_pwa", "mobile",
    "embedded_iot_robotics", "cloud", "edge_server", "offline",
)

# Namespace -> (layer, purpose). Proposed namespaces must be reconciled before permanent use.
NAMESPACE_LAYERS: dict[str, str] = {
    "INF": "system_services",
    "KRN": "kernel",
    "HW": "physical_and_virtual_hardware",
    "BOOT": "firmware_boot_installation",
    "SYS": "system_services",
    "RUN": "universal_runtime",
    "VIRT": "virtualisation_compatibility",
    "NET": "networking_and_distributed_computing",
    "SEC": "security_privacy_sovereignty",
    "PRIV": "security_privacy_sovereignty",
    "DATA": "data_and_storage",
    "DIST": "networking_and_distributed_computing",
    "UI": "ui_ux",
    "ACC": "ui_ux",
    "AI": "aetherius_one_ai_intelligence",
    "GEN": "genesis_persistent_intelligence",
    "BRG": "agent_bridge_interoperability",
    "IDE": "development_environment",
    "APP": "store_and_application_ecosystem",
    "STORE": "store_and_application_ecosystem",
    "SCI": "scientific_engineering_stack",
    "ENG": "scientific_engineering_stack",
    "ROB": "scientific_engineering_stack",
    "QNT": "universal_runtime",
    "TER": "universal_runtime",
    "SUS": "system_services",
    "GOV": "security_privacy_sovereignty",
    "QA": "development_environment",
    "REL": "system_services",
}

NAMESPACE_PURPOSE = {
    "INF": "existing canonical infrastructure requirements", "KRN": "kernel", "HW": "hardware and drivers",
    "BOOT": "firmware, boot and installation", "SYS": "system services", "RUN": "runtime and compatibility",
    "VIRT": "virtualisation", "NET": "networking", "SEC": "security", "PRIV": "privacy",
    "DATA": "storage and data", "DIST": "distributed computing", "UI": "user experience",
    "ACC": "accessibility", "AI": "artificial intelligence", "GEN": "Genesis",
    "BRG": "Agent Bridge", "IDE": "development environment", "APP": "applications",
    "STORE": "application marketplace", "SCI": "scientific computing", "ENG": "engineering",
    "ROB": "robotics", "QNT": "quantum computing", "TER": "ternary computing",
    "SUS": "sustainability", "GOV": "governance", "QA": "testing and verification", "REL": "releases and deployment",
}


def validate_catalog() -> dict[str, Any]:
    layer_ids = [x[0] for x in LAYERS]
    if len(layer_ids) != len(set(layer_ids)) or len(LAYERS) != 17:
        raise ArchitectureRegistryError("expected 17 unique layers")
    if len(DEPLOYMENT_PROFILES) != len(set(DEPLOYMENT_PROFILES)) or len(DEPLOYMENT_PROFILES) != 9:
        raise ArchitectureRegistryError("expected 9 unique profiles")
    if len(NAMESPACE_LAYERS) != 29 or len(NAMESPACE_PURPOSE) != 29:
        raise ArchitectureRegistryError("expected 29 namespaces")
    if set(NAMESPACE_LAYERS) != set(NAMESPACE_PURPOSE):
        raise ArchitectureRegistryError("namespace maps disagree")
    for ns, layer in NAMESPACE_LAYERS.items():
        if layer not in layer_ids:
            raise ArchitectureRegistryError(f"{ns} maps to unknown layer {layer}")
    return {"layers": len(LAYERS), "profiles": len(DEPLOYMENT_PROFILES), "namespaces": len(NAMESPACE_LAYERS)}


def namespace_of(requirement_id: str) -> str:
    prefix = requirement_id.split("-", 1)[0]
    if prefix not in NAMESPACE_LAYERS:
        raise ArchitectureRegistryError("unknown requirement namespace: " + prefix)
    return prefix


def crosswalk_record(record: RequirementRecord) -> dict[str, Any]:
    ns = namespace_of(record.id)
    owner_authority = default_authority_registry()
    return {
        "id": record.id,
        "namespace": ns,
        "layer": NAMESPACE_LAYERS[ns],
        "owner": record.owner,
        "maturity": record.maturity,
        "independent_verified": bool(record.independent_verification),
        "integrated": bool(record.integration_evidence),
        "owner_registered_in_authority_map": any(record.owner in v for v in owner_authority.capabilities.values()),
    }


class ArchitectureCrosswalk:
    def __init__(self, registry: RequirementRegistry):
        self.registry = registry

    def build(self) -> list[dict[str, Any]]:
        return [crosswalk_record(r) for _, r in sorted(self.registry.records.items())]

    def coverage_by_namespace(self) -> dict[str, dict[str, int]]:
        out: dict[str, dict[str, int]] = {ns: {"total": 0, "tested": 0, "verified": 0, "integrated": 0} for ns in NAMESPACE_LAYERS}
        for r in self.registry.records.values():
            ns = namespace_of(r.id)
            out[ns]["total"] += 1
            out[ns]["tested"] += int(bool(r.test_evidence))
            out[ns]["verified"] += int(bool(r.independent_verification))
            out[ns]["integrated"] += int(bool(r.integration_evidence))
        return out

    def coverage_by_layer(self) -> dict[str, dict[str, int]]:
        out: dict[str, dict[str, int]] = {lid: {"total": 0, "verified": 0} for lid, _ in LAYERS}
        for r in self.registry.records.values():
            layer = NAMESPACE_LAYERS[namespace_of(r.id)]
            out[layer]["total"] += 1
            out[layer]["verified"] += int(bool(r.independent_verification))
        return out

    def uncovered_namespaces(self) -> list[str]:
        return [ns for ns, c in self.coverage_by_namespace().items() if c["verified"] == 0]

    def gaps(self) -> dict[str, Any]:
        return {
            "validation": validate_catalog(),
            "registered_requirements": len(self.registry.records),
            "uncovered_namespaces": self.uncovered_namespaces(),
            "note": "Zero counts mean no registered evidence in this registry, not a claim that no work exists elsewhere.",
        }


__all__ = ["ArchitectureRegistryError", "LAYERS", "DEPLOYMENT_PROFILES", "NAMESPACE_LAYERS", "NAMESPACE_PURPOSE",
           "validate_catalog", "namespace_of", "crosswalk_record", "ArchitectureCrosswalk"]

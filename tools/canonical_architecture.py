#!/usr/bin/env python3
"""Validate canonical Aetherius OS architecture, ownership and dependency reconciliation.

Stdlib only. This validates registry consistency; it does not establish that any
component is functionally implemented or independently accepted.
"""
from __future__ import annotations
import json
import sys

SCHEMA = "aetherius.canonical-architecture/v1"
CANONICAL_PROJECTS = ("Aetherius-OS", "Genesis", "Aetherius-ONE", "Agent-Bridge", "MAT")
REQUIRED_ALIASES = ("Genesis-Model", "Pi-Agent", "IDE-Workspace", "Hive Mind REA", "Codex", "Poietek", "Universal-Bridge", "LedgerLands", "CryptoMonopoly")
LEGACY_LAYERS = (
    "physical_and_virtual_hardware", "firmware_boot_installation", "kernel", "hardware_abstraction",
    "virtualisation_compatibility", "universal_runtime", "system_services", "data_and_storage",
    "networking_and_distributed_computing", "security_privacy_sovereignty", "aetherius_one_ai_intelligence",
    "genesis_persistent_intelligence", "agent_bridge_interoperability", "ui_ux",
    "store_and_application_ecosystem", "development_environment", "scientific_engineering_stack",
)
LEGACY_PROFILES = ("bare_metal", "vm_guest", "host_application", "browser_pwa", "mobile", "embedded_iot_robotics", "cloud", "edge_server", "offline")
FINDING_IDS = tuple("ARC-F%03d" % i for i in range(1, 37))
STATUS_VOCAB = ("proposed", "specified", "implemented", "connected", "tested", "independently qualified", "released")
QUALIFIERS = ("simulated", "experimental", "blocked", "superseded")
SHARED_CONTRACTS = ("identity", "policy", "capability_discovery", "event_bus", "resource_accounting", "cryptography", "audit", "versioned_schemas", "migrations", "telemetry", "accessibility", "recovery")
NAMESPACES = ("INF", "KRN", "HW", "BOOT", "SYS", "RUN", "VIRT", "NET", "SEC", "PRIV", "DATA", "DIST", "UI", "ACC", "AI", "GEN", "BRG", "IDE", "APP", "STORE", "SCI", "ENG", "ROB", "QNT", "TER", "SUS", "GOV", "QA", "REL")


def validate_registry(doc) -> list[str]:
    errors: list[str] = []
    if not isinstance(doc, dict) or doc.get("schema") != SCHEMA:
        return ["invalid schema (expected %s)" % SCHEMA]
    projects = doc.get("canonical_projects")
    if not isinstance(projects, dict):
        errors.append("canonical_projects must be an object")
        projects = {}
    if set(projects) != set(CANONICAL_PROJECTS):
        errors.append("canonical projects must be exactly: %s" % ", ".join(CANONICAL_PROJECTS))
    owned: dict[str, str] = {}
    for name, p in projects.items():
        if not isinstance(p, dict):
            errors.append("project %s must be an object" % name)
            continue
        if not isinstance(p.get("responsibility"), str) or not p["responsibility"].strip():
            errors.append("project %s missing responsibility" % name)
        comps = p.get("owned_components")
        if not isinstance(comps, list) or not comps or any(not isinstance(c, str) or not c for c in comps):
            errors.append("project %s owned_components must be non-empty strings" % name)
        else:
            for c in comps:
                if c in owned:
                    errors.append("component %s owned by both %s and %s" % (c, owned[c], name))
                owned[c] = name
        deps = p.get("depends_on")
        if not isinstance(deps, list) or any(d not in CANONICAL_PROJECTS for d in deps):
            errors.append("project %s depends_on must reference canonical projects only" % name)
        elif name in deps:
            errors.append("project %s depends on itself" % name)
    # Cycle detection across canonical project dependency graph.
    graph = {n: [d for d in (projects.get(n, {}).get("depends_on") or []) if d in CANONICAL_PROJECTS] for n in CANONICAL_PROJECTS}
    visiting, visited = set(), set()
    def dfs(node):
        if node in visiting:
            errors.append("canonical dependency cycle involving %s" % node)
            return
        if node in visited:
            return
        visiting.add(node)
        for nxt in graph.get(node, []):
            dfs(nxt)
        visiting.remove(node); visited.add(node)
    for n in CANONICAL_PROJECTS:
        dfs(n)
    # Historical aliases / ownership placement.
    aliases = doc.get("historical_aliases")
    if not isinstance(aliases, list):
        errors.append("historical_aliases must be a list")
        aliases = []
    by_name = {}
    for a in aliases:
        if not isinstance(a, dict) or not isinstance(a.get("historical_name"), str):
            errors.append("malformed historical alias entry")
            continue
        by_name[a["historical_name"]] = a
        if a.get("canonical_owner") not in CANONICAL_PROJECTS:
            errors.append("alias %s has invalid canonical_owner" % a.get("historical_name"))
        if a.get("component") not in owned:
            errors.append("alias %s references unowned component %r" % (a.get("historical_name"), a.get("component")))
        elif owned[a["component"]] != a.get("canonical_owner"):
            errors.append("alias %s component owner mismatch" % a.get("historical_name"))
    for required in REQUIRED_ALIASES:
        if required not in by_name:
            errors.append("required historical alias missing: %s" % required)
    for forbidden in ("Genesis-Model", "Pi-Agent", "IDE-Workspace", "Poietek", "Universal-Bridge", "Codex", "Hive Mind REA"):
        if forbidden in projects:
            errors.append("historical/transitional name must not be a separate canonical project: %s" % forbidden)
    # Layers and legacy crosswalk.
    layers = doc.get("layers")
    if not isinstance(layers, list) or len(layers) != 20:
        errors.append("layers must contain exactly 20 entries")
        layers = layers if isinstance(layers, list) else []
    layer_ids = [l.get("id") for l in layers if isinstance(l, dict)]
    if layer_ids != ["L%02d" % i for i in range(1, 21)]:
        errors.append("layer IDs must be L01..L20 in order")
    crosswalk = doc.get("legacy_17_layer_crosswalk")
    if not isinstance(crosswalk, dict):
        errors.append("legacy_17_layer_crosswalk must be an object")
        crosswalk = {}
    if set(crosswalk) != set(LEGACY_LAYERS):
        errors.append("legacy crosswalk must preserve all 17 legacy layer identifiers")
    for legacy, targets in crosswalk.items():
        if not isinstance(targets, list) or not targets or any(t not in layer_ids for t in targets):
            errors.append("legacy layer %s maps to invalid layer IDs" % legacy)
    for required_layer in ("L05", "L19", "L20"):
        if required_layer not in layer_ids:
            errors.append("required expanded layer missing: %s" % required_layer)
    # Deployment profiles.
    profiles = doc.get("deployment_profiles")
    if not isinstance(profiles, dict):
        errors.append("deployment_profiles must be an object")
        profiles = {}
    legacy_profiles = profiles.get("legacy_9")
    if legacy_profiles != list(LEGACY_PROFILES):
        errors.append("legacy_9 deployment profiles must be preserved unchanged")
    expanded = profiles.get("expanded")
    expanded_ids = []
    if not isinstance(expanded, list):
        errors.append("expanded deployment profiles must be a list")
        expanded = []
    for p in expanded:
        if not isinstance(p, dict) or not isinstance(p.get("id"), str):
            errors.append("malformed expanded deployment profile")
        else:
            expanded_ids.append(p["id"])
    if len(expanded_ids) != len(set(expanded_ids)):
        errors.append("duplicate expanded deployment profile ids")
    mapping = profiles.get("legacy_to_expanded")
    if not isinstance(mapping, dict) or set(mapping) != set(LEGACY_PROFILES):
        errors.append("legacy_to_expanded must cover all 9 legacy profiles")
    else:
        for k, v in mapping.items():
            if v not in expanded_ids:
                errors.append("legacy profile %s maps to unknown expanded profile %s" % (k, v))
    # Release hierarchy and virtual computing contracts.
    rel = doc.get("release_hierarchy")
    if not isinstance(rel, dict) or set(rel) != {"parent", "child", "grandchild"}:
        errors.append("release_hierarchy must define parent, child and grandchild")
    else:
        for tier in ("parent", "child", "grandchild"):
            if not isinstance(rel[tier].get("authority"), str) or not rel[tier]["authority"].strip():
                errors.append("release tier %s missing authority" % tier)
    virt = doc.get("virtual_computing")
    if not isinstance(virt, dict) or not all(k in virt for k in ("VM-A", "VM-B", "HyperVM")):
        errors.append("virtual_computing must define VM-A, VM-B and HyperVM")
    kernel = doc.get("kernel_strategy")
    if not isinstance(kernel, dict) or "owner-original native kernel" not in str(kernel.get("primary", "")):
        errors.append("kernel_strategy.primary must preserve owner-original native kernel")
    if "compatibility" not in str(kernel) or "must not silently replace" not in str(kernel.get("compatibility", "")):
        errors.append("kernel_strategy must preserve optional compatibility boundary")
    # Maturity reconciliation.
    mat = doc.get("maturity_reconciliation")
    if not isinstance(mat, dict):
        errors.append("maturity_reconciliation must be an object")
    else:
        if "authority_levels_L0_L7" not in mat:
            errors.append("authority L0-L7 reconciliation missing")
        imm = mat.get("innovation_maturity_I0_I15")
        if not isinstance(imm, list) or len(imm) != 16 or not str(imm[0]).startswith("I0") or not str(imm[-1]).startswith("I15"):
            errors.append("innovation maturity I0..I15 must contain 16 levels")
        if mat.get("status_vocabulary") != list(STATUS_VOCAB):
            errors.append("status vocabulary must match canonical lifecycle")
        if mat.get("qualifiers") != list(QUALIFIERS):
            errors.append("status qualifiers must match canonical qualifiers")
    # Namespaces and findings.
    ns = doc.get("namespaces_preserved")
    if not isinstance(ns, list) or len(ns) != len(NAMESPACES) or set(ns) != set(NAMESPACES):
        errors.append("namespaces_preserved must preserve all 29 existing namespace prefixes")
    findings = doc.get("findings")
    if not isinstance(findings, list):
        errors.append("findings must be a list")
        findings = []
    got = [f.get("id") for f in findings if isinstance(f, dict)]
    if sorted(got) != list(FINDING_IDS) or len(got) != len(set(got)):
        errors.append("findings must contain exactly ARC-F001..ARC-F036 once each")
    for f in findings:
        if not isinstance(f, dict):
            errors.append("malformed finding")
            continue
        if f.get("owner") not in CANONICAL_PROJECTS:
            errors.append("finding %s has invalid owner" % f.get("id"))
        if not isinstance(f.get("reconciliation"), str) or not f["reconciliation"].strip():
            errors.append("finding %s missing reconciliation" % f.get("id"))
        if not isinstance(f.get("status"), str) or not f["status"].strip():
            errors.append("finding %s missing status" % f.get("id"))
    contracts = doc.get("shared_contracts")
    if not isinstance(contracts, list) or set(contracts) != set(SHARED_CONTRACTS):
        errors.append("shared_contracts must define the 12 canonical contract responsibilities")
    ext = doc.get("layer_scope_extensions")
    if not isinstance(ext, dict) or not ext:
        errors.append("layer_scope_extensions required by Stage 20 reconciliation")
    else:
        for lid, scopes in ext.items():
            if lid not in layer_ids:
                errors.append("layer_scope_extensions references unknown layer %s" % lid)
            if not isinstance(scopes, list) or not scopes or any(not isinstance(x, str) or not x for x in scopes):
                errors.append("layer_scope_extensions %s must be non-empty strings" % lid)
    stage20 = doc.get("stage20_shared_contracts")
    required_contracts = {
        "peer_discovery_network_transport", "protocol_negotiation_interoperability",
        "distributed_identity_credential_verification", "key_rotation_delegation_recovery",
        "distributed_storage_synchronisation", "consensus_transaction_finality",
        "distributed_computing_workload_scheduling", "payments_settlement",
        "network_governance_moderation", "offline_operation_partition_recovery",
        "distributed_software_updates", "cross_protocol_privacy_data_portability",
    }
    if not isinstance(stage20, list) or {c.get("id") for c in stage20 if isinstance(c, dict)} != required_contracts:
        errors.append("stage20_shared_contracts must define the 12 proposed interoperability contracts")
    else:
        for c in stage20:
            if not isinstance(c.get("maps_to_existing"), list) or any(m not in SHARED_CONTRACTS for m in c["maps_to_existing"]):
                errors.append("stage20 contract %s must map to existing shared contracts" % c.get("id"))
    audf = doc.get("decentralised_fabric")
    if not isinstance(audf, dict):
        errors.append("decentralised_fabric section required")
    else:
        if audf.get("canonical_owner") != "Aetherius-OS":
            errors.append("decentralised_fabric must be owned by Aetherius-OS")
        if audf.get("internal_subsystem") is not True or audf.get("not_a_separate_repository") is not True:
            errors.append("decentralised_fabric must be an internal subsystem, not a separate repository/project")
        if audf.get("blockchain_mandatory") is not False:
            errors.append("blockchain must not be mandatory for AUDF/ordinary OS operation")
        if not isinstance(audf.get("protocols"), list) or not audf["protocols"]:
            errors.append("decentralised_fabric protocols must be listed as candidate/qualified inventory")
        if not isinstance(audf.get("implemented_primitives"), list) or not audf["implemented_primitives"]:
            errors.append("decentralised_fabric implemented_primitives required")
    return errors


def validate_file(path: str) -> list[str]:
    try:
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
    except Exception as e:
        return ["cannot load registry: %s" % e]
    return validate_registry(doc)


def main(argv: list[str]) -> int:
    path = argv[1] if len(argv) > 1 else "docs/architecture/canonical-architecture.v1.json"
    errors = validate_file(path)
    if errors:
        for e in errors:
            print("ARCHITECTURE ERROR:", e)
        return 1
    print("canonical architecture registry valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))

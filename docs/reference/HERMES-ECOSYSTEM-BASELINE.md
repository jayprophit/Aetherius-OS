# Hermes OS / Hermes Agent reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Hermes parity or implementation completion is claimed.**

Sections: 20 · HM reference IDs: 74 · Tool categories: 23 · Settings categories: 32 · Advanced AI-native proposals: 52

Temporary inventory identifiers HM-001 through HM-074 (not canonical requirement IDs).

## Section crosswalk

| Ref ID | Hermes inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| HRM-01 | Hermes ecosystem applications and interfaces | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-02 | Mobile and tablet application capabilities HM-001–024 | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-03 | Core artificial intelligence mechanisms HM-025–054 | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| HRM-04 | Memory and knowledge systems HM-055–074 | `genesis_persistent_intelligence` | `GEN` | Genesis-Model | PARTIAL_LOCAL_ANALOGUE |
| HRM-05 | Tools and built-in functional systems | `aetherius_one_ai_intelligence` | `AI` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| HRM-06 | Settings and configuration inventory | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-07 | Model and inference infrastructure | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | REFERENCE_BASELINE_ONLY |
| HRM-08 | Execution infrastructure | `virtualisation_compatibility` | `VIRT` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| HRM-09 | Communications and messaging integrations | `networking_and_distributed_computing` | `NET` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| HRM-10 | Skills, plugins and extensions | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| HRM-11 | Automation and scheduling | `system_services` | `SYS` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| HRM-12 | Security and privacy mechanisms | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| HRM-13 | Phone and tablet device integrations | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-14 | Developer and research mechanisms | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| HRM-15 | Hermes command-line management | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-16 | What Hermes is missing as a complete operating system | `kernel` | `KRN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-17 | Advanced AI-native features beyond Hermes | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PROPOSED_EXTENSION |
| HRM-18 | Architectural comparison Hermes versus Aetherius | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-19 | Official Hermes resources | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HRM-20 | Integration into Aetherius projects | `system_services` | `INF` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- Mobile/tablet HM-001–024: 24 capabilities
- Core AI HM-025–054: 30 mechanisms
- Memory/knowledge HM-055–074: 20 capabilities
- Tool categories: 23; settings categories: 32
- Model infrastructure: 14; execution infrastructure: 16
- Communications integrations: 22; skills/plugins: 20
- Automation: 16; security: 16; device interfaces: 16
- Developer/research: 20; CLI commands: 24
- Missing OS infrastructure: 19; standard OS app domains: 28
- Advanced AI-native proposals: 52; project mappings: 8; sources: 9

## Advanced AI-native proposals beyond Hermes

Universal AI operating layer, Local-first intelligence, Hybrid inference, Intelligent model routing, Native model training, Multi-agent organisation, Agent lifecycle manager, Agent marketplace, Universal tool registry, Universal Agent Bridge, Permission-aware AI, AI resource governor, Agent budget wallets, Independent verification, Evidence registry, Knowledge provenance, Autonomous engineering, Continuous improvement, Failure registry, Digital twin, World model, Scientific reasoning engine, Symbolic reasoning, Knowledge graph, Semantic filesystem, Universal search, Predictive maintenance, Self-healing services, Agent checkpointing, Reversible execution, Personal digital vault, Distributed computing, Edge intelligence, Federated learning, Decentralised communications, Nostr interoperability, Robotics intelligence, Spatial computing, Environmental awareness, Adaptive interface, Universal accessibility, Quantum computing adapters, Ternary computing abstraction, Binary computing abstraction, Digital asset infrastructure, Child-safe intelligence, Parental management, Emergency stop, AI audit centre, Simulation environment, Multi-device continuity, Native and browser deployment

## Project allocation

Aetherius-OS: kernel, hardware, applications, system services and user interfaces; Aetherius-ONE: AI orchestration, specialist agents, skills, automation and scheduling; Genesis-Organism: cognition, identity, memory, reasoning and continuous development; Genesis-Model: independent native AI inference and training; Genesis-Human: human interaction and personal intelligence interface; Agent-Bridge: secure tools, APIs, MCP, workers, devices and permissions; IDE-Workspace: development, research, engineering and operational management; Pi-Agent: transitional engineering and agent infrastructure

## Explicit limitations

- Hermes Agent is an AI agent framework, not a complete general-purpose mobile OS with its own kernel and hardware drivers.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI protocol registry, hybrid memory/knowledge graph, communication service, agent approval/automation simulation, security/governance tooling) — not parity.
- Device-access tool interfaces are documented reference items with deployment availability requiring verification; not claimed operational here.
- `PARTIAL_LOCAL_ANALOGUE` and all sections remain L0 reference items until implemented/tested/independently verified.
- Advanced AI-native features and 620/620 programme reconciliation are proposals, not completed functionality.

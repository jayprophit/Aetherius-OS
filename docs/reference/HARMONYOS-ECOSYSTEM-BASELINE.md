# HarmonyOS ecosystem reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No HarmonyOS/OpenHarmony parity or implementation completion is claimed.**

Sections: 25 · Platform/technology entries: 13 · Learn-from patterns: 10 · Beyond-Harmony capabilities: 35 · Research resources: 11 · Registry fields: 19

## Platform and technology entries

HarmonyOS, HarmonyOS NEXT, OpenHarmony, EMUI, HarmonyOS PC, HarmonyOS for tablets, HarmonyOS for wearables, HarmonyOS Smart Cockpit, HarmonyOS Connect, Huawei Mobile Services (HMS), ArkUI, ArkTS, Ark Compiler

Architecture references include HDF driver framework, system ability services and ArkUI/ArkTS/Ark Compiler.

## Section crosswalk

| Ref ID | HarmonyOS inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| HOS-01 | HarmonyOS operating system ecosystem | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-02 | Native applications and system utilities | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-03 | Complete settings and configuration inventory | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-04 | HarmonyOS system architecture | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| HOS-05 | Distributed computing and Super Device architecture | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| HOS-06 | Application development architecture | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| HOS-07 | HarmonyOS developer kits and APIs | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| HOS-08 | Artificial intelligence and intelligent computing | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| HOS-09 | Security architecture | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| HOS-10 | Filesystem, database and data management | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-11 | Graphics, multimedia and user experience | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-12 | Tablet-specific functionality | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-13 | Smartphone-specific functionality | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-14 | Computer and desktop functionality | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-15 | Wearable operating system | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-16 | Smart television and entertainment systems | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-17 | Automotive operating system | `networking_and_distributed_computing` | `NET` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-18 | Smart home, IoT and embedded systems | `networking_and_distributed_computing` | `NET` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| HOS-19 | Cloud infrastructure and Huawei Mobile Services | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-20 | Enterprise, government and industrial capabilities | `security_privacy_sovereignty` | `GOV` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-21 | Third-party application ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-22 | Technologies Aetherius OS should learn from HarmonyOS | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-23 | Capabilities to consider beyond HarmonyOS | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| HOS-24 | Official research and development resources | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| HOS-25 | Recommended Aetherius OS requirements registry | `security_privacy_sovereignty` | `GOV` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Learn-from-Harmony patterns

`distributed_communication_fabric`, `universal_device_capability_registry`, `cross_device_application_continuity`, `distributed_hardware_abstraction`, `adaptive_application_framework`, `distributed_data_management`, `atomic_services`, `unified_device_trust`, `modular_operating_system_deployment`, `integrated_intelligent_services`

## Beyond-Harmony proposals

Distributed CPU computing, Distributed GPU computing, Distributed NPU computing, Distributed memory research, Hybrid local and cloud computing, Offline-first operation, Universal Agent Bridge, Multi-agent orchestration, Native local AI models, Autonomous engineering environment, Universal application compatibility, WebAssembly runtime, Container runtime, Virtual machine manager, Browser-based OS interface, Decentralised identity, Peer-to-peer networking, Nostr integration, Federated services, Personal knowledge graph, Semantic filesystem, Versioned filesystem, Universal automation engine, Robotics framework, Digital twins, Scientific computing, Quantum computing interfaces, Ternary computing research, Energy-aware scheduling, Universal accessibility engine, User-owned data vault, AI action auditing, Resource and budget governance, Emergency agent shutdown, Universal marketplace

## Recommended registry fields

Capability ID, Parent subsystem, Capability name, Description, Source platform, Source evidence, Target devices, Target environments, Dependencies, Security requirements, Privacy requirements, Offline capability, Implementation status, Test status, Independent verification, Known limitations, Performance requirements, Acceptance criteria, Version history

## Explicit limitations

- Mapping is reference/capability inventory only; HarmonyOS/OpenHarmony/EMUI/HMS features are not claimed implemented.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local prototypes (kernel/HAL simulation, distributed/mesh networking simulation, dev workspace, AI registry/protocols, security/governance tooling) — not parity.
- HarmonyOS editions, Android-compatibility differences and native HarmonyOS NEXT are distinct; no universal compatibility claim is made.
- Proprietary Huawei services/kits and hardware-linked capabilities are reference only.
- Proposed distributed CPU/GPU/NPU/memory research beyond HarmonyOS is research direction, not working pooled compute.

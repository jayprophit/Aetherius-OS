# Alternative operating systems reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied alternative/independent/experimental OS inventory mapped to Aetherius architecture. **No parity, implementation or verification claim is made.**

Sections: 15 · OS registry entries: 152 across 5 groups · Architectures: 40 · App categories: 40 · Config groups: 100 · ADV proposals: 60 · Layers: 24 · Modes: 34

## Section crosswalk

| Ref ID | Alternative-OS inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| ALT-01 | Alternative operating-system ecosystem registry | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-02 | Operating-system architecture types (ARC-001–040) | `kernel` | `KRN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-03 | Named native applications from alternative operating systems | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-04 | Complete application capability inventory | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-05 | Complete settings and configuration inventory (CFG-001–100) | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-06 | Kernel and low-level mechanisms | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| ALT-07 | Alternative filesystem and data architectures | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-08 | Application compatibility and execution mechanisms | `virtualisation_compatibility` | `VIRT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-09 | Emerging computational architectures | `kernel` | `KRN` | Aetherius-OS | PROPOSED_EXTENSION |
| ALT-10 | Unique mechanisms worth adopting from alternative systems | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ALT-11 | Additional advanced features not commonly integrated (ADV-001–060) | `system_services` | `INF` | Aetherius-One | PROPOSED_EXTENSION |
| ALT-12 | Proposed Aetherius OS 24-layer architecture | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ALT-13 | Universal operating modes | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ALT-14 | Primary research repositories and documentation | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ALT-15 | Master requirements summary and engineering conclusion | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |

## Reference inventory families

- OS registry groups: 5 (152 entries)
- Architecture types: 40 (ARC-001–040); named app groups: 22; app capability categories: 40
- Configuration groups: 100 (CFG-001–100); kernel mechanisms: 29; filesystem/data architectures: 28
- Compatibility/execution mechanisms: 31; ternary: 12; quantum: 16; neuromorphic/unconventional: 17
- Unique mechanisms worth adopting: 42; advanced feature proposals: 60 (ADV-001–060)
- Proposed architecture layers: 24; universal operating modes: 34; research repositories: 27

## Architecture types

- ARC-001 Monolithic kernel | Integrated high-performance kernel
- ARC-002 Microkernel | Minimal privileged kernel
- ARC-003 Hybrid kernel | Combined kernel architecture
- ARC-004 Nanokernel | Extremely small hardware control layer
- ARC-005 Exokernel | Application-directed resource management
- ARC-006 Multikernel | Distributed processor-core management
- ARC-007 Unikernel | Application-specific OS image
- ARC-008 Library OS | Application-linked OS functionality
- ARC-009 Separation kernel | Strong workload partitioning
- ARC-010 Distributed OS | Multiple machines acting cooperatively
- ARC-011 Network OS | Shared network resource management
- ARC-012 Real-time OS | Predictable timing and execution
- ARC-013 Hard real-time OS | Strict execution deadlines
- ARC-014 Soft real-time OS | Priority-based timing
- ARC-015 Mixed-criticality OS | Safety-critical and general workloads
- ARC-016 Capability-based OS | Explicit authority over resources
- ARC-017 Object-oriented OS | System resources represented as objects
- ARC-018 Persistent OS | Durable application and object state
- ARC-019 Immutable OS | Protected system image
- ARC-020 Declarative OS | Configuration defined as desired state
- ARC-021 Transactional OS | Atomic system modifications
- ARC-022 Amnesic OS | Minimal persistent traces
- ARC-023 Language-based OS | Programming-language safety enforcement
- ARC-024 Web-native OS | Browser-based application execution
- ARC-025 Cloud-native OS | Distributed infrastructure integration
- ARC-026 Serverless runtime | Event-driven execution
- ARC-027 Peer-to-peer environment | Decentralised communication
- ARC-028 Agent-centric environment | Agent-controlled application workflows
- ARC-029 AI-native OS | AI-integrated system management
- ARC-030 Spatial OS | Three-dimensional interaction
- ARC-031 Binary OS | Conventional binary computing
- ARC-032 Ternary computing environment | Three-state computation
- ARC-033 Quantum orchestration environment | Classical control of quantum workloads
- ARC-034 Neuromorphic runtime | Event-driven neural hardware
- ARC-035 Heterogeneous computing OS | CPU/GPU/NPU/accelerator coordination
- ARC-036 Adaptive OS | Context-dependent resource and interface policies
- ARC-037 Federated OS | Cooperation across independently managed systems
- ARC-038 Offline-first OS | Local operation without internet
- ARC-039 Convergent OS | Multiple device types and interface modes
- ARC-040 Hypervisor-based OS | Isolated operating system domains

## Configuration groups

CFG-001 System information, CFG-002 Firmware, CFG-003 Boot, CFG-004 Processor, CFG-005 Graphics, CFG-006 AI accelerators, CFG-007 Memory, CFG-008 Storage, CFG-009 Devices, CFG-010 USB, CFG-011 External displays, CFG-012 Audio, CFG-013 Camera, CFG-014 Sensors, CFG-015 Power, CFG-016 Thermal, CFG-017 Battery health, CFG-018 Peripherals, CFG-019 Input, CFG-020 Hardware isolation, CFG-021 Appearance, CFG-022 Desktop, CFG-023 Window management, CFG-024 Workspaces, CFG-025 Launcher, CFG-026 Navigation, CFG-027 Notifications, CFG-028 Focus, CFG-029 Language, CFG-030 Regional settings, CFG-031 Accessibility, CFG-032 Shortcuts, CFG-033 Convergence, CFG-034 Multi-user interface, CFG-035 Spatial interface, CFG-036 Wi-Fi, CFG-037 Bluetooth, CFG-038 Cellular, CFG-039 Ethernet, CFG-040 DNS, CFG-041 IP configuration, CFG-042 VPN, CFG-043 Firewall, CFG-044 Proxy, CFG-045 Mesh networking, CFG-046 NFC, CFG-047 UWB, CFG-048 Satellite, CFG-049 Remote access, CFG-050 Bandwidth, CFG-051 Network privacy, CFG-052 Offline operation, CFG-053 Distributed networking, CFG-054 IoT protocols, CFG-055 Network diagnostics, CFG-056 User accounts, CFG-057 Authentication, CFG-058 Biometrics, CFG-059 Encryption, CFG-060 Key management, CFG-061 Application permissions, CFG-062 Capability management, CFG-063 Sandboxing, CFG-064 Virtual compartments, CFG-065 Security policies, CFG-066 Application trust, CFG-067 Supply-chain security, CFG-068 Privacy dashboard, CFG-069 Telemetry, CFG-070 Child protection, CFG-071 Enterprise management, CFG-072 Session management, CFG-073 Recovery, CFG-074 Data sovereignty, CFG-075 Post-quantum cryptography, CFG-076 Trusted execution, CFG-077 Emergency lockdown, CFG-078 Audit, CFG-079 Security monitoring, CFG-080 Data lifecycle, CFG-081 Application management, CFG-082 Default applications, CFG-083 Package repositories, CFG-084 Compatibility, CFG-085 Plugins, CFG-086 Extensions, CFG-087 Developer mode, CFG-088 Runtime environments, CFG-089 Containers, CFG-090 Virtual machines, CFG-091 Remote workers, CFG-092 AI providers, CFG-093 AI permissions, CFG-094 AI budgets, CFG-095 AI memory, CFG-096 AI training, CFG-097 AI orchestration, CFG-098 AI safety, CFG-099 AI transparency, CFG-100 AI offline mode

## Unique mechanisms worth adopting

Plan 9: Unified resource namespace, Plan 9: Per-process namespaces, Plan 9: Plumber, Plan 9: Factotum, Haiku: Indexed file attributes, Haiku: Replicants, BeOS: Multimedia-first scheduling, AmigaOS: Lightweight multitasking, RISC OS: Application directories, Qubes OS: Disposable environments, Qubes OS: Domain separation, seL4: Formal verification, Genode: Recursive sandboxes, Sculpt OS: Live system composition, MINIX 3: Reincarnation server, QNX: Restartable drivers, QNX: Adaptive partitioning, NixOS: Declarative configuration, Guix: Reproducible environments, Tails: Amnesic sessions, Whonix: Gateway separation, GrapheneOS: Hardened memory allocation, GrapheneOS: Sandboxed service compatibility, Sailfish: Gesture-oriented multitasking, Ubuntu Touch: Device convergence, postmarketOS: Hardware longevity, KaiOS: Low-resource operation, webOS: Application cards, Symbian: Resource-efficient mobile design, Inferno: Portable virtual machine, Barrelfish: Multikernel processing, Exokernel: Application-specific abstractions, MirageOS: Minimal application images, Zephyr: Modular embedded components, OpenVMS: Clustering, Phantom OS: Persistent application objects, Oberon: Integrated live environment, Smalltalk: Live object inspection, Urbit: Personal networked identity, Nostr: Decentralised relays, IPFS: Content-addressed storage, Holochain: Agent-centric applications

## Ternary computing mechanisms

Balanced ternary, Unbalanced ternary, Trit arithmetic, Ternary logic gates, Ternary compiler, Ternary virtual machine, Ternary emulator, Binary-ternary conversion, Ternary memory abstraction, Ternary instruction set, Ternary debugger, Ternary HDL

## OS registry groups

- Independent/alternative desktops: 32; mobile/tablet: 35; security/privacy: 19; real-time/embedded: 29; distributed/cloud/research: 37

## Proposed 24-layer Aetherius OS architecture

- 01 Physical, virtual and remote hardware
- 02 Bootloader, firmware and trusted boot
- 03 Drivers and hardware abstraction
- 04 Kernel and isolation mechanisms
- 05 Binary, ternary and specialised compute adapters
- 06 Resource and workload management
- 07 System services and IPC
- 08 Virtualisation and containers
- 09 Filesystems and data management
- 10 Networking and communications
- 11 Graphics, audio and multimedia
- 12 Compatibility and language runtimes
- 13 Application frameworks and APIs
- 14 Distributed and federated services
- 15 Identity, security and governance
- 16 Knowledge, memory and semantic services
- 17 Automation and workflow services
- 18 Agent Bridge interoperability
- 19 Aetherius ONE agent orchestration
- 20 Genesis intelligence
- 21 Desktop, mobile, web and spatial shells
- 22 Aetherius Store and marketplace
- 23 Applications and industry ecosystems
- 24 Universal device interfaces

## Universal operating modes (proposed profiles)

Native OS, Live OS, Virtual OS, Hosted OS, Web OS, PWA mode, Mobile OS, Tablet OS, Desktop OS, Server OS, Edge OS, IoT OS, Real-time profile, Automotive OS, Robotics OS, Wearable OS, Spatial OS, Television OS, Gaming OS, Research OS, Education OS, Enterprise OS, Privacy OS, Secure OS, Recovery OS, Offline OS, Cloud OS, Distributed OS, AI development OS, Quantum research profile, Ternary research profile, Low-resource OS, Accessibility profile, Emergency OS

## Advanced feature proposals (ADV-001–060)

| Proposal |
|---|
| ADV-001 Universal resource graph | Connect files, devices, services and knowledge |
| ADV-002 Semantic desktop | Organise information by meaning |
| ADV-003 Universal application broker | Route tasks to suitable applications |
| ADV-004 AI-generated interfaces | Adapt interfaces to tasks and users |
| ADV-005 Universal intent engine | Translate user intentions into authorised actions |
| ADV-006 Context-aware workspace | Adapt environment to activity |
| ADV-007 Persistent project environments | Restore complete project state |
| ADV-008 Cross-device session migration | Transfer supported active workflows |
| ADV-009 Distributed personal compute | Use authorised devices cooperatively |
| ADV-010 Universal device identity | Identify and authenticate connected hardware |
| ADV-011 Personal knowledge graph | Connect research, projects and information |
| ADV-012 Personal data vault | User-controlled private information |
| ADV-013 Universal permission broker | Centralise application and agent permissions |
| ADV-014 Temporary privilege delegation | Expiring scoped authority |
| ADV-015 AI agent sandbox | Isolated agent execution |
| ADV-016 Agent resource wallet | Control compute and financial budgets |
| ADV-017 Multi-agent orchestration | Coordinate specialised agents |
| ADV-018 Independent AI verification | Separate execution from verification |
| ADV-019 Evidence registry | Traceable proof of completed work |
| ADV-020 Autonomous diagnostics | Detect and investigate faults |
| ADV-021 Controlled self-repair | Authorised repair with rollback |
| ADV-022 System digital twin | Simulate system changes |
| ADV-023 Predictive maintenance | Identify likely hardware failures |
| ADV-024 Configuration simulation | Test settings before deployment |
| ADV-025 Universal rollback | Recover from supported system modifications |
| ADV-026 Temporal workspace | Inspect historical project states |
| ADV-027 Federated application marketplace | Interoperable software distribution |
| ADV-028 Decentralised identity | Portable identity credentials |
| ADV-029 Verifiable credentials | Education and professional certificates |
| ADV-030 Offline-first marketplace | Cached commerce and later reconciliation |
| ADV-031 Distributed knowledge synchronisation | Share authorised information |
| ADV-032 Personal model ownership | Local user-controlled AI models |
| ADV-033 Model provenance registry | Track model and dataset origins |
| ADV-034 AI capability marketplace | Discover approved models and tools |
| ADV-035 Hardware-aware AI scheduling | Select suitable computational resources |
| ADV-036 Quantum workload broker | Dispatch specialised quantum tasks |
| ADV-037 Ternary execution environment | Experimental multivalued computation |
| ADV-038 Neuromorphic workload broker | Dispatch supported neural workloads |
| ADV-039 Carbon-aware scheduling | Schedule flexible work around energy availability |
| ADV-040 Repairability dashboard | Hardware health and repair information |
| ADV-041 Resource lifecycle management | Track component reuse and replacement |
| ADV-042 Universal accessibility engine | Adapt interaction across applications |
| ADV-043 Real-time translation layer | Translate supported communications |
| ADV-044 Universal spatial workspace | Consistent 2D and 3D environments |
| ADV-045 Robotics integration layer | Authorised robot and sensor control |
| ADV-046 Scientific experiment environment | Design and record experiments |
| ADV-047 Engineering simulation environment | Model physical and digital systems |
| ADV-048 Personal learning engine | Adaptive education and skills development |
| ADV-049 Emergency offline environment | Essential tools during network outages |
| ADV-050 System-wide policy engine | Consistent governance across components |
| ADV-051 Cryptographic agility | Replace cryptographic algorithms safely |
| ADV-052 Software supply-chain registry | Verify packages and dependencies |
| ADV-053 Application interoperability graph | Discover compatible workflows |
| ADV-054 Universal automation engine | Event-driven cross-application workflows |
| ADV-055 Privacy-preserving analytics | Local and controlled data analysis |
| ADV-056 Multi-device parental controls | Consistent child protection policies |
| ADV-057 Personal cloud federation | Combine authorised storage and compute |
| ADV-058 Local internet services | Operate selected services without public internet |
| ADV-059 Network resilience engine | Switch between available communications |
| ADV-060 Continuous engineering environment | Research, build, test and improve software |

## Explicit limitations

- This is a capability-level research inventory, not an exhaustive version-by-version package scan or a claim that any listed system component is implemented.
- Some registry entries are kernels, security frameworks or execution environments rather than complete consumer OSes.
- Historical/discontinued systems and research projects are design references, not supported production dependencies.
- Quantum, ternary, neuromorphic, biological and unconventional computing items are specialised research/proposed adapters, not standard kernel capabilities.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, AI registry/protocols, governance/security tooling) — not parity.
- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.
- ARC, CFG, ADV, layer and mode identifiers are proposed classifications, not replacements for existing canonical IDs; 620/620 registry unchanged.

# Manus AI reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied Manus functional inventory mapped to Aetherius architecture. **No Manus parity, internal-source audit or implementation completion is claimed.**

Sections: 44 · Products: 21 · Assistant apps: 14 · Agent orchestration mechanisms: 23 · EXT proposals: 50 · Checklist items: 28

## Section crosswalk

| Ref ID | Manus inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| MNS-01 | Manus AI product ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-02 | Desktop, tablet and mobile architecture | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-03 | AI assistant applications | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| MNS-04 | Workspace and interface features | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-05 | Research and intelligence applications | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | REFERENCE_BASELINE_ONLY |
| MNS-06 | Office and productivity applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-07 | Creative design and multimedia applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-08 | Software development applications | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| MNS-09 | Game development | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| MNS-10 | Business and enterprise applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-11 | Education and learning applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-12 | Three primary execution environments | `virtualisation_compatibility` | `VIRT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-13 | Cloud sandbox mechanisms | `virtualisation_compatibility` | `VIRT` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-14 | Persistent Cloud Computer | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-15 | Local computer integration | `physical_and_virtual_hardware` | `HW` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-16 | Browser architecture (Cloud Browser / My Browser) | `networking_and_distributed_computing` | `NET` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-17 | Agent orchestration mechanisms | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| MNS-18 | Autonomous execution lifecycle (conceptual) | `system_services` | `SYS` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| MNS-19 | Wide Research architecture | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | REFERENCE_BASELINE_ONLY |
| MNS-20 | Agent Skills and marketplace | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-21 | Automation and background processing | `system_services` | `SYS` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| MNS-22 | Communication and messaging integrations | `networking_and_distributed_computing` | `NET` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| MNS-23 | Productivity and collaboration connectors | `networking_and_distributed_computing` | `NET` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-24 | Development and infrastructure connectors | `networking_and_distributed_computing` | `NET` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-25 | Commercial and specialist connectors | `networking_and_distributed_computing` | `NET` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-26 | Integration architecture | `networking_and_distributed_computing` | `NET` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| MNS-27 | Master settings inventory | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-28 | Local computer settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-29 | Cloud Computer settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-30 | Browser settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-31 | Connector and API settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-32 | Enterprise and administrative settings | `security_privacy_sovereignty` | `GOV` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-33 | Documented security mechanisms | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| MNS-34 | Additional security mechanisms to include | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PROPOSED_EXTENSION |
| MNS-35 | Backend architectural requirements | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-36 | AI model infrastructure | `aetherius_one_ai_intelligence` | `AI` | Genesis-Model | PARTIAL_LOCAL_ANALOGUE |
| MNS-37 | Memory and knowledge architecture | `genesis_persistent_intelligence` | `GEN` | Genesis-Model | PARTIAL_LOCAL_ANALOGUE |
| MNS-38 | Conventional operating-system capabilities not replaced | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| MNS-39 | Additional operating-system applications beyond Manus | `store_and_application_ecosystem` | `APP` | Aetherius-OS | PROPOSED_EXTENSION |
| MNS-40 | Advanced agent mechanisms beyond Manus (EXT-001–050) | `system_services` | `INF` | Aetherius-One | PROPOSED_EXTENSION |
| MNS-41 | Integration into existing Aetherius projects | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| MNS-42 | Recommended implementation priorities | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| MNS-43 | Interactive architecture review checklist | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| MNS-44 | Official reference resources | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- Products: 21; platform matrix rows: 14; assistant apps: 14; workspace features: 25
- Research: 20; office: 20; creative/multimedia: 19; software dev: 25; game dev: 15; business: 23; education: 13
- Execution environments: 3; cloud sandbox mechanisms: 23; cloud computer: 17; local computer: 18; browser entries: 10
- Agent orchestration: 23; Wide Research: 11; skills marketplace: 9; automation: 15
- Connectors: communication 8, productivity 15, dev/infra 14, commercial 15; integration mechanisms: 16
- Settings: master 20, local computer 8, cloud computer 9, browser 9, connector/API 8, enterprise 11
- Security documented: 15; additional security proposals: 34; backend infra: 34; model infra core 12 + additional 19; memory architecture: 22
- OS gaps: 21; additional OS applications: 30; EXT agent proposals: 50; mappings: 28; priorities: 7; checklist: 28; resources: 9

## Key limitation notes

- Platform: Desktop installations can act as local execution hosts; mobile devices primarily access intelligence and remote execution services.
- Sandbox: Exact container, hypervisor, kernel and isolation implementation is proprietary/unverified.
- Local computer: Desktop host must remain powered on with Manus desktop app running for remote local execution.
- Browser: My Browser documented for Chrome and Edge; availability depends on subscription/rollout.
- Lifecycle: Autonomous execution lifecycle is a conceptual loop, not a disclosed Manus source-code implementation.
- Education: Manus can generate/support these applications; a complete first-party LMS is not established by reviewed documentation.
- Security: Vendor-documented claims in Manus Trust Center, not an independent security audit.
- Backend: Backend requirements are typical for a Manus-class system; exact Manus implementation is not publicly confirmed.
- Priorities: Proposed implementation sequencing, not an assessment of current repository completion status.
- Checklist: Coverage checklist is not a live repository audit or implementation-completion measurement.

## Additional operating-system application families

Communication, Productivity, Internet, Social networking, E-commerce, E-learning, Employment, Finance, Trading, Multimedia, Engineering, Science, Manufacturing, Healthcare, Cybersecurity, Gaming, Robotics, Smart home, Transportation, Spatial computing, Accessibility, Blockchain, Decentralised communication (Nostr, federated and peer-to-peer services), Quantum computing, Ternary computing, System utilities, Developer ecosystem, Application distribution, Digital identity, Knowledge management

## EXT-001–050 proposed advanced agent mechanisms

| Mechanism |
|---|
| EXT-001 Autonomous engineering lifecycle |
| EXT-002 Recursive task decomposition |
| EXT-003 Hierarchical agent teams |
| EXT-004 Independent critic agents |
| EXT-005 Independent verification agents |
| EXT-006 Agent consensus mechanisms |
| EXT-007 Evidence-backed completion |
| EXT-008 Requirement traceability |
| EXT-009 Persistent project recovery |
| EXT-010 Autonomous debugging |
| EXT-011 Continuous improvement loops |
| EXT-012 Anti-stagnation mechanisms |
| EXT-013 Bounded retry policies |
| EXT-014 Risk-adaptive execution |
| EXT-015 Agent reputation systems |
| EXT-016 Agent capability qualification |
| EXT-017 Agent isolation verification |
| EXT-018 Distributed agent networks |
| EXT-019 Agent-to-agent communication |
| EXT-020 Local-first agent execution |
| EXT-021 Offline autonomous operation |
| EXT-022 Cross-device workload migration |
| EXT-023 Distributed computing |
| EXT-024 Peer-to-peer worker discovery |
| EXT-025 User-owned cloud infrastructure |
| EXT-026 Self-hosted deployment |
| EXT-027 Multi-provider intelligence |
| EXT-028 Native intelligence development |
| EXT-029 Model-independent tool execution |
| EXT-030 Hardware-aware scheduling |
| EXT-031 Energy-aware computing |
| EXT-032 Autonomous resource optimisation |
| EXT-033 Persistent digital identity |
| EXT-034 Personal knowledge ownership |
| EXT-035 Digital twin environments |
| EXT-036 Physical robotics integration |
| EXT-037 Sensor integration |
| EXT-038 Multimodal environmental awareness |
| EXT-039 Scientific hypothesis management |
| EXT-040 Experiment design and tracking |
| EXT-041 Automated reproducibility testing |
| EXT-042 Engineering simulation orchestration |
| EXT-043 Patent and invention management |
| EXT-044 Cross-disciplinary research agents |
| EXT-045 Autonomous software maintenance |
| EXT-046 Controlled self-improvement |
| EXT-047 Versioned intelligence capabilities |
| EXT-048 Decentralised application infrastructure |
| EXT-049 Owner-controlled governance |
| EXT-050 Cryptographically verifiable execution |

## Proposed project mapping

| Manus capability | Aetherius project |
|---|---|
| General AI agent | Aetherius ONE |
| Agent orchestration | Aetherius ONE |
| Native intelligence | Genesis |
| Wide Research | Aetherius ONE and Genesis |
| Cascade-style project continuity | Genesis and IDE |
| Personal agents | Genesis Human |
| AI model infrastructure | Genesis Model |
| Cognition and planning | Genesis Organism |
| My Computer | Agent Bridge |
| My Browser | Agent Bridge |
| Cloud Browser | Agent Bridge |
| Temporary sandbox | Agent Bridge worker infrastructure |
| Cloud Computer | Aetherius cloud infrastructure |
| Studio | IDE Workspace |
| Web App Builder | IDE Workspace |
| Mobile App Builder | IDE Workspace |
| Desktop App Builder | IDE Workspace |
| Game development | IDE Workspace |
| Skills | Aetherius ONE |
| Skills marketplace | Aetherius Store |
| Application marketplace | Aetherius Store |
| MCP connectors | Agent Bridge |
| API integration | Agent Bridge |
| Automation | Aetherius ONE |
| Operating-system settings | Aetherius OS |
| Local and cloud execution | Aetherius OS and Agent Bridge |
| Security and permissions | Aetherius OS and Agent Bridge |
| Independent verification | Aetherius ONE engineering harness |

## Implementation priorities (proposed)

- 01 Execution foundation: local workers, temporary sandboxes, persistent cloud computers, device bridges and secure execution
- 02 Intelligence foundation: agent orchestration, Genesis integration, model routing, planning, memory and recovery
- 03 Autonomous engineering: research, development, testing, independent verification and evidence-backed completion
- 04 Unified workspace: desktop, tablet, mobile, browser, IDE, Studio and project continuity
- 05 Application ecosystem: productivity, business, science, education, commerce, social, engineering and multimedia
- 06 Extensibility and distribution: skills, plugins, MCP, APIs, marketplace, SDKs and third-party development
- 07 Advanced operating system: native installation, kernel infrastructure, drivers, offline operation and cross-device compatibility

## Architecture review checklist

Unified AI workspace, Desktop, tablet and mobile clients, Autonomous agent runtime, Parallel research agents, Personal agents, Local computer integration, Local browser operator, Cloud browser, Temporary execution sandbox, Persistent cloud computer, Remote device management, Model orchestration, Project knowledge and continuity, Agent skills and marketplace, Scheduled and event-driven automation, MCP and API connectors, Office and productivity applications, Creative studio and multimedia, Full-stack software development, Mobile and desktop application development, Game development, Hosting and deployment, Business and enterprise applications, Security and permissions, Resource and budget management, Evidence and independent verification, Offline and local-first execution, Native operating-system infrastructure

## Explicit limitations

- Manus is an AI-native autonomous-agent and virtual-computer platform, not a conventional bootable OS; host OS supplies kernel/drivers/hardware management.
- Vendor documentation and Trust Center claims were not independently audited here; proprietary source, model architecture, configuration schemas and infrastructure topology were unavailable.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, agent approval/automation simulation, communication sim, hybrid memory, governance/security tooling, dev workspace) — not parity.
- Cloud sandbox isolation implementation is unverified; local computer requires powered-on desktop with app running; browser/platform availability varies by plan/region.
- Memory entries distinguish documented/core from unverified and proposed; EXT-001–050 are proposed extensions, not disclosed Manus features.
- Checklist 0/28 is coverage-review metadata only, not implementation-completion measurement.
- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.
- Mappings/priorities/extensions are proposed references, not replacements for canonical IDs; 620/620 registry unchanged.

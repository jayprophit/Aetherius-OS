# OpenCode AI development environment reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied OpenCode functional inventory mapped to Aetherius architecture. **No OpenCode parity, source-code audit or implementation completion is claimed.**

Sections: 22 · Apps: 15 · Platforms: 16 · Official agents: 7 · Specialist agents: 29 · Model mechanisms: 20 · Tools: 23 · MCP categories: 24 · Integration mappings: 10

## Section crosswalk

| Ref ID | OpenCode inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| OPC-01 | Cross-platform application ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OPC-02 | OpenCode architectural layers (conceptual) | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OPC-03 | Application and workspace mechanisms | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| OPC-04 | AI agent architecture | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| OPC-05 | AI model and provider architecture | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| OPC-06 | Tool and execution mechanisms | `system_services` | `SYS` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| OPC-07 | Browser and web-development architecture | `ui_ux` | `UI` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| OPC-08 | Programming language and development ecosystem | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| OPC-09 | Model Context Protocol (MCP) architecture | `networking_and_distributed_computing` | `NET` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| OPC-10 | Plugin and extension architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OPC-11 | Skills, instructions and command systems | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| OPC-12 | Session, memory and knowledge architecture | `genesis_persistent_intelligence` | `GEN` | Genesis-Model | PARTIAL_LOCAL_ANALOGUE |
| OPC-13 | Settings and configuration inventory | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OPC-14 | Configuration files and directory architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OPC-15 | Security and governance architecture | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| OPC-16 | Git and autonomous development architecture | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| OPC-17 | What OpenCode lacks compared with a complete OS | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| OPC-18 | General-purpose applications missing from OpenCode | `store_and_application_ecosystem` | `APP` | Aetherius-OS | PROPOSED_EXTENSION |
| OPC-19 | Advanced mechanisms worth incorporating beyond OpenCode | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| OPC-20 | Integration into Aetherius ecosystem | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| OPC-21 | Official resources for engineering research | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OPC-22 | Overall assessment and valuable concepts | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- Apps: 15; platforms: 16; workspace mechanisms: 27
- Official agents: 7; configurable specialist agents: 29
- Model/provider mechanisms: 20; provider categories: 9; extension proposals: 10
- Tools: 23; development operations: 14; browser mechanisms: 15
- Language fields: 16; language intelligence mechanisms: 12
- MCP mechanisms: 12; MCP application categories: 24
- Plugin mechanisms: 15; proposed extension requirements: 15
- Skill/instruction mechanisms: 12; skill libraries: 15
- Session/memory entries: 24; settings: general 11, appearance 12, AI 15, agent 13, tools/permissions 16, network 10, enterprise 12
- Permission decisions: allow, ask, deny; config locations: 8; project layout entries: 12
- Security/governance mechanisms: 27; Git/development entries: 15
- OS gaps: 29; missing application families: 32; advanced mechanisms: 36
- Aetherius integration mappings: 10; resources: 18; assessment priorities: 15

## Official built-in agents

- Build | Implements software and performs development work
- Plan | Investigates requirements and prepares implementation plans
- General | Delegated research and complex tasks
- Explore | Searches and investigates code and information
- Compaction | Manages conversation context
- Title | Generates session titles
- Summary | Produces session summaries

## Configurable specialist agents

Orchestrator, Supervisor, Researcher, Systems architect, Software engineer, Frontend developer, Backend developer, Full-stack developer, Database engineer, DevOps engineer, Cloud engineer, Security engineer, QA engineer, Testing agent, Debugging agent, Performance engineer, Documentation agent, Code reviewer, Compliance agent, Accessibility agent, Release manager, Recovery agent, Dependency manager, Cost-management agent, Data scientist, Machine-learning engineer, Scientific research agent, Hardware engineering agent, Robotics agent

## Execution tools

Read, Write, Edit, Patch, Glob, Grep, Shell, Subagent, Web search, Web fetch, Question, Skill, Code Mode, Image generation, Session rename, Session move, Worktree creation, Worktree listing, Worktree removal, MCP resource discovery, MCP resource reading, Custom tools, Browser tools

## Architecture note

OpenCode relies on the host OS for hardware access, process management, memory allocation, networking and device drivers; conceptual decomposition is not an official source-code diagram.

## Model-management extensions (proposed)

These are proposed engineering extensions, not assumed OpenCode capabilities.

Automatic model routing, Fallback chains, Model ensembles, Consensus reasoning, Independent verification, Dynamic cost optimisation, Offline-first selection, Distributed inference, Model benchmarking, Workload-specific model allocation

## Session and memory distinction

Conversation persistence is not autonomous learning or modification of a model's neural weights.

## Permission and security distinction

OpenCode permission system is not equivalent to kernel-enforced process isolation; default policies can permit broad access including outside the project directory. Secure autonomous execution needs explicit restrictions and independent execution boundaries.

## Autonomous engineering loop note

Proposed extension to Autonomous Engineering and Continuous Improvement Protocol v2.0: durable checkpoints, bounded retries, independent verification, resource governance, recovery, and separate implementation/publication/deployment approvals.

## Configuration example note

Illustrative V2 JSON permission example in the source inventory is not an independently tested production security policy.

## Integration into Aetherius ecosystem (proposed)

| Project | Responsibilities |
|---|---|
| Aetherius-OS | System interfaces, applications, native runtime and device integration |
| Aetherius-ONE | Agent orchestration, model management, skills and autonomous workflows |
| Genesis-Organism | Identity, cognition, reasoning, memory and planning |
| Genesis-Model | First-party model and inference capabilities |
| Genesis-Human | Human-facing interaction and embodiment interfaces |
| Agent-Bridge | Secure tool execution, MCP, APIs, workers and interoperability |
| IDE-Workspace | Code editing, terminal, browser, projects and development interfaces |
| Pi-Agent | Transitional agent execution and engineering foundation |
| Hive Mind / REA | Coordinated multi-agent workflows and knowledge sharing |
| Aetherius-Store | Applications, plugins, skills, agents and model distribution |

## Proposed advanced mechanisms

Agent-to-Agent protocols, Distributed agent networks, Local-first AI, Federated learning, Knowledge graphs, Graph RAG, Hybrid RAG, Neuro-symbolic AI, Formal verification, World models, Digital twins, Event-driven architecture, Event sourcing, CRDTs, WebAssembly, Capability-based security, Confidential computing, Trusted execution environments, Post-quantum cryptography, Decentralised identity, Nostr integration, Peer-to-peer networking, Edge computing, Distributed GPU computing, Neuromorphic computing, Ternary computing, Quantum-classical integration, Spatial computing, Voice intelligence, Computer vision, Robotic interfaces, Digital organism architecture, Continuous benchmarking, Self-diagnostics, Governed self-repair, Governed self-improvement

## Explicit limitations

- OpenCode is an AI development environment/coding agent, not a conventional operating system with kernel, drivers or general-purpose OS ecosystem.
- Native, host-dependent integration and proposed capabilities are distinguished; availability varies by version, host tools and permissions.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, agent approval/tooling, MCP/communication sim, hybrid memory, governance/security tooling, IDE workspace) — not parity.
- Permission rules are not kernel-enforced isolation; default policies may be broad. Example JSON is illustrative, not a tested production policy.
- Session persistence is not model retraining/learning; proposed memory and advanced mechanisms are not implemented capabilities.
- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.
- Aetherius mappings and extensions are proposed references, not replacements for existing canonical IDs; 620/620 registry unchanged.

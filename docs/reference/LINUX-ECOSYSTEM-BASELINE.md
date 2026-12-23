# Linux ecosystem reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied reference inventory mapped to Aetherius architecture. **No Linux parity or implementation completion is claimed.**

Sections: 50 · Distribution categories: 19 · Beyond-Linux extensions: 70 · Architectural domains: 12 · Research registries: 22

## Section crosswalk

| Ref ID | Linux inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| LNX-01 | Linux distributions and ecosystems | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-02 | Desktop and mobile environments | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-03 | Operating-system layers | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-04 | Kernel mechanisms | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| LNX-05 | Firmware, boot and installation | `firmware_boot_installation` | `BOOT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-06 | System services and background mechanisms | `system_services` | `SYS` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| LNX-07 | System settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-08 | Appearance and personalisation | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-09 | Display and graphics settings | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-10 | Network and connectivity settings | `networking_and_distributed_computing` | `NET` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| LNX-11 | Sound, camera and multimedia settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-12 | Input and peripheral settings | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-13 | Battery, energy and thermal settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-14 | Accessibility | `ui_ux` | `ACC` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-15 | Essential system applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-16 | Smartphone and tablet applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-17 | Office and document applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-18 | Internet and web applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-19 | Communication and collaboration | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-20 | Photography, graphics and design | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-21 | Video, television and streaming | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-22 | Audio and music production | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-23 | Gaming and interactive entertainment | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-24 | Engineering, CAD and manufacturing | `scientific_engineering_stack` | `ENG` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-25 | Science and research | `scientific_engineering_stack` | `SCI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-26 | Education and e-learning | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-27 | Integrated development environments | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| LNX-28 | Programming languages and runtimes | `universal_runtime` | `RUN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-29 | Development mechanisms | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| LNX-30 | Application frameworks and graphical infrastructure | `universal_runtime` | `RUN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-31 | Application stores and package management | `store_and_application_ecosystem` | `STORE` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-32 | Virtualisation and emulation | `virtualisation_compatibility` | `VIRT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-33 | Filesystems and storage | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-34 | Linux filesystem hierarchy | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-35 | Configuration mechanisms | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-36 | Backup, synchronisation and disaster recovery | `system_services` | `REL` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-37 | Security architecture | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| LNX-38 | Privacy and identity management | `security_privacy_sovereignty` | `PRIV` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| LNX-39 | Artificial intelligence applications | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| LNX-40 | Automation mechanisms | `system_services` | `SYS` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| LNX-41 | Server infrastructure | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-42 | Business, finance and commerce | `store_and_application_ecosystem` | `STORE` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-43 | Social media and digital communities | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-44 | Hardware support and device management | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-45 | IoT, smart home and robotics | `networking_and_distributed_computing` | `NET` | Agent-Bridge | REFERENCE_BASELINE_ONLY |
| LNX-46 | Device convergence and continuity | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-47 | Command-line tools and administration | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-48 | Extensions, plugins and extensibility | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-49 | Advanced and experimental computing | `universal_runtime` | `RUN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| LNX-50 | Missing or fragmented capabilities (EXT-001–EXT-070) | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |

## Beyond-Linux extension IDs

`EXT-001`, `EXT-002`, `EXT-003`, `EXT-004`, `EXT-005`, `EXT-006`, `EXT-007`, `EXT-008`, `EXT-009`, `EXT-010`, `EXT-011`, `EXT-012`, `EXT-013`, `EXT-014`, `EXT-015`, `EXT-016`, `EXT-017`, `EXT-018`, `EXT-019`, `EXT-020`, `EXT-021`, `EXT-022`, `EXT-023`, `EXT-024`, `EXT-025`, `EXT-026`, `EXT-027`, `EXT-028`, `EXT-029`, `EXT-030`, `EXT-031`, `EXT-032`, `EXT-033`, `EXT-034`, `EXT-035`, `EXT-036`, `EXT-037`, `EXT-038`, `EXT-039`, `EXT-040`, `EXT-041`, `EXT-042`, `EXT-043`, `EXT-044`, `EXT-045`, `EXT-046`, `EXT-047`, `EXT-048`, `EXT-049`, `EXT-050`, `EXT-051`, `EXT-052`, `EXT-053`, `EXT-054`, `EXT-055`, `EXT-056`, `EXT-057`, `EXT-058`, `EXT-059`, `EXT-060`, `EXT-061`, `EXT-062`, `EXT-063`, `EXT-064`, `EXT-065`, `EXT-066`, `EXT-067`, `EXT-068`, `EXT-069`, `EXT-070`

## Architectural domains

`native_os`, `universal_runtime`, `aetherius_one`, `genesis`, `agent_bridge`, `ide_workspace`, `application_ecosystem`, `device_ecosystem`, `data_infrastructure`, `security_infrastructure`, `advanced_computing`, `continuous_improvement`

## Explicit limitations

- This is a reference/capability inventory map, not evidence that Linux capabilities are implemented in Aetherius OS.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local artefacts (kernel/HAL sim, service/governance tooling, mesh/network simulations, AI registry/protocol modules, IDE workspace, command automation)—not parity.
- Individual package availability, licensing, hardware compatibility and maturity require separate verification.
- EXT-001–EXT-070 and architectural domains are proposed integration directions, not implemented features.
- Any future master OS registry must deduplicate Linux, Microsoft, Apple and other inventories preserving existing permanent IDs.

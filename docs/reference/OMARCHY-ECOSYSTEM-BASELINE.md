# Omarchy OS reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied Omarchy desktop/Linux inventory mapped to Aetherius architecture. **No Omarchy parity, installed-package or implementation completion is claimed.**

Sections: 25 · Core stack: 19 · Desktop mechanisms: 26 · Native apps: 24 · Web apps: 21 · Browsers: 9 · Office apps: 21 · Terminal apps: 34 · AI apps: 22 · OMA mechanisms: 40

## Section crosswalk

| Ref ID | Omarchy inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| OMR-01 | Core operating-system architecture | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| OMR-02 | Desktop environment and graphical interface | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-03 | Native and graphical applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-04 | Web applications and cloud services | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-05 | Web browsers | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-06 | Office and productivity applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-07 | File and storage management | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-08 | Software development and programming | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| OMR-09 | Terminal applications and command-line mechanisms | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-10 | Artificial intelligence and autonomous agents | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| OMR-11 | Graphics, design, engineering and scientific applications | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| OMR-12 | Multimedia and creative applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-13 | Gaming and entertainment | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-14 | Complete system settings and configuration inventory | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-15 | Configuration files and internal mechanisms | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-16 | Central system command interface | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-17 | Keyboard shortcut architecture | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-18 | Tablet operating-system capabilities | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-19 | Mobile operating-system capabilities | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-20 | Cross-platform and cross-device compatibility | `virtualisation_compatibility` | `VIRT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-21 | Omarchy mechanisms worth incorporating (OMA-001–040) | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| OMR-22 | Missing ecosystem capabilities for Aetherius OS | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| OMR-23 | Overall architectural comparison | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-24 | Official resources and technical references | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| OMR-25 | Read-only installed inventory commands | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Key reference families

- Native apps: 24; web apps: 15 default + 6 optional
- Browsers: 9; office/productivity apps: 21; storage mechanisms: 26
- Dev editors/IDEs: 18; language categories: 11; dev mechanisms: 22
- Terminal apps/tools: 34; AI apps/mechanisms: 22; potential AI extensions: 7
- Graphics/engineering/science apps: 35; multimedia/creative: 24; gaming: 22
- Settings groups: 11; config locations: 32; shortcuts: 16
- Tablet capabilities: 30; tablet apps: 11; mobile capabilities: 40; mobile Linux projects: 6
- Cross-platform/device scenarios: 24; OMA mechanisms: 40; missing ecosystem items: 46
- Official resources: 18; read-only inventory commands: 22

## OMA mechanisms proposed for Aetherius OS

| ID | Mechanism | Priority |
|---|---|---|
| OMA-001 | Unified graphical and terminal system management | Critical |
| OMA-002 | Configuration-as-code | Critical |
| OMA-003 | Automated installation | Critical |
| OMA-004 | Modular package management | Critical |
| OMA-005 | User/system configuration separation | Critical |
| OMA-006 | System snapshots and rollback | Critical |
| OMA-007 | Secure update channels | Critical |
| OMA-008 | Unified application launcher | High |
| OMA-009 | Web-to-desktop application conversion | High |
| OMA-010 | Dynamic window tiling | High |
| OMA-011 | Floating window management | High |
| OMA-012 | Intelligent workspace organisation | High |
| OMA-013 | Keyboard shortcut architecture | High |
| OMA-014 | Unified clipboard history | High |
| OMA-015 | System-wide theme synchronisation | High |
| OMA-016 | Wallpaper-derived themes | Medium |
| OMA-017 | Local network file sharing | High |
| OMA-018 | Automated developer environment provisioning | High |
| OMA-019 | Integrated AI agent panel | Critical |
| OMA-020 | Local AI model integration | Critical |
| OMA-021 | AI media generation | High |
| OMA-022 | System-wide OCR | High |
| OMA-023 | System-wide dictation | High |
| OMA-024 | Integrated screen capture | High |
| OMA-025 | Media transcoding | Medium |
| OMA-026 | Markdown-first productivity | High |
| OMA-027 | Portable user configurations | High |
| OMA-028 | Application-specific window rules | High |
| OMA-029 | Extensible system panels | High |
| OMA-030 | Lightweight desktop operation | High |
| OMA-031 | Hardware authentication | Critical |
| OMA-032 | Reproducible system provisioning | Critical |
| OMA-033 | Native and web application coexistence | Critical |
| OMA-034 | Developer-first terminal environment | High |
| OMA-035 | Gaming compatibility layer | High |
| OMA-036 | Custom distribution branding | Medium |
| OMA-037 | Community package ecosystem | High |
| OMA-038 | System configuration migration | Critical |
| OMA-039 | Automated service installation | High |
| OMA-040 | Open-source modular architecture | Critical |

## Missing ecosystem capabilities proposed for Aetherius OS

First-party smartphone OS, First-party tablet OS, Browser-native OS, Universal application framework, Unified app marketplace, Persistent personal intelligence, Autonomous agent orchestration, Universal tool interoperability, Integrated development environment, Cross-device AI memory, E-commerce, E-learning, Social networking, Job searching, Business management, Financial management, Investment analysis, Digital identity, Blockchain, Nostr, Digital wallet, Parental controls, Child education, Family management, Health integration, Smart home, Robotics, Automotive, Wearables, Spatial computing, Scientific computing, Engineering, Quantum computing, Ternary computing, Distributed computing, Cloud computing, Universal search, Cross-device continuity, AI accessibility, Disaster recovery, Sustainability, Enterprise management, Digital twin, Universal automation, Knowledge graphs, Offline-first operation

## Explicit limitations

- Omarchy is an Arch Linux + Hyprland desktop distribution, not a tablet/smartphone OS; tablet and mobile sections are potential adaptations/extensions.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, dev workspace, AI protocol/registry/hybrid knowledge simulation) — not parity.
- `PARTIAL_LOCAL_ANALOGUE` and all sections remain L0 reference items until implemented/tested/independently verified.
- Many listed apps/tools are optional or inherited Linux/AUR capabilities, not Omarchy defaults; no installed package manifest is claimed.
- OMA-001–040 are proposed reference mechanisms for this inventory, not verified existing requirement IDs; 620/620 registry unchanged.
- Qualitative comparison profile is not a measured benchmark; quantum/ternary items are experimental research, not inherited kernel features.

# BSD family reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied BSD family inventory mapped to Aetherius architecture. **No BSD parity, porting or implementation completion is claimed.**

Sections: 38 · OS family entries: 22 · Architecture layers: 14 · Kernel mechanisms: 28 · Desktop environments: 27 · Security entries: 45 · Networking entries: 43 · Unique BSD technologies: 22 · Adoption priorities: 24

## Section crosswalk

| Ref ID | BSD inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| BSD-01 | BSD operating-system family | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-02 | Operating-system architecture kernel upwards | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| BSD-03 | Kernel-level mechanisms | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| BSD-04 | Boot, installation and recovery systems | `kernel` | `KRN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-05 | Hardware and device management | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| BSD-06 | Desktop environments and graphical interfaces | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-07 | Desktop shell mechanisms | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-08 | System settings and control panels | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-09 | Operating-system configuration files | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-10 | System directory architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-11 | File management applications | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-12 | Filesystems and storage mechanisms | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-13 | Package management and application stores | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-14 | Native command-line applications | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-15 | Terminal applications and text editors | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| BSD-16 | Internet and web applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-17 | Communications and social applications | `networking_and_distributed_computing` | `NET` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| BSD-18 | Office and productivity applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-19 | Multimedia, music and video | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-20 | Creative design, CAD and engineering | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| BSD-21 | Software development applications | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| BSD-22 | Scientific research and educational applications | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-23 | Artificial intelligence and machine learning | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| BSD-24 | Networking mechanisms and applications | `networking_and_distributed_computing` | `NET` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| BSD-25 | Cybersecurity, privacy and system protection | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| BSD-26 | Virtualisation, containers and compatibility | `virtualisation_compatibility` | `VIRT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-27 | Server applications and infrastructure | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-28 | System monitoring, diagnostics and maintenance | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-29 | Backup, recovery and data protection | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-30 | Gaming and entertainment | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-31 | Business, commerce and online services | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-32 | Tablet and mobile BSD ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-33 | Embedded systems, appliances and IoT | `networking_and_distributed_computing` | `NET` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-34 | Unique and distinguishing BSD technologies | `kernel` | `KRN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-35 | Capabilities missing or less developed in conventional BSD | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| BSD-36 | BSD technology adoption priorities for Aetherius OS | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| BSD-37 | Official BSD software and research repositories | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| BSD-38 | Overall BSD capability assessment | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- OS family: 22; architecture layers: 14 (kernel to user apps)
- Kernel mechanisms: 28; boot/recovery: 24; hardware categories: 27
- Desktop environments: 27; desktop shell mechanisms: 31; settings categories: 41
- Config files: 46; directories: 35; file apps: 25; filesystems/storage: 38
- Package management: 26; CLI categories: 27; terminal/editors: 31
- Internet/web apps: 32; communications: 25; office/productivity: 43
- Multimedia: 36; creative/CAD/engineering: 31; development: 64
- Scientific/education: 36; AI/ML: 28; networking: 43
- Cybersecurity/privacy: 45; virtualisation/containers: 27; server apps: 57
- Monitoring/diagnostics: 36; backup/recovery: 24; gaming: 23; business/commerce: 33
- Mobile mechanisms: 39; mobile interfaces: 13; embedded/IoT: 27
- Unique BSD technologies: 22; missing/less-developed capabilities: 48; adoption priorities: 24
- Official repositories/resources: 24; assessment areas: 17 (qualitative 1–5 scores, not benchmarks / not measured benchmarks)

## Apple/BSD distinction

Apple systems use XNU hybrid kernel and BSD components; not conventional BSD distributions and apps do not automatically run on FreeBSD/OpenBSD/NetBSD.

## Communications and social reference entries

Pidgin, Gajim, HexChat, WeeChat, Irssi, Nheko, NeoChat, Matrix web clients, Dino, Prosody, Telegram desktop ports/web, WhatsApp web, Discord web, Signal limited community implementations, Browser video conferencing, Linphone, SIP clients, Asterisk, FreeSWITCH, Mattermost, Rocket.Chat, Discourse, Mastodon/ActivityPub clients, Nostr web clients/relay clients, Remote collaboration tools

## Unique BSD technologies to investigate

FreeBSD Jails, Capsicum, Casper, bhyve, Netgraph, VNET, GEOM, OpenZFS integration, pledge, unveil, KARL, PF, CARP and pfsync, HAMMER2, NetBSD portability architecture, pkgsrc, rump kernels, kqueue, CheriBSD, Poudriere, Integrated base system, BSD licensing

## Adoption priorities

| Technology | Priority | Target component |
|---|---|---|
| Capability-based security | Critical | Kernel, Agent Bridge |
| Process isolation | Critical | Kernel, Aetherius ONE |
| Jail-inspired containers | Critical | Runtime, AI workers |
| Privilege separation | Critical | Entire ecosystem |
| Memory protection | Critical | Kernel, application runtime |
| Integrated base system | Critical | Aetherius OS |
| Hardware abstraction | Critical | Cross-device platform |
| Signed package management | Critical | Aetherius Store |
| Network isolation | Critical | Agent Bridge |
| ZFS-inspired snapshots | Critical | Storage, recovery |
| Boot environments | Critical | Updates and rollback |
| System auditing | Critical | Security and governance |
| PF-inspired firewall | High | Network security |
| bhyve-inspired virtualisation | High | Virtual-machine subsystem |
| pkgsrc portability | High | Cross-platform applications |
| CHERI memory capabilities | High, research | Future hardware and kernel |
| Netgraph-inspired networking | High | Network architecture |
| kqueue-style events | High | Runtime and system services |
| HAMMER2-inspired storage | High, research | Filesystem architecture |
| CARP/pfsync | High | Distributed infrastructure |
| Isolated package building | High | Store and development pipelines |
| Rump kernel concepts | Research | Modular compatibility |
| Linux compatibility | High | Application ecosystem |
| Mobile BSD adaptation | Research | Tablet and smartphone platforms |

## Missing or less-developed capabilities proposed for Aetherius OS

Unified desktop settings, Universal application store, Smartphone ecosystem, Tablet ecosystem, Wearable operating system, Spatial computing, AR/VR, Native AI assistant, Autonomous AI agents, AI neural processing, CUDA ecosystem, Universal hardware drivers, Cross-device continuity, Universal clipboard, Device handoff, Universal notifications, Biometric identity, Passwordless authentication, Mobile wallet, Parental controls, Family accounts, Digital wellbeing, Consumer cloud synchronisation, Universal backup interface, Modern gaming, Commercial creative software, Android application compatibility, iOS application compatibility, Windows application compatibility, Linux application compatibility, Docker compatibility, Kubernetes, Universal application sandbox, Per-app sensor permissions, Unified privacy dashboard, Graphical driver management, Firmware update centre, Enterprise device management, App subscriptions and payments, Voice assistant, On-device language models, AI-generated workflows, Quantum computing integration, Ternary computing, Decentralised identity, Blockchain integration, Universal device interoperability, Universal browser OS access

## Explicit limitations

- BSD is a family, not one OS; there is no universal preinstalled application list; distribution/architecture-dependent availability is not claimed.
- Apple systems use XNU with BSD components and are not conventional BSD distributions; no automatic app compatibility between Apple and BSD is claimed.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, communication/mesh simulation, AI registry/protocols, security/governance tooling, dev workspace) — not parity.
- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.
- Adoption priorities and missing-capability proposals are reference/design inputs; 620/620 registry and existing canonical IDs unchanged.
- Assessment scores are qualitative engineering judgements, not measured benchmarks; experimental/porting targets are not completed BSD capabilities.
- Mobile/tablet BSD availability is limited and hardware-dependent; no general smartphone/tablet ecosystem is claimed.

# Universal operating-system master architecture reference baseline

**Status:** owner-supplied Omarchy-adjacent survey plus 60-category master OS architecture/features inventory mapped to Aetherius architecture. **No implementation or independent verification claim is made.**

Master sections: 60 · Similar OS entries: 31 · Omarchy alternatives: 15 · Priority projects: 25 · Layered architecture: 20 · Deployment modes: 20 · Central app concepts: 25 · Required registries: 25 · Completion criteria: 12

## Master section crosswalk

| Ref ID | Master inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| UOS-01 | Kernel architecture | `kernel` | `KRN` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| UOS-02 | Boot and initialisation architecture | `kernel` | `KRN` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-03 | Hardware and device architecture | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| UOS-04 | System services and initialisation | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-05 | Filesystem and storage architecture | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-06 | Operating-system installation | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-07 | Declarative configuration and provisioning | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-08 | Package and application management | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-09 | Display server and compositor | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-10 | Window management | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-11 | Desktop shell | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-12 | Tablet architecture | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-13 | Mobile architecture | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-14 | Interface customisation and personalisation | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-15 | Main system settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-16 | Advanced configuration mechanisms | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-17 | Essential built-in applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-18 | File manager architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-19 | Productivity and office applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-20 | Communication and social applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-21 | Internet and browser architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-22 | Creative and multimedia applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-23 | Engineering and manufacturing applications | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| UOS-24 | Scientific research applications | `development_environment` | `QA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-25 | Developer workstation | `development_environment` | `IDE` | IDE-Workspace | PARTIAL_LOCAL_ANALOGUE |
| UOS-26 | Terminal and command-line ecosystem | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| UOS-27 | Development language support | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| UOS-28 | Software-development lifecycle | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| UOS-29 | Security architecture | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| UOS-30 | Privacy and permission settings | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| UOS-31 | Backup, recovery and resilience | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-32 | Networking architecture | `networking_and_distributed_computing` | `NET` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| UOS-33 | Cross-device architecture | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| UOS-34 | Virtualisation and application compatibility | `virtualisation_compatibility` | `VIRT` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-35 | Native AI architecture | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| UOS-36 | AI models and inference | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| UOS-37 | AI agent mechanisms | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| UOS-38 | AI assistant applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-39 | AI settings and governance | `security_privacy_sovereignty` | `GOV` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| UOS-40 | E-commerce and marketplace architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-41 | E-learning and education architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-42 | Employment and professional ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-43 | Business and enterprise applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-44 | Financial and digital asset ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-45 | Gaming and entertainment architecture | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-46 | Smart television and media centre | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-47 | Automotive operating environment | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-48 | Wearables and smart devices | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-49 | AR, VR and spatial computing | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-50 | Robotics, IoT and embedded systems | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-51 | Quantum, ternary and heterogeneous computing | `kernel` | `KRN` | Aetherius-OS | PROPOSED_EXTENSION |
| UOS-52 | Data and knowledge architecture | `data_and_storage` | `DATA` | Aetherius-OS | PARTIAL_LOCAL_ANALOGUE |
| UOS-53 | Sustainability and resource efficiency | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-54 | Reference architecture comparison | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-55 | Complete layered target architecture (20 layers) | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| UOS-56 | Universal deployment modes | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| UOS-57 | Central management applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | PROPOSED_EXTENSION |
| UOS-58 | Hidden infrastructure and operational requirements | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| UOS-59 | Required architecture registries | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| UOS-60 | Completion criteria and acceptance gate | `security_privacy_sovereignty` | `GOV` | Aetherius-OS | PROPOSED_EXTENSION |

## Reference project survey

### Operating systems similar to Omarchy

Omarchy | Arch Linux | Preconfigured Hyprland developer environment, Omakub | Ubuntu | Opinionated developer workstation configuration, CachyOS | Arch Linux | Performance-optimised OS, EndeavourOS | Arch Linux | Lightweight flexible desktop installation, Garuda Linux | Arch Linux | Performance, gaming and recovery, Manjaro | Arch Linux | Accessible desktop experience, Archcraft | Arch Linux | Minimalist customised desktops, ArcoLinux | Arch Linux | Customisation and Linux education, ArchLabs | Arch Linux | Minimalist window-manager environment, Mabox Linux | Manjaro | Lightweight configurable desktop, NixOS | Nix | Declarative reproducible OS, GNU Guix System | Guix | Declarative configuration and transactional upgrades, Fedora Atomic Desktops | Fedora | Image-based desktop architecture, Bluefin | Universal Blue | Cloud-native developer workstation, Aurora | Universal Blue | Integrated KDE desktop experience, Bazzite | Universal Blue | Gaming and cross-device optimisation, Vanilla OS | Debian-based | Immutable container-oriented architecture, openSUSE Aeon | openSUSE | Transactional minimal-maintenance desktop, blendOS | Arch Linux | Multiple Linux distribution environments, Bedrock Linux | Multiple distributions | Combines components from different distributions, Pop!_OS | Ubuntu-based | Productivity engineering and tiling workflows, Solus | Independent | Integrated desktop OS, elementary OS | Ubuntu | Consistent design-focused UX, Zorin OS | Ubuntu | Accessible Windows-like desktop experience, Linux Mint | Ubuntu/Debian | Traditional accessible desktop, Regolith Linux | Ubuntu/Debian | Integrated tiling desktop, Nitrux | Debian-based | Alternative desktop and application architecture, Alpine Linux | Independent | Minimal security-oriented system, Void Linux | Independent | Lightweight runit-based system, Gentoo | Independent | Highly configurable source-based system, Clear Linux | Independent | Historical performance-focused architecture (discontinued)

### Direct Omarchy alternatives

ML4W, HyDE, JaKooLit, end-4 / Illogical Impulse, Dank Linux, Noctalia, Caelestia Shell, AMBXST, Nucleus Shell, Ax-Shell, quickshell-omarchy, fufexan dotfiles, coffebar dotfiles, ML4W OS, PikaOS

### Window managers/compositors

Hyprland, Niri, Sway, i3, SwayFX, River, Wayfire, Labwc, MangoWC, DWL, DWM, AwesomeWM, Qtile, XMonad, BSPWM, Herbstluftwm, LeftWM, EXWM, StumpWM, Openbox, Fluxbox, IceWM, JWM, KWin, Mutter, COSMIC Compositor, Weston, Gamescope, Cage, Mir, Smithay

### Desktop environments

KDE Plasma, GNOME, COSMIC, Cinnamon, Xfce, LXQt, LXDE, MATE, Budgie, Deepin DDE, Pantheon, Enlightenment, Moksha, Trinity, UKUI, Lumina, CDE, GNUstep, Sugar, Phosh, Plasma Mobile, Lomiri, Maui Shell, Sxmo, Glacier

### Shell/framework development

Quickshell, AGS, Astal, Fabric, Eww, Waybar, Polybar, Ironbar, Yambar, Tint2, Conky, Übersicht, Rainmeter, Komorebi, KDE Frameworks, Qt / QML, GTK / Libadwaita, Slint, Iced, egui, Flutter, Tauri, Electron, Avalonia UI, Uno Platform, Fyne, LVGL

### Configuration/provisioning frameworks

Nix, Home Manager, Nix Flakes, Nix-Darwin, GNU Guix, Chezmoi, YADM, GNU Stow, Ansible, Salt, Puppet, Chef, cloud-init, Ignition, Butane, Packer, Distrobox, Toolbox, Devbox, Dev Containers, Flox, Mise, ASDF, Dotbot, Archinstall, Calamares, BlueBuild, bootc, OSTree, rpm-ostree

### Non-Linux environments

AeroSpace (macOS), Yabai (macOS), Amethyst (macOS), Hammerspoon (macOS), Raycast (macOS/Windows), Alfred (macOS), SketchyBar (macOS), Karabiner-Elements (macOS), Komorebi (Windows), GlazeWM (Windows), Zebar (Windows), PowerToys (Windows), Flow Launcher (Windows), AutoHotkey (Windows), Seelen UI (Windows), Windhawk (Windows), Cairo Desktop (Windows), GhostBSD (FreeBSD), NomadBSD (FreeBSD), helloSystem (FreeBSD), MidnightBSD (BSD), DragonFly BSD (BSD)

### Experimental/unconventional OS

Redox OS, SerenityOS, Haiku, Fuchsia, Genode, Sculpt OS, Qubes OS, Tails, Whonix, GrapheneOS, postmarketOS, Ubuntu Touch, Sailfish OS, LuneOS, OpenHarmony, Open webOS, AROS, MorphOS, Plan 9, Inferno, HelenOS, seL4, MINIX 3, GNU Hurd, Unikraft, IncludeOS, MirageOS, WASI, OS.js, daedalOS, Puter, WebVM

### Priority projects

- Omarchy | Automated workstation provisioning | Very high
- Dank Linux | Integrated shell, settings and widgets | Very high
- Noctalia | Modular graphical shell | High
- end-4 | Integrated utilities and intelligent interfaces | High
- Hyprland | Modern graphical composition | Very high
- Niri | Alternative workspace navigation | High
- COSMIC | Rust-based modular desktop | Very high
- KDE Plasma | Comprehensive desktop functionality | Very high
- Quickshell | Programmable graphical interface | Very high
- NixOS | Reproducible system configuration | Very high
- Bluefin | Cloud-native developer architecture | Very high
- bootc | Image-based system deployment | Very high
- Qubes OS | Application and workload isolation | Very high
- Redox OS | Memory-safe OS architecture | High
- seL4 | Formally verified security mechanisms | High
- Genode | Component-based system architecture | High
- OpenHarmony | Distributed cross-device functionality | Very high
- Lomiri | Desktop and mobile convergence | Very high
- GrapheneOS | Mobile security and privacy | High
- Puter | Browser-accessible operating environment | Very high
- WebVM | Browser-based virtualisation | Very high
- WASI | Portable application execution | Very high
- Tauri | Native and web application integration | High
- Distrobox | Cross-distribution compatibility | High
- Ansible | Automated infrastructure provisioning | High

### Proposed feature extensions

Intelligent desktop, Universal graphical shell, Declarative configuration, Dynamic interface engine, Universal application runtime, Secure execution, Distributed computing, Developer workstation, System automation, Resource optimisation, Extensible ecosystem, Offline and online operation

### Proposed architecture layers

- Application ecosystem (Native apps/Web apps/Marketplace)
- Aetherius ONE / Genesis (Intelligence/Agents/Memory/Reasoning)
- Universal graphical shell (Desktop/Mobile/Tablet/Spatial)
- System services (Settings/Automation/Identity/Networking)
- Agent Bridge (Permissions/Tools/Devices/Execution)
- Universal runtime (Native/WASM/Containers/VMs)
- System management (Provisioning/Updates/Recovery)
- Kernel and hardware abstraction (Scheduling/Memory/Drivers/Security)
- Hardware and host platforms (Physical devices/Host OS/Cloud)

## Master inventory families

- Kernel: 20 mechanisms / 11 references; boot: 33; hardware: 17 categories + 9 support mechanisms; system services: 32
- Filesystem categories: 16; installation mechanisms: 35; declarative config: 21; package/application management: 46
- Display compositor: 16; window management: 41; desktop shell: 23; tablet: 36; mobile: 20; personalisation: 41
- Settings categories: 49; advanced config: 34; essential apps: 38; file manager: 42; productivity: 20
- Communication/social: 36; internet/browser: 39; creative: 17; engineering/manufacturing: 41; scientific: 15
- Developer workstation: 22; terminal ecosystem: 24; language support: 34; SDLC: 33
- Security layers: 18 + 8 refs; privacy/permissions: 36; backup/resilience: 33; networking: 19; cross-device: 38; virtualisation/compat: 23
- AI stack: 6; models/inference: 39; agent mechanisms: 23; assistant apps: 26; AI governance settings: 36
- Ecosystem: e-commerce 34, e-learning 18, employment 25, business 30, finance 28, gaming/entertainment 31
- Devices: Smart TV 17, automotive 17, wearables 18, spatial 22, robotics/IoT/embedded 27, emerging compute 16
- Data/knowledge: 32; sustainability: 23; reference comparison projects: 97; layered architecture: 20; deployment modes: 20
- Central management apps: 25; hidden requirement domains: 29; required registries: 25; completion checklist: 12; resources: 28

## Communication and social reference entries

Email, Instant messaging, SMS and RCS, Voice calls, Video calls, Group conferencing, VoIP, SIP communication, Screen sharing, Remote assistance, Contact management, Social networking, Community forums, Groups and channels, Blogging, Microblogging, News aggregation, RSS and Atom feeds, Podcast subscriptions, Livestreaming, Event management, Collaborative workspaces, Federated messaging, Matrix interoperability, ActivityPub interoperability, Nostr interoperability, End-to-end encrypted messaging, Peer-to-peer communication, Offline mesh messaging where supported, Cross-device message synchronisation, AI translation, Meeting transcription, Meeting summarisation, Communication moderation, Spam and abuse prevention, Identity and privacy controls

## Proposed 20-layer target architecture

- 20 Digital ecosystem (Commerce, education, social, employment, business, entertainment)
- 19 Application ecosystem (Native, web, mobile, scientific and engineering applications)
- 18 Marketplace and extensions (Apps, agents, models, plugins, themes and datasets)
- 17 Intelligent experience (Aetherius ONE, Genesis, voice, vision and contextual assistance)
- 16 Universal interface (Desktop, tablet, mobile, automotive, wearable and spatial)
- 15 Graphical shell (Windows, workspaces, widgets, notifications and settings)
- 14 Developer platform (IDE, SDKs, APIs, compilers, testing and deployment)
- 13 Knowledge and data (Databases, search, memory, provenance and synchronisation)
- 12 Automation and orchestration (Workflows, agents, tasks, events and scheduling)
- 11 Agent Bridge (Secure tool, device, service and execution interoperability)
- 10 Identity and governance (Permissions, policies, consent, budgets and audit)
- 09 Application runtime (Native, WASM, containers, virtual machines and compatibility)
- 08 Distributed services (Device discovery, remote execution and resource sharing)
- 07 System services (Processes, sessions, audio, networking and background services)
- 06 System lifecycle (Installation, configuration, packages, updates and recovery)
- 05 Security and isolation (Sandboxing, encryption, verification and access control)
- 04 Kernel architecture (Scheduling, memory, IPC, filesystems and system calls)
- 03 Hardware abstraction (Drivers, firmware, sensors and accelerator interfaces)
- 02 Boot and trust (UEFI, secure boot, hardware trust and initialisation)
- 01 Physical and virtual hardware (CPU, GPU, NPU, storage, devices and remote compute)

## Universal deployment modes

Bare-metal OS, Dual boot, Live OS, Virtual OS, Hosted desktop, Browser OS, PWA, Mobile OS, Mobile application, Tablet OS, Server OS, Cloud OS, Edge OS, Embedded OS, Robotics OS, Automotive environment, Wearable environment, Spatial environment, Offline OS, Hybrid OS

## Proposed central management applications

Aetherius Settings, Aetherius Control Centre, Aetherius System Manager, Aetherius Device Manager, Aetherius Security Centre, Aetherius Network Centre, Aetherius Storage Centre, Aetherius Recovery Centre, Aetherius Update Centre, Aetherius Software Centre, Aetherius Store, Aetherius Workspace, Aetherius IDE, Aetherius Terminal, Aetherius Cloud, Aetherius Virtualisation, Aetherius Knowledge, Aetherius Automation, Aetherius ONE, Genesis, Agent Bridge, Aetherius Family, Aetherius Enterprise, Aetherius Research Lab, Aetherius Mission Control

## Hidden infrastructure domains

Identity, Time, Localisation, Accessibility, Compatibility, Configuration, Reliability, Distributed systems, Synchronisation, Storage, Networking, Security, Supply chain, Privacy, Applications, Performance, Observability, Updates, AI, Agents, Finance, Hardware, Testing, Documentation, Governance, Recovery, Sustainability, Legal, Extensibility

## Required architecture registries

Requirements registry, Architecture registry, Application registry, Feature registry, Mechanism registry, Settings registry, API registry, Protocol registry, Driver registry, Runtime registry, Device registry, Model registry, Agent registry, Tool registry, Plugin registry, Security registry, Dependency registry, Licence registry, Research registry, Evidence registry, Test registry, Failure registry, Release registry, Decision registry, Superseded registry

## Completion criteria (12)

- [ ] Requirement identified
- [ ] Research and provenance recorded
- [ ] Architecture specified
- [ ] Dependencies resolved
- [ ] Implementation completed
- [ ] Integration completed
- [ ] Functional tests passed
- [ ] Security tests passed
- [ ] Compatibility verified
- [ ] Independent verification completed
- [ ] Evidence recorded
- [ ] Release readiness confirmed

## Key limitation notes

- Compatibility: Compatibility is not universal; proprietary apps/drivers/services may need licensing, compatibility layers or original platform.
- Emerging compute: Research/experimental extensions exposed through capability abstraction; not mature universal desktop features.

## Explicit limitations

- This is a consolidated reference/requirements catalogue, not a verified implementation report or exhaustive inventory of every project's configuration keys.
- Reference survey includes complete OSes, desktop environments, compositors, shells, frameworks, configuration systems and experimental architectures; they are not all direct Omarchy replacements.
- Historical/discontinued or experimental projects are design references, not production dependencies.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL sim, resource fabric, mesh/network sim, communication service, AI registry/protocols, hybrid memory/knowledge, governance/security tooling, IDE workspace) — not parity.
- AI, quantum/ternary/heterogeneous, spatial, robotics and ecosystem sections include proposals/research and are not claims of implemented capability.
- Acceptance checklist 0/12 is a template; no requirement is marked complete merely because a file, spec, interface or placeholder exists.
- All 60 sections seed as L0 reference items until implemented/tested/independently verified; L0 seeding blocks release.
- Existing 620/620 Aetherius ONE registry and canonical IDs are unchanged; new capabilities require deduplicated reconciliation.

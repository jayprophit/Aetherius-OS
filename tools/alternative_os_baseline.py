"""Alternative operating systems reference baseline mapped to Aetherius OS.

Owner-supplied inventory covering independent, mobile, security, real-time,
distributed, experimental and historical operating systems. Reference only;
no parity, implementation or verification claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

OS_REGISTRY = {
    "independent_desktop": _lines("""
Haiku | BeOS-inspired multimedia architecture
BeOS | Multithreaded multimedia computing
Redox OS | Rust-based microkernel
SerenityOS | Independently developed graphical Unix-like system
ReactOS | Windows NT application/driver compatibility goals
AROS | Open-source Amiga-compatible architecture
AmigaOS | Lightweight multitasking and multimedia
MorphOS | PowerPC-based Amiga-inspired environment
RISC OS | ARM-native desktop architecture
MenuetOS | Assembly-language operating system
KolibriOS | Extremely lightweight graphical system
Visopsys | Independent graphical operating system
Syllable | Lightweight desktop architecture
HelenOS | Portable multiserver microkernel
ToaruOS | Independent graphical OS
Sortix | Independent Unix-like architecture
Managarm | Asynchronous microkernel architecture
Sculpt OS | Dynamically configurable capability-based system
FreeDOS | DOS compatibility
OS/2 | Historical enterprise desktop architecture
ArcaOS | Modern continuation of OS/2
OpenVMS | High-availability enterprise computing
GNU Hurd | Multiserver architecture using Mach
MINIX 3 | Fault-isolated microkernel architecture
TempleOS | Experimental single-address-space environment
Oberon | Integrated programming and operating environment
A2/Bluebottle | Active-object computing environment
DexOS | Lightweight experimental OS
Fiwix | Independent Unix-like kernel
Essence | Experimental graphical operating system
Phantom OS | Persistent object-oriented computing
Xous | Security-oriented embedded operating system
"""),
    "mobile_tablet": _lines("""
Sailfish OS | Gesture interface, Qt apps, optional Android compatibility
Ubuntu Touch | Mobile and desktop convergence
postmarketOS | Extending mobile hardware lifespan
Mobian | Debian-based mobile computing
PureOS | Privacy-focused mobile and desktop computing
GrapheneOS | Hardened Android security
CalyxOS | Privacy-focused mobile computing
/e/OS | Alternative cloud and mobile services
LineageOS | Community Android distribution
Replicant | Free-software-oriented Android
DivestOS | Discontinued security-focused Android derivative
iodeOS | Network privacy and tracker blocking
Volla OS | Simplified mobile interface
KaiOS | Lightweight feature-phone computing
Fuchsia | Zircon kernel and component architecture
DahliaOS | Experimental convergent desktop environment
LuneOS | Community webOS continuation
webOS | Card-based interfaces and connected devices
Tizen | Mobile, wearable, television and embedded platforms
Firefox OS | Historical web-native mobile applications
B2G OS | Web-based mobile runtime
Symbian | Historical resource-efficient mobile architecture
BlackBerry OS | Historical secure mobile communications
BlackBerry 10 | QNX-based mobile platform
Palm OS | Historical handheld computing
Maemo | Linux-based mobile computing
MeeGo | Convergent mobile computing
Mer | Mobile middleware foundation
Windows CE | Historical embedded and handheld architecture
Windows Phone | Tile-based mobile interface
Plasma Mobile | Convergent KDE mobile environment
Phosh | Mobile GNOME-oriented graphical shell
Lomiri | Convergent mobile and desktop shell
AsteroidOS | Open-source smartwatch platform
InfiniTime | Open-source smartwatch firmware
"""),
    "security_privacy": _lines("""
Qubes OS | Security through isolated virtual machines
Tails | Amnesic computing and Tor integration
Whonix | Isolated anonymous networking
Kicksecure | Hardened operating environment
seL4 | Formally verified microkernel
Genode | Recursive capability-based security
Sculpt OS | User-configurable isolated components
Muen | Separation kernel
INTEGRITY | High-assurance partitioning
PikeOS | Mixed-criticality virtualisation
QNX OS for Security | Secure real-time microkernel
Trusty | Trusted execution environment
OP-TEE | Open trusted execution environment
Keystone | RISC-V trusted execution framework
OpenTitan | Open silicon root-of-trust architecture
NixOS | Declarative and reproducible configuration
GNU Guix System | Reproducible software environments
Talos Linux | Immutable, API-managed infrastructure
Bottlerocket | Container-focused immutable OS
"""),
    "realtime_embedded": _lines("""
QNX | Automotive, industrial and mission-critical systems
VxWorks | Aerospace, industrial and embedded systems
Zephyr | IoT and embedded computing
FreeRTOS | Microcontrollers
Apache NuttX | POSIX-oriented embedded computing
RT-Thread | Embedded devices
RIOT | Low-power IoT
Contiki-NG | Low-power networked devices
Eclipse ThreadX | Embedded real-time computing
Mbed OS | Embedded development ecosystem
ChibiOS | Microcontroller computing
embOS | Industrial embedded computing
SafeRTOS | Safety-critical embedded applications
uC/OS | Embedded real-time computing
eCos | Configurable embedded systems
RTEMS | Scientific and aerospace applications
Nucleus RTOS | Embedded devices
AUTOSAR Classic | Automotive software architecture
AUTOSAR Adaptive | High-performance automotive platforms
TOPPERS | Real-time embedded systems
T-Kernel | Embedded and ubiquitous computing
Tock OS | Rust-based embedded security
TinyOS | Wireless sensor networks
LiteOS | Lightweight IoT
OpenWrt | Network appliances and routers
ESP-IDF/FreeRTOS | ESP32 embedded development
PX5 RTOS | Embedded real-time applications
F Prime | Spacecraft software framework
NASA cFS | Reusable flight software framework
"""),
    "distributed_cloud_research": _lines("""
Plan 9 | Distributed resources represented as files
Inferno | Portable distributed virtual-machine environment
Amoeba | Distributed transparent computing
Sprite | Network-transparent computing
LOCUS | Distributed Unix architecture
ChorusOS | Distributed microkernel
MOSIX | Process migration
Barrelfish | Multikernel architecture
Singularity | Language-based software isolation
Midori | Research into safe managed operating systems
Microsoft Research Drawbridge | Library operating systems
MIT Exokernel | Application-controlled resource abstractions
Nemesis | Application resource management
KeyKOS | Persistent capability architecture
EROS | Capability-based security
CapROS | Capability-oriented operating system
Coyotos | High-assurance capability architecture
Multics | Hierarchical protection and segmented memory
Lisp Machines | Integrated symbolic computing
Genera | Object-oriented Lisp operating environment
Smalltalk environments | Live object-oriented computing
MirageOS | Unikernel architecture
IncludeOS | Application-specific operating system
Unikraft | Modular unikernel construction
OSv | Single-application virtual machines
HermitCore | Lightweight unikernel
rump kernels | Reusable kernel components
Graphene/Gramine | Library OS and protected execution
gVisor | Application kernel sandbox
Firecracker | Lightweight microVM execution
Kata Containers | VM-isolated container workloads
Kubernetes | Distributed workload orchestration
OpenStack | Cloud infrastructure orchestration
Urbit | Personal networked computing environment
Nostr | Decentralised communications protocol
Holochain | Agent-centric distributed application framework
IPFS | Content-addressed distributed storage
"""),
}

ARCHITECTURES = _lines("""
ARC-001 Monolithic kernel | Integrated high-performance kernel
ARC-002 Microkernel | Minimal privileged kernel
ARC-003 Hybrid kernel | Combined kernel architecture
ARC-004 Nanokernel | Extremely small hardware control layer
ARC-005 Exokernel | Application-directed resource management
ARC-006 Multikernel | Distributed processor-core management
ARC-007 Unikernel | Application-specific OS image
ARC-008 Library OS | Application-linked OS functionality
ARC-009 Separation kernel | Strong workload partitioning
ARC-010 Distributed OS | Multiple machines acting cooperatively
ARC-011 Network OS | Shared network resource management
ARC-012 Real-time OS | Predictable timing and execution
ARC-013 Hard real-time OS | Strict execution deadlines
ARC-014 Soft real-time OS | Priority-based timing
ARC-015 Mixed-criticality OS | Safety-critical and general workloads
ARC-016 Capability-based OS | Explicit authority over resources
ARC-017 Object-oriented OS | System resources represented as objects
ARC-018 Persistent OS | Durable application and object state
ARC-019 Immutable OS | Protected system image
ARC-020 Declarative OS | Configuration defined as desired state
ARC-021 Transactional OS | Atomic system modifications
ARC-022 Amnesic OS | Minimal persistent traces
ARC-023 Language-based OS | Programming-language safety enforcement
ARC-024 Web-native OS | Browser-based application execution
ARC-025 Cloud-native OS | Distributed infrastructure integration
ARC-026 Serverless runtime | Event-driven execution
ARC-027 Peer-to-peer environment | Decentralised communication
ARC-028 Agent-centric environment | Agent-controlled application workflows
ARC-029 AI-native OS | AI-integrated system management
ARC-030 Spatial OS | Three-dimensional interaction
ARC-031 Binary OS | Conventional binary computing
ARC-032 Ternary computing environment | Three-state computation
ARC-033 Quantum orchestration environment | Classical control of quantum workloads
ARC-034 Neuromorphic runtime | Event-driven neural hardware
ARC-035 Heterogeneous computing OS | CPU/GPU/NPU/accelerator coordination
ARC-036 Adaptive OS | Context-dependent resource and interface policies
ARC-037 Federated OS | Cooperation across independently managed systems
ARC-038 Offline-first OS | Local operation without internet
ARC-039 Convergent OS | Multiple device types and interface modes
ARC-040 Hypervisor-based OS | Isolated operating system domains
""")

NAMED_APPS = _lines("""
Haiku: Tracker, Deskbar, WebPositive, Mail, People, StyledEdit, WonderBrush, MediaPlayer, SoundRecorder, ShowImage, BePDF, DiskProbe, DriveSetup, HaikuDepot, Terminal, ProcessController, Debugger, Magnify, Workspaces
SerenityOS: Browser, HackStudio, PixelPaint, TextEditor, Spreadsheet, FileManager, Terminal, Calculator, Calendar, SystemMonitor, AudioPlayer, Piano, SoundPlayer, FontEditor, HexEditor, Profiler, IRCClient, Solitaire, Minesweeper
AmigaOS: Workbench, Shell, MultiView, NotePad, Calculator, Clock, HDToolBox, Commodities, Installer, Preferences
MorphOS: Ambient, Odyssey, FlowStudio, MPlayer, Multiview, Scribble, Scout, Snoopium
RISC OS: Filer, Edit, Draw, Paint, Configure, Task Manager, NetSurf, PackMan
Plan 9: Acme, Rio, Sam, Rc, Plumber, Factotum, Venti, Fossil, 9P, Webfs, Mothra
Inferno: Limbo, Dis VM, Styx, Shell, Window Manager, File Browser, Namespace tools
Redox OS: Orbital, Ion, Sodium, Calculator, File Manager, Package Manager
Sailfish OS: Phone, Messages, People, Browser, Camera, Gallery, Calendar, Email, Notes, Clock, Calculator, Documents, Store, Settings
Ubuntu Touch: Morph Browser, Lomiri, OpenStore, Terminal, File Manager, Contacts, Messaging, Calendar, Camera, Gallery, Clock, Calculator, Music, Libertine
Plasma Mobile: Angelfish, Spacebar, Koko, Index, Nota, Kasts, AudioTube, NeoChat, Discover, Kongress
Phosh/Mobian: Calls, Chatty, Contacts, Portfolio, Epiphany, Geary, GNOME Maps, Clocks, Software, Settings
GrapheneOS: Vanadium, Auditor, Camera, PDF Viewer, App Store, Settings, sandboxed Google Play support
/e/OS: BlissLauncher, App Lounge, Murena Workspace integration, Browser, Mail, Calendar, Contacts, Notes, Tasks
Qubes OS: Qube Manager, Global Settings, Update Manager, Disposable Qubes, Template Manager, device assignment utilities
Tails: Tor Browser, OnionShare, KeePassXC, Persistent Storage, Electrum, Metadata Cleaner
Sculpt OS: System graph, resource manager, package deployment interface, virtual-machine management
QNX: Momentics IDE, System Profiler, Process Manager, watchdogs, Software Center
OpenVMS: DCL, system management utilities, cluster management, backup, RMS
FreeDOS: FreeCOM, EDIT, FDIMPLES, FDISK, FORMAT, MEM, CHKDSK, DEBUG
Oberon: Integrated editor, compiler, viewer, command execution environment
TempleOS: HolyC compiler, editor, file tools, graphics utilities and demonstrations
""")

APP_CATEGORIES = _lines("""
Core desktop
File management
Personal organisation
Communication
Internet
Productivity
Media
Photography
Graphics
Engineering
Development
Data science
AI
Education
Research
Business
Commerce
Employment
Social
Finance
Health
Navigation
Automotive
Smart home
Robotics
Gaming
Spatial computing
Security
Privacy
Networking
Storage
Virtualisation
Administration
Sustainability
Emergency
Accessibility
Utilities
Customisation
Support
System recovery
""")

CFG_GROUPS = _lines("""
CFG-001 System information
CFG-002 Firmware
CFG-003 Boot
CFG-004 Processor
CFG-005 Graphics
CFG-006 AI accelerators
CFG-007 Memory
CFG-008 Storage
CFG-009 Devices
CFG-010 USB
CFG-011 External displays
CFG-012 Audio
CFG-013 Camera
CFG-014 Sensors
CFG-015 Power
CFG-016 Thermal
CFG-017 Battery health
CFG-018 Peripherals
CFG-019 Input
CFG-020 Hardware isolation
CFG-021 Appearance
CFG-022 Desktop
CFG-023 Window management
CFG-024 Workspaces
CFG-025 Launcher
CFG-026 Navigation
CFG-027 Notifications
CFG-028 Focus
CFG-029 Language
CFG-030 Regional settings
CFG-031 Accessibility
CFG-032 Shortcuts
CFG-033 Convergence
CFG-034 Multi-user interface
CFG-035 Spatial interface
CFG-036 Wi-Fi
CFG-037 Bluetooth
CFG-038 Cellular
CFG-039 Ethernet
CFG-040 DNS
CFG-041 IP configuration
CFG-042 VPN
CFG-043 Firewall
CFG-044 Proxy
CFG-045 Mesh networking
CFG-046 NFC
CFG-047 UWB
CFG-048 Satellite
CFG-049 Remote access
CFG-050 Bandwidth
CFG-051 Network privacy
CFG-052 Offline operation
CFG-053 Distributed networking
CFG-054 IoT protocols
CFG-055 Network diagnostics
CFG-056 User accounts
CFG-057 Authentication
CFG-058 Biometrics
CFG-059 Encryption
CFG-060 Key management
CFG-061 Application permissions
CFG-062 Capability management
CFG-063 Sandboxing
CFG-064 Virtual compartments
CFG-065 Security policies
CFG-066 Application trust
CFG-067 Supply-chain security
CFG-068 Privacy dashboard
CFG-069 Telemetry
CFG-070 Child protection
CFG-071 Enterprise management
CFG-072 Session management
CFG-073 Recovery
CFG-074 Data sovereignty
CFG-075 Post-quantum cryptography
CFG-076 Trusted execution
CFG-077 Emergency lockdown
CFG-078 Audit
CFG-079 Security monitoring
CFG-080 Data lifecycle
CFG-081 Application management
CFG-082 Default applications
CFG-083 Package repositories
CFG-084 Compatibility
CFG-085 Plugins
CFG-086 Extensions
CFG-087 Developer mode
CFG-088 Runtime environments
CFG-089 Containers
CFG-090 Virtual machines
CFG-091 Remote workers
CFG-092 AI providers
CFG-093 AI permissions
CFG-094 AI budgets
CFG-095 AI memory
CFG-096 AI training
CFG-097 AI orchestration
CFG-098 AI safety
CFG-099 AI transparency
CFG-100 AI offline mode
""")

KERNEL_MECHANISMS = _lines("""
Bootloader (UEFI/device tree/ACPI/secure boot/measured boot/multiboot)
Hardware abstraction (HAL/BSP/architecture adapters/discovery)
CPU support (x86-64/ARM64/RISC-V/PowerPC etc.)
Interrupts (IRQ/MSI/MSI-X/routing)
Scheduling (preemptive/cooperative/priority/deadline/fair-share)
Process management (processes/threads/tasks/fibres/coroutines)
Memory management (virtual memory/paging/segmentation/allocators)
Memory protection (address-space isolation/W^X/guard pages/ASLR)
IPC (message passing/shared memory/queues/pipes/RPC)
Synchronisation (mutexes/semaphores/atomics/futexes/barriers)
Device drivers (user-space/kernel/restartable)
DMA (direct memory access/IOMMU protection)
Filesystems (VFS/journalling/CoW/snapshots/encryption)
Networking (TCP/IP/sockets/routing/filtering/stacks)
Virtualisation (hardware-assisted VMs/paravirtualisation/hypervisors)
Resource control (CPU quotas/memory limits/bandwidth allocation)
Timekeeping (timers/monotonic clocks/RTC/sync)
Power management (DVFS/sleep/suspend/hibernation)
Fault management (watchdogs/crash recovery/service restart)
System calls (ABI/privilege transitions/validation)
Security (capabilities/access controls/cryptography)
Debugging (kernel tracing/crash dumps/performance counters)
Observability (metrics/logs/distributed traces)
Compatibility (ABI translation/POSIX/emulation)
Updates (atomic deployment/signed images/rollback)
Distributed execution (remote resources/workload placement/migration)
Accelerator management (GPU/NPU/FPGA/specialised processors)
Real-time execution (deadline scheduling/bounded latency)
Safety partitioning (criticality separation/resource guarantees)
""")

FS_ARCHITECTURES = _lines("""
BFS
ZFS
Btrfs
APFS
HAMMER2
NILFS2
F2FS
EROFS
SquashFS
OverlayFS
Venti
Fossil
9P
Ceph
GlusterFS
IPFS
Tahoe-LAFS
Object storage
Graph storage
Vector storage
Temporal storage
Event sourcing
CRDTs
Merkle trees
Knowledge graphs
Persistent object stores
Semantic filesystems
Virtual filesystems
""")

COMPAT_EXECUTION = _lines("""
POSIX
Wine
Proton
ReactOS compatibility research
Waydroid
Android Runtime
WebAssembly
WASI
Progressive Web Apps
Java Virtual Machine
.NET runtime
Python runtime
JavaScript runtime
Lua
QEMU
Box64/Box86
DOSBox
UTM
KVM
Xen
VirtualBox
OCI containers
Flatpak
AppImage
Snap
Nix
RPM/DEB
Guix
Remote application streaming
Unikernels
MicroVMs
""")

TERNARY = _lines("""
Balanced ternary
Unbalanced ternary
Trit arithmetic
Ternary logic gates
Ternary compiler
Ternary virtual machine
Ternary emulator
Binary-ternary conversion
Ternary memory abstraction
Ternary instruction set
Ternary debugger
Ternary HDL
""")
QUANTUM = _lines("""
Qiskit
Cirq
PennyLane
Q#
OpenQASM
QIR
CUDA-Q
Quantum Inspire
QNodeOS
Quantum simulators
Quantum resource scheduler
Quantum compiler
Quantum error mitigation
Quantum error correction
Quantum networking
Hybrid orchestration
""")
NEUROMORPHIC = _lines("""
Intel Loihi
SpiNNaker
BrainScaleS
Lava
Nengo
FPGA computing
Photonic computing
Analog computing
Memristive computing
DNA computing
Biological computing
Reservoir computing
Probabilistic computing
Reversible computing
Spintronics
Superconducting computing
Time-crystal research
""")

UNIQUE_MECHANISMS = _lines("""
Plan 9: Unified resource namespace
Plan 9: Per-process namespaces
Plan 9: Plumber
Plan 9: Factotum
Haiku: Indexed file attributes
Haiku: Replicants
BeOS: Multimedia-first scheduling
AmigaOS: Lightweight multitasking
RISC OS: Application directories
Qubes OS: Disposable environments
Qubes OS: Domain separation
seL4: Formal verification
Genode: Recursive sandboxes
Sculpt OS: Live system composition
MINIX 3: Reincarnation server
QNX: Restartable drivers
QNX: Adaptive partitioning
NixOS: Declarative configuration
Guix: Reproducible environments
Tails: Amnesic sessions
Whonix: Gateway separation
GrapheneOS: Hardened memory allocation
GrapheneOS: Sandboxed service compatibility
Sailfish: Gesture-oriented multitasking
Ubuntu Touch: Device convergence
postmarketOS: Hardware longevity
KaiOS: Low-resource operation
webOS: Application cards
Symbian: Resource-efficient mobile design
Inferno: Portable virtual machine
Barrelfish: Multikernel processing
Exokernel: Application-specific abstractions
MirageOS: Minimal application images
Zephyr: Modular embedded components
OpenVMS: Clustering
Phantom OS: Persistent application objects
Oberon: Integrated live environment
Smalltalk: Live object inspection
Urbit: Personal networked identity
Nostr: Decentralised relays
IPFS: Content-addressed storage
Holochain: Agent-centric applications
""")

ADVANCED_FEATURES = _lines("""
ADV-001 Universal resource graph | Connect files, devices, services and knowledge
ADV-002 Semantic desktop | Organise information by meaning
ADV-003 Universal application broker | Route tasks to suitable applications
ADV-004 AI-generated interfaces | Adapt interfaces to tasks and users
ADV-005 Universal intent engine | Translate user intentions into authorised actions
ADV-006 Context-aware workspace | Adapt environment to activity
ADV-007 Persistent project environments | Restore complete project state
ADV-008 Cross-device session migration | Transfer supported active workflows
ADV-009 Distributed personal compute | Use authorised devices cooperatively
ADV-010 Universal device identity | Identify and authenticate connected hardware
ADV-011 Personal knowledge graph | Connect research, projects and information
ADV-012 Personal data vault | User-controlled private information
ADV-013 Universal permission broker | Centralise application and agent permissions
ADV-014 Temporary privilege delegation | Expiring scoped authority
ADV-015 AI agent sandbox | Isolated agent execution
ADV-016 Agent resource wallet | Control compute and financial budgets
ADV-017 Multi-agent orchestration | Coordinate specialised agents
ADV-018 Independent AI verification | Separate execution from verification
ADV-019 Evidence registry | Traceable proof of completed work
ADV-020 Autonomous diagnostics | Detect and investigate faults
ADV-021 Controlled self-repair | Authorised repair with rollback
ADV-022 System digital twin | Simulate system changes
ADV-023 Predictive maintenance | Identify likely hardware failures
ADV-024 Configuration simulation | Test settings before deployment
ADV-025 Universal rollback | Recover from supported system modifications
ADV-026 Temporal workspace | Inspect historical project states
ADV-027 Federated application marketplace | Interoperable software distribution
ADV-028 Decentralised identity | Portable identity credentials
ADV-029 Verifiable credentials | Education and professional certificates
ADV-030 Offline-first marketplace | Cached commerce and later reconciliation
ADV-031 Distributed knowledge synchronisation | Share authorised information
ADV-032 Personal model ownership | Local user-controlled AI models
ADV-033 Model provenance registry | Track model and dataset origins
ADV-034 AI capability marketplace | Discover approved models and tools
ADV-035 Hardware-aware AI scheduling | Select suitable computational resources
ADV-036 Quantum workload broker | Dispatch specialised quantum tasks
ADV-037 Ternary execution environment | Experimental multivalued computation
ADV-038 Neuromorphic workload broker | Dispatch supported neural workloads
ADV-039 Carbon-aware scheduling | Schedule flexible work around energy availability
ADV-040 Repairability dashboard | Hardware health and repair information
ADV-041 Resource lifecycle management | Track component reuse and replacement
ADV-042 Universal accessibility engine | Adapt interaction across applications
ADV-043 Real-time translation layer | Translate supported communications
ADV-044 Universal spatial workspace | Consistent 2D and 3D environments
ADV-045 Robotics integration layer | Authorised robot and sensor control
ADV-046 Scientific experiment environment | Design and record experiments
ADV-047 Engineering simulation environment | Model physical and digital systems
ADV-048 Personal learning engine | Adaptive education and skills development
ADV-049 Emergency offline environment | Essential tools during network outages
ADV-050 System-wide policy engine | Consistent governance across components
ADV-051 Cryptographic agility | Replace cryptographic algorithms safely
ADV-052 Software supply-chain registry | Verify packages and dependencies
ADV-053 Application interoperability graph | Discover compatible workflows
ADV-054 Universal automation engine | Event-driven cross-application workflows
ADV-055 Privacy-preserving analytics | Local and controlled data analysis
ADV-056 Multi-device parental controls | Consistent child protection policies
ADV-057 Personal cloud federation | Combine authorised storage and compute
ADV-058 Local internet services | Operate selected services without public internet
ADV-059 Network resilience engine | Switch between available communications
ADV-060 Continuous engineering environment | Research, build, test and improve software
""")

LAYERS_24 = _lines("""
01 Physical, virtual and remote hardware
02 Bootloader, firmware and trusted boot
03 Drivers and hardware abstraction
04 Kernel and isolation mechanisms
05 Binary, ternary and specialised compute adapters
06 Resource and workload management
07 System services and IPC
08 Virtualisation and containers
09 Filesystems and data management
10 Networking and communications
11 Graphics, audio and multimedia
12 Compatibility and language runtimes
13 Application frameworks and APIs
14 Distributed and federated services
15 Identity, security and governance
16 Knowledge, memory and semantic services
17 Automation and workflow services
18 Agent Bridge interoperability
19 Aetherius ONE agent orchestration
20 Genesis intelligence
21 Desktop, mobile, web and spatial shells
22 Aetherius Store and marketplace
23 Applications and industry ecosystems
24 Universal device interfaces
""")

MODES = _lines("""
Native OS
Live OS
Virtual OS
Hosted OS
Web OS
PWA mode
Mobile OS
Tablet OS
Desktop OS
Server OS
Edge OS
IoT OS
Real-time profile
Automotive OS
Robotics OS
Wearable OS
Spatial OS
Television OS
Gaming OS
Research OS
Education OS
Enterprise OS
Privacy OS
Secure OS
Recovery OS
Offline OS
Cloud OS
Distributed OS
AI development OS
Quantum research profile
Ternary research profile
Low-resource OS
Accessibility profile
Emergency OS
""")

RESOURCES = _lines("""
OSDev Wiki
seL4 Foundation
Genode
Fuchsia documentation
Haiku source
Redox source
SerenityOS source
ReactOS source
9front
Barrelfish
Qubes OS documentation
GrapheneOS documentation
postmarketOS Wiki
Zephyr documentation
Apache NuttX
Unikraft
NixOS
GNU Guix
RISC-V International
WebAssembly
ROS 2
Qiskit
Lava
ACM Digital Library
USENIX
arXiv
IEEE Xplore
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("ALT-01", "Alternative operating-system ecosystem registry", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-02", "Operating-system architecture types (ARC-001–040)", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-03", "Named native applications from alternative operating systems", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-04", "Complete application capability inventory", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-05", "Complete settings and configuration inventory (CFG-001–100)", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-06", "Kernel and low-level mechanisms", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("ALT-07", "Alternative filesystem and data architectures", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-08", "Application compatibility and execution mechanisms", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-09", "Emerging computational architectures", "kernel", "KRN", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ALT-10", "Unique mechanisms worth adopting from alternative systems", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ALT-11", "Additional advanced features not commonly integrated (ADV-001–060)", "system_services", "INF", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("ALT-12", "Proposed Aetherius OS 24-layer architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ALT-13", "Universal operating modes", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ALT-14", "Primary research repositories and documentation", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ALT-15", "Master requirements summary and engineering conclusion", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 15 or len(set(ids)) != 15:
        problems.append("expected 15 unique alternative-OS sections")
    if len(ARCHITECTURES) != 40 or not ARCHITECTURES[0].startswith("ARC-001") or not ARCHITECTURES[-1].startswith("ARC-040"):
        problems.append("expected ARC-001–040")
    if len(CFG_GROUPS) != 100 or not CFG_GROUPS[0].startswith("CFG-001") or not CFG_GROUPS[-1].startswith("CFG-100"):
        problems.append(f"expected CFG-001–100, got {len(CFG_GROUPS)}")
    if len(ADVANCED_FEATURES) != 60 or not ADVANCED_FEATURES[0].startswith("ADV-001") or not ADVANCED_FEATURES[-1].startswith("ADV-060"):
        problems.append("expected ADV-001–060")
    if len(LAYERS_24) != 24:
        problems.append(f"expected 24 layers, got {len(LAYERS_24)}")
    if len(MODES) != 34:
        problems.append(f"expected 34 modes, got {len(MODES)}")
    if len(APP_CATEGORIES) != 40:
        problems.append(f"expected 40 app categories, got {len(APP_CATEGORIES)}")
    if len(FS_ARCHITECTURES) != 28:
        problems.append(f"expected 28 filesystem entries, got {len(FS_ARCHITECTURES)}")
    if len(OS_REGISTRY) != 5:
        problems.append("expected 5 OS registry groups")
    for group, rows in OS_REGISTRY.items():
        if not rows:
            problems.append(f"empty OS registry {group}")
    for idx, line in enumerate(ARCHITECTURES, 1):
        if not line.startswith(f"ARC-{idx:03d} "):
            problems.append(f"bad ARC ordering at {idx}")
    for idx, line in enumerate(CFG_GROUPS, 1):
        if not line.startswith(f"CFG-{idx:03d} "):
            problems.append(f"bad CFG ordering at {idx}")
    for idx, line in enumerate(ADVANCED_FEATURES, 1):
        if not line.startswith(f"ADV-{idx:03d} "):
            problems.append(f"bad ADV ordering at {idx}")
    for sid, title, layer, ns, owner, status in SECTIONS:
        if layer not in layers:
            problems.append(f"{sid}: unknown layer {layer}")
        if ns not in NAMESPACE_LAYERS:
            problems.append(f"{sid}: unknown namespace {ns}")
        elif NAMESPACE_LAYERS[ns] != layer:
            problems.append(f"{sid}: namespace {ns} maps to {NAMESPACE_LAYERS[ns]}, not {layer}")
        if status not in VALID_STATUS:
            problems.append(f"{sid}: invalid status")
        if not title.strip() or not owner.strip():
            problems.append(f"{sid}: missing title/owner")
    if problems:
        raise ValueError("; ".join(problems))
    return {"sections": len(SECTIONS), "registry_groups": len(OS_REGISTRY),
            "registry_entries": sum(len(v) for v in OS_REGISTRY.values()),
            "architectures": len(ARCHITECTURES), "named_app_groups": len(NAMED_APPS),
            "application_categories": len(APP_CATEGORIES), "config_groups": len(CFG_GROUPS),
            "kernel_mechanisms": len(KERNEL_MECHANISMS), "filesystem_entries": len(FS_ARCHITECTURES),
            "compat_execution": len(COMPAT_EXECUTION), "ternary": len(TERNARY), "quantum": len(QUANTUM),
            "neuromorphic": len(NEUROMORPHIC), "unique_mechanisms": len(UNIQUE_MECHANISMS),
            "advanced_features": len(ADVANCED_FEATURES), "layers": len(LAYERS_24), "modes": len(MODES),
            "resources": len(RESOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an alternative-OS parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Alternative operating systems reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied alternative/independent/experimental OS inventory mapped to Aetherius architecture. **No parity, implementation or verification claim is made.**", "",
          f"Sections: {v['sections']} · OS registry entries: {v['registry_entries']} across {v['registry_groups']} groups · Architectures: {v['architectures']} · App categories: {v['application_categories']} · Config groups: {v['config_groups']} · ADV proposals: {v['advanced_features']} · Layers: {v['layers']} · Modes: {v['modes']}", "",
          "## Section crosswalk", "", "| Ref ID | Alternative-OS inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- OS registry groups: {len(OS_REGISTRY)} ({sum(len(v) for v in OS_REGISTRY.values())} entries)",
           f"- Architecture types: {len(ARCHITECTURES)} (ARC-001–040); named app groups: {len(NAMED_APPS)}; app capability categories: {len(APP_CATEGORIES)}",
           f"- Configuration groups: {len(CFG_GROUPS)} (CFG-001–100); kernel mechanisms: {len(KERNEL_MECHANISMS)}; filesystem/data architectures: {len(FS_ARCHITECTURES)}",
           f"- Compatibility/execution mechanisms: {len(COMPAT_EXECUTION)}; ternary: {len(TERNARY)}; quantum: {len(QUANTUM)}; neuromorphic/unconventional: {len(NEUROMORPHIC)}",
           f"- Unique mechanisms worth adopting: {len(UNIQUE_MECHANISMS)}; advanced feature proposals: {len(ADVANCED_FEATURES)} (ADV-001–060)",
           f"- Proposed architecture layers: {len(LAYERS_24)}; universal operating modes: {len(MODES)}; research repositories: {len(RESOURCES)}", "",
           "## Architecture types", "", *[f"- {line}" for line in ARCHITECTURES], "",
           "## Configuration groups", "", ", ".join(CFG_GROUPS), "",
           "## Unique mechanisms worth adopting", "", ", ".join(UNIQUE_MECHANISMS), "",
           "## Ternary computing mechanisms", "", ", ".join(TERNARY), "",
           "## OS registry groups", "",
           f"- Independent/alternative desktops: {len(OS_REGISTRY['independent_desktop'])}; mobile/tablet: {len(OS_REGISTRY['mobile_tablet'])}; security/privacy: {len(OS_REGISTRY['security_privacy'])}; real-time/embedded: {len(OS_REGISTRY['realtime_embedded'])}; distributed/cloud/research: {len(OS_REGISTRY['distributed_cloud_research'])}", "",
           "## Proposed 24-layer Aetherius OS architecture", "", *[f"- {line}" for line in LAYERS_24], "",
           "## Universal operating modes (proposed profiles)", "", ", ".join(MODES), "",
           "## Advanced feature proposals (ADV-001–060)", "", "| Proposal |", "|---|"]
    md += [f"| {line} |" for line in ADVANCED_FEATURES]
    md += ["", "## Explicit limitations", "",
           "- This is a capability-level research inventory, not an exhaustive version-by-version package scan or a claim that any listed system component is implemented.",
           "- Some registry entries are kernels, security frameworks or execution environments rather than complete consumer OSes.",
           "- Historical/discontinued systems and research projects are design references, not supported production dependencies.",
           "- Quantum, ternary, neuromorphic, biological and unconventional computing items are specialised research/proposed adapters, not standard kernel capabilities.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, AI registry/protocols, governance/security tooling) — not parity.",
           "- All sections remain L0 reference items until implemented/tested/independently verified; seeding as L0 blocks release.",
           "- ARC, CFG, ADV, layer and mode identifiers are proposed classifications, not replacements for existing canonical IDs; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

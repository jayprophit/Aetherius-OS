"""Ternary computer operating-system reference baseline.

Owner-supplied balanced/unbalanced ternary architecture, hardware, kernel,
runtime, applications, AI, settings, security, ecosystem and roadmap inventory.
Reference only; no hardware, performance or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

ARCHITECTURES = _lines("""
Binary | 0, 1 | Conventional computing compatibility
Unbalanced ternary | 0, 1, 2 | Base-3 computation
Balanced ternary | -1, 0, +1 | Signed arithmetic and three-state logic
Hybrid binary-ternary | Mixed | Interoperability and hardware acceleration
Binary-encoded ternary | Trits represented using bits | Execution on existing hardware
Native hardware ternary | Three distinguishable physical states | Direct ternary processing
Multivalued logic | Three or more states | Advanced logical systems
Ternary neural computing | Three-valued weights or activations | Efficient AI
Ternary reversible computing | Reversible three-state operations | Experimental energy-efficient computing
Ternary optical computing | Three optical states | Experimental photonic processing
Quantum qutrit computing | Three quantum basis states | Quantum information processing
""")
TRIT_QUTRIT_NOTE = "A classical trit holds one of three states; a quantum qutrit can exist in superposition of three basis states. They are fundamentally different."

EXISTING_PROJECTS = _lines("""
Setun | Historical computer, 1958 | Balanced ternary arithmetic and scientific/engineering calculations
Setun 70 | Historical computer, 1970 | Two-stack architecture and structured programming
Nastavnik | Educational software | Computer-assisted learning
DSSP | Programming environment | Interactive structured programming
DSSP-TVM | Virtual machine | Ternary execution and cross-development
SBTCVM | Open-source virtual machine | CPU, coprocessor, graphics, audio, games and compilers
Ternuino | Experimental simulator | Ternary CPU and logic simulation
Ted Kotz Ternary | Experimental architecture | 27-trit CPU emulator and hardware research
Ternary Computing Emulator | Development environment | CPU, assembler, disassembler and CLI
Ternary Ecosystem | Experimental software stack | Emulator, compiler, OS and standard library
TRIAD | Research platform | Ternary language, virtual processor and arithmetic
ManiT / maniTC | Experimental language/compiler | Ternary ISA, LLVM backend, emulator and debugger
thatteOS | Experimental microkernel | Processes, memory, filesystem, shell and basic applications
BitNet b1.58 | AI research | Neural networks using ternary weights
""")
HISTORICAL_NOTE = "Setun/Setun 70/Nastavnik/DSSP were Moscow State University ternary computing research; about 50 Setun machines including prototypes were produced. Modern projects can emulate ternary on binary hardware."

ARCH_STACK = _lines("""
User applications
Graphical environment
Intelligence layer
Application services
System services
Execution and compatibility
Kernel
Hardware abstraction
Physical hardware
""")

HW_COMPONENTS = _lines("""
HW-001 Ternary CPU
HW-002 Ternary ALU
HW-003 Ternary FPU
HW-004 Ternary vector processor
HW-005 Ternary GPU
HW-006 Ternary NPU
HW-007 Ternary DSP
HW-008 Ternary TPU
HW-009 Registers
HW-010 Cache
HW-011 RAM
HW-012 ROM
HW-013 MMU
HW-014 IOMMU
HW-015 DMA controller
HW-016 Interrupt controller
HW-017 Clock controller
HW-018 Power controller
HW-019 Bus controller
HW-020 Ternary logic gates
HW-021 Ternary multiplexers
HW-022 Ternary transistors
HW-023 Binary-ternary converter
HW-024 Ternary coprocessor
HW-025 Hardware security module
HW-026 FPGA interface
HW-027 Photonic interface
HW-028 Quantum interface
HW-029 Neuromorphic interface
HW-030 Sensor controller
""")

MATH_FOUNDATIONS = _lines("""
Balanced ternary
Unbalanced ternary
Trit
Tryte
Triword
Ternary integers
Fixed-point arithmetic
Floating-point arithmetic
Arbitrary precision
Complex numbers
Interval arithmetic
Matrix arithmetic
Tensor arithmetic
Ternary Boolean algebra
Kleene logic
Łukasiewicz logic
Fuzzy logic
Paraconsistent logic
Probabilistic logic
Ternary comparison
Ternary branching
Carry propagation
Overflow handling
Error correction
Base conversion
Packed trit encoding
""")
BALANCED_NOTE = "Balanced ternary naturally represents positive and negative integers without a separate sign bit. Example 42 = 1TTT0 in balanced ternary (1×81 -1×27 -1×9 -1×3 +0×1)."

FIRMWARE_BOOT = _lines("""
Ternary BIOS
Firmware manager
Boot ROM
Bootloader
Secure boot
Measured boot
Multi-architecture boot
Dual boot
Network boot
USB boot
Recovery boot
Virtual machine boot
Firmware rollback
Hardware diagnostics
Device discovery
Boot configuration manager
Trusted execution environment
Hardware attestation
""")

KERNEL_SUBSYSTEMS = _lines("""
Microkernel
Monolithic kernel option
Hybrid kernel
Process manager
Thread manager
Scheduler
Memory manager
Virtual memory
Page manager
System calls
IPC
Shared memory
Message queues
Synchronisation
Interrupt management
Exception handling
Device management
Driver framework
Filesystem framework
Network stack
Security manager
Capability manager
Resource manager
Container manager
Hypervisor
Real-time scheduler
Distributed scheduler
Power manager
Thermal manager
Kernel debugger
Kernel profiler
Kernel module loader
Live patching
Panic handler
Crash dump manager
Architecture dispatcher
""")

RUNTIME_COMPAT = _lines("""
Ternary virtual machine
Ternary emulator
Ternary interpreter
JIT compiler
AOT compiler
Dynamic binary translator
Ternary ABI
Ternary executable loader
Shared library loader
Foreign function interface
POSIX compatibility
Linux compatibility
Windows compatibility
Android compatibility
WebAssembly runtime
Java runtime
Python runtime
JavaScript runtime
Container runtime
Hardware accelerator runtime
Quantum job interface
Cross-device runtime
Application sandbox
Legacy ternary emulator
Instruction validation
Endianness conversion
""")
COMPAT_NOTE = "Compatibility depends on technical feasibility, APIs, licensing and platform restrictions; not every existing application automatically runs."

FILESYSTEM_STORAGE = _lines("""
Ternary filesystem
Virtual filesystem
Binary filesystem support
File manager
Disk manager
Volume manager
Storage analyser
File indexer
File compression
Archive manager
File encryption
Secure deletion
Recycle bin
Version history
Snapshots
Backup manager
Cloud storage
Distributed filesystem
Object storage
Content-addressed storage
Deduplication
RAID manager
Database storage engine
Vector storage
Knowledge graph storage
Memory-mapped files
Storage health monitor
Data migration
Data integrity manager
Trit packing manager
""")

GRAPHICAL_ENV = _lines("""
Desktop environment
Home screen
Application launcher
Start menu
Dock
Taskbar
Notification centre
Control centre
Lock screen
Window manager
Tiling windows
Floating windows
Split screen
Virtual desktops
Widgets
Live activities
System search
Command palette
Context menus
Touch gestures
Stylus support
On-screen keyboard
Voice control
Eye tracking
External displays
Screen mirroring
Accessibility services
Themes
Animated wallpapers
Desktop mode
""")

STANDARD_APP_CATEGORIES = _lines("""
File management
Communication
Internet
Organisation
Time
Mathematics
Media
Recording
Documents
Security
Navigation
Device management
Utilities
Health
Environment
Assistance
Distribution
""")

TERNARY_APPS = _lines("""
TRI-001 Balanced Ternary Calculator
TRI-002 Unbalanced Ternary Calculator
TRI-003 Universal Base Converter
TRI-004 Trit Editor
TRI-005 Tryte Editor
TRI-006 Ternary Logic Simulator
TRI-007 Truth Table Generator
TRI-008 Ternary Circuit Designer
TRI-009 Ternary CPU Designer
TRI-010 Ternary ALU Designer
TRI-011 Ternary Memory Designer
TRI-012 Ternary Assembly Editor
TRI-013 Ternary Compiler Studio
TRI-014 Ternary Debugger
TRI-015 Ternary Disassembler
TRI-016 Ternary Instruction Explorer
TRI-017 Ternary Emulator Studio
TRI-018 Ternary Hardware Monitor
TRI-019 Ternary Memory Inspector
TRI-020 Ternary Performance Monitor
TRI-021 Ternary Benchmark Suite
TRI-022 Binary–Ternary Translator
TRI-023 Ternary Data Compressor
TRI-024 Ternary Database Studio
TRI-025 Ternary Neural Studio
TRI-026 Ternary Model Quantiser
TRI-027 Ternary Logic AI
TRI-028 Ternary Cryptography Lab
TRI-029 Ternary Signal Analyser
TRI-030 Ternary Oscilloscope
TRI-031 Ternary Transistor Simulator
TRI-032 Ternary FPGA Studio
TRI-033 Ternary Photonics Lab
TRI-034 Ternary Robotics Studio
TRI-035 Ternary Network Simulator
TRI-036 Ternary Error Correction Studio
TRI-037 Ternary Learning Academy
TRI-038 Setun Emulator
TRI-039 Architecture Comparison Studio
TRI-040 Hybrid Computing Orchestrator
TRI-041 Ternary Energy Profiler
TRI-042 Ternary Formal Verification Studio
TRI-043 Ternary Encoding Explorer
TRI-044 Ternary Compiler Optimiser
TRI-045 Ternary ISA Generator
""")
TERNARY_APPS_NOTE = "TRI-001–045 are proposed application concepts, not claims that all already exist."

AI_SUBSYSTEMS = _lines("""
Genesis intelligence
Aetherius ONE
Agent Bridge
Personal AI assistant
Local AI runtime
Cloud AI gateway
Ternary LLM runtime
Model training studio
Model quantisation studio
Model registry
Model marketplace
AI agent builder
Agent marketplace
Multi-agent collaboration
Autonomous task manager
AI memory manager
Knowledge graph
RAG engine
Semantic search
Symbolic reasoning engine
Three-valued reasoning
Uncertainty manager
AI coding assistant
AI scientific assistant
AI design assistant
AI cybersecurity assistant
AI financial assistant
AI education assistant
AI accessibility assistant
AI robotics controller
AI voice engine
AI vision engine
AI simulation engine
AI evaluation laboratory
AI safety manager
AI resource governor
AI audit manager
AI privacy manager
""")
AI_NOTE = "BitNet b1.58 demonstrates ternary-weight neural networks; ternary AI does not require a completely ternary OS or native ternary processor."

DEV_CATEGORIES = _lines("""
Development
Programming
Compilation
Debugging
Performance
Source control
Collaboration
DevOps
Infrastructure
API development
Database development
Application design
Testing
Documentation
Security
Embedded development
Package management
Cross-compilation
Formal methods
""")

SCIENTIFIC_DISCIPLINES = _lines("""
Mathematics
Physics
Quantum physics
Chemistry
Biology
Genetics
Medicine
Astronomy
Astrophysics
Materials science
Nanotechnology
Electronics
Photonics
Neuroscience
Geology
Climate science
Environmental science
Energy
Agriculture
Research management
Data science
High-performance computing
""")

ENGINEERING_DISCIPLINES = _lines("""
Mechanical engineering
Civil engineering
Architecture
Electrical engineering
Electronics
Aerospace
Automotive
Marine
Robotics
Industrial automation
Manufacturing
Additive manufacturing
Digital twins
Fluid dynamics
Structural mechanics
Thermal engineering
Energy engineering
Semiconductor engineering
Product design
Metrology
Quality control
Maintenance
""")

OFFICE_CATEGORIES = _lines("""
Word processing
Spreadsheets
Presentations
Databases
Notes
Email
Project management
Whiteboards
Forms
Publishing
PDF
Document management
Collaboration
Translation
Transcription
Automation
Personal organisation
Business intelligence
""")

CREATIVE_CATEGORIES = _lines("""
Photography
Graphic design
Illustration
Video production
Animation
Audio production
Music
3D creation
Visual effects
Game development
Publishing
Streaming
AR
VR
XR
Generative media
Media management
Colour management
""")

INTERNET_CATEGORIES = _lines("""
Web
Email
Messaging
Telephony
Conferencing
Social networking
Decentralised social
Forums
Blogging
News
Events
Live streaming
Collaboration
File sharing
Translation
Offline communication
Emergency communication
""")

COMMERCE_CATEGORIES = _lines("""
E-commerce
Product management
Payments
Digital wallet
Banking
Accounting
Budgeting
Invoicing
Tax
Payroll
CRM
ERP
Procurement
Logistics
Investment research
Trading
Blockchain
Smart contracts
DeFi
Digital assets
Business analytics
Entrepreneurship
Subscription management
Point of sale
Fraud detection
Governance
""")

EDUCATION_CAREER = _lines("""
E-learning
Courses
Virtual classroom
AI tutor
Mathematics
Science
Engineering
Programming
Language learning
Assessments
Certifications
Digital library
Job search
Recruitment
CV builder
Freelancing
Career planning
Apprenticeships
Gamification
Financial education
Child learning
Parental dashboard
""")

SECURITY_COMPONENTS = _lines("""
Security centre
Firewall
Antivirus
Endpoint protection
Intrusion detection
Intrusion prevention
SIEM
SOAR
Vulnerability scanner
Network analyser
VPN manager
Zero-trust manager
Identity manager
Password vault
Passkey manager
MFA manager
Certificate manager
Encryption manager
Key management
Secure enclave interface
Application sandbox
Permission manager
Data loss prevention
Supply chain security
Forensics laboratory
Malware analysis sandbox
Incident response
Security audit
Privacy dashboard
Parental controls
Device lockdown
Remote wipe
Post-quantum cryptography
Ternary security research
""")
TERNARY_PERMISSIONS = ["+1 Allow", "0 Undetermined (must fail closed until authorisation)", "-1 Deny"]
SECURITY_NOTE = "A ternary permission system is proposed; undetermined must fail closed. Ternary logic alone does not guarantee security."

GENERAL_SETTINGS = _lines("""
System
Appearance
Display
Sound
Notifications
Personalisation
Accessibility
Language
Time
Accounts
Users
Privacy
Security
Networking
Bluetooth
Mobile network
Storage
Memory
Processor
Graphics
AI acceleration
Battery
Thermal
Applications
Extensions
Updates
Backup
Recovery
Developer
Virtualisation
Synchronisation
Remote access
Parental controls
Enterprise
Sensors
Input
Gaming
AI
Automation
Sustainability
""")

TERNARY_SETTINGS = _lines("""
Architecture mode
Execution backend
Ternary representation
Trit encoding
Word size
Tryte size
Instruction set
Arithmetic precision
Rounding mode
Overflow mode
Logic semantics
Branching mode
Register configuration
Memory addressing
Memory packing
Error correction
Hardware acceleration
Coprocessor allocation
Binary translation
Quantum interface
Emulation accuracy
Emulation speed
Deterministic execution
Energy optimisation
Signal thresholds
Clock frequency
Experimental instructions
Debugging
Benchmarking
AI quantisation
Security policy
Architecture fallback
Compatibility validation
""")

CROSS_DEVICE = _lines("""
Desktop
Laptop
Tablet
Mobile
Smartwatch
Smart ring
Smart glasses
Television
Vehicle
Robot
Drone
IoT device
Smart home
Industrial equipment
Server
Supercomputer
Cloud
Quantum computer
Web browser
Virtual machine
FPGA development board
""")

PLUGIN_TYPES = _lines("""
Kernel modules
Device drivers
Filesystem plugins
Network plugins
Browser extensions
IDE extensions
AI model adapters
AI agent plugins
MCP servers
API connectors
Automation plugins
Compiler backends
Language extensions
Hardware abstraction plugins
Security plugins
Authentication providers
Cloud providers
Database connectors
Payment connectors
Scientific plugins
CAD plugins
Media codecs
Accessibility plugins
Theme engines
Widget framework
Emulator plugins
Ternary instruction extensions
Quantum provider adapters
Robotics adapters
Blockchain adapters
""")

EMERGING_TECH = _lines("""
Balanced ternary processors
Ternary neural networks
Ternary-weight LLMs
Multivalued CMOS
Carbon nanotube ternary logic
Memristor-based ternary logic
Resistive multilevel memory
Spintronic multivalued logic
Ferroelectric ternary logic
Photonic ternary logic
Reversible ternary logic
Ternary neuromorphic computing
In-memory computing
Analog-digital hybrid computing
Qutrit computing
Quantum-ternary interfaces
Ternary error correction
Ternary formal verification
Ternary distributed computing
Ternary-native internet protocols
Biological computing interfaces
Self-optimising architectures
Carbon-aware computing
""")
EMERGING_NOTE = "Maintained as distinct research programmes; maturity varies from historical/experimental to research or emerging."

STORAGE_NOTE = "One trit carries log2(3) ≈ 1.58496 bits of theoretical information. This information-theoretic advantage does not prove ternary hardware is faster, cheaper or more energy-efficient."
STORAGE_EXAMPLES = _lines("""
8 trits ≈ 12.68 bits
16 trits ≈ 25.36 bits
27 trits ≈ 42.79 bits
27 binary digits = 134 million states
27 ternary digits = 7.63 trillion states
""")

RECOMMENDED_ARCH = _lines("""
Aetherius OS unified application/device ecosystem
Aetherius ONE
Genesis
Agent Bridge
Unified application runtime (APIs/SDKs/Security/Data/Services)
Binary native execution
Ternary VM or native backend
Quantum specialised jobs
Hardware abstraction and workload orchestration
Desktop / Tablet / Mobile / Server / Cloud / Web
""")

ROADMAP = _lines("""
Phase 1 Mathematical foundations
Phase 2 Architecture specification
Phase 3 Virtual processor
Phase 4 Development toolchain
Phase 5 Runtime
Phase 6 Kernel
Phase 7 System services
Phase 8 Application compatibility
Phase 9 Graphical environment
Phase 10 AI integration
Phase 11 Ecosystem integration
Phase 12 Cross-device deployment
Phase 13 Hardware prototyping
Phase 14 Native hardware research
Phase 15 Hybrid acceleration
Phase 16 Independent verification
Phase 17 Production readiness
Phase 18 Continuous development
""")

RESOURCES = _lines("""
Moscow State University Ternary Informatics Laboratory
Setun and Setun 70 architectural research paper
Virtual Computer Museum historical ternary development
Ternary VM and DSSP academic research
SBTCVM
Ternary 27-trit emulator
Ternuino
Ternary Computing Emulator
Ternary Ecosystem
TRIAD
ManiT and thatteOS
BitNet b1.58
""")

FINAL_CAPABILITIES = _lines("""
Ternary-native computing
Binary-hosted ternary computing
Hybrid computing
Ternary artificial intelligence
Future hardware independence
""")
FINAL_NOTE = "Experimental projects were not independently built/security-tested in this review; iPad-based development can start with math libraries, interpreter, virtual processor, compiler foundations and browser tools before physical ternary hardware."

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("TRN-01", "Fundamental ternary computing architectures", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("TRN-02", "Existing ternary computers, OSes and applications", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("TRN-03", "Complete operating-system architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-04", "Hardware and processor architecture (HW-001–030)", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-05", "Mathematical and logical foundations", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("TRN-06", "Firmware and boot architecture", "kernel", "KRN", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-07", "Kernel architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("TRN-08", "Native ternary runtime and compatibility layer", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-09", "Filesystem and storage architecture", "data_and_storage", "DATA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-10", "Desktop, tablet and mobile graphical environment", "ui_ux", "UI", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-11", "Standard system applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("TRN-12", "Ternary-specific applications (TRI-001–045)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-13", "Artificial intelligence and agent architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("TRN-14", "Software development and engineering applications", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("TRN-15", "Scientific research applications", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-16", "Engineering, design and manufacturing applications", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("TRN-17", "Office and productivity applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-18", "Creative and multimedia applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-19", "Internet, communication and social applications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-20", "E-commerce, finance and business applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-21", "E-learning, employment and personal development", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-22", "Cybersecurity architecture and applications", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PROPOSED_EXTENSION"),
    ("TRN-23", "Complete settings and configuration architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-24", "Dedicated ternary architecture settings", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-25", "Cross-device ecosystem", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-26", "Plugins, extensions and integration mechanisms", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-27", "Advanced and emerging technologies", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-28", "Binary versus ternary storage efficiency", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("TRN-29", "Recommended Aetherius OS implementation architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-30", "Development and implementation roadmap", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("TRN-31", "Research repositories and technical references", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("TRN-32", "Final architectural assessment", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 32 or len(set(ids)) != 32:
        problems.append("expected 32 unique ternary sections")
    if len(HW_COMPONENTS) != 30:
        problems.append(f"expected 30 HW components, got {len(HW_COMPONENTS)}")
    if len(TERNARY_APPS) != 45:
        problems.append(f"expected 45 ternary app proposals, got {len(TERNARY_APPS)}")
    if len(ARCH_STACK) != 9:
        problems.append(f"expected 9 architecture stack layers, got {len(ARCH_STACK)}")
    if len(ROADMAP) != 18:
        problems.append("expected 18 roadmap phases")
    if len(RESOURCES) != 12:
        problems.append(f"expected 12 resources, got {len(RESOURCES)}")
    if len(TERNARY_SETTINGS) != 33:
        problems.append(f"expected 33 ternary settings, got {len(TERNARY_SETTINGS)}")
    for name, coll in [("architectures", ARCHITECTURES), ("existing projects", EXISTING_PROJECTS),
                       ("architecture stack", ARCH_STACK), ("HW components", HW_COMPONENTS),
                       ("math foundations", MATH_FOUNDATIONS), ("firmware/boot", FIRMWARE_BOOT),
                       ("kernel subsystems", KERNEL_SUBSYSTEMS), ("runtime/compat", RUNTIME_COMPAT),
                       ("filesystem/storage", FILESYSTEM_STORAGE), ("graphical env", GRAPHICAL_ENV),
                       ("standard app categories", STANDARD_APP_CATEGORIES), ("ternary apps", TERNARY_APPS),
                       ("AI subsystems", AI_SUBSYSTEMS), ("dev categories", DEV_CATEGORIES),
                       ("scientific disciplines", SCIENTIFIC_DISCIPLINES), ("engineering disciplines", ENGINEERING_DISCIPLINES),
                       ("office categories", OFFICE_CATEGORIES), ("creative categories", CREATIVE_CATEGORIES),
                       ("internet categories", INTERNET_CATEGORIES), ("commerce categories", COMMERCE_CATEGORIES),
                       ("education/career", EDUCATION_CAREER), ("security components", SECURITY_COMPONENTS),
                       ("general settings", GENERAL_SETTINGS), ("ternary settings", TERNARY_SETTINGS),
                       ("cross-device", CROSS_DEVICE), ("plugin types", PLUGIN_TYPES),
                       ("emerging tech", EMERGING_TECH), ("storage examples", STORAGE_EXAMPLES),
                       ("recommended architecture", RECOMMENDED_ARCH), ("roadmap", ROADMAP),
                       ("resources", RESOURCES), ("final capabilities", FINAL_CAPABILITIES)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(HW_COMPONENTS, 1):
        if not line.startswith(f"HW-{idx:03d} "):
            problems.append(f"bad HW ordering at {idx}")
    for idx, line in enumerate(TERNARY_APPS, 1):
        if not line.startswith(f"TRI-{idx:03d} "):
            problems.append(f"bad TRI ordering at {idx}")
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
    return {"sections": len(SECTIONS), "architectures": len(ARCHITECTURES), "existing_projects": len(EXISTING_PROJECTS),
            "arch_stack": len(ARCH_STACK), "hw_components": len(HW_COMPONENTS),
            "math_foundations": len(MATH_FOUNDATIONS), "firmware_boot": len(FIRMWARE_BOOT),
            "kernel_subsystems": len(KERNEL_SUBSYSTEMS), "runtime_compat": len(RUNTIME_COMPAT),
            "filesystem_storage": len(FILESYSTEM_STORAGE), "graphical_env": len(GRAPHICAL_ENV),
            "standard_app_categories": len(STANDARD_APP_CATEGORIES), "ternary_apps": len(TERNARY_APPS),
            "ai_subsystems": len(AI_SUBSYSTEMS), "dev_categories": len(DEV_CATEGORIES),
            "scientific_disciplines": len(SCIENTIFIC_DISCIPLINES), "engineering_disciplines": len(ENGINEERING_DISCIPLINES),
            "office_categories": len(OFFICE_CATEGORIES), "creative_categories": len(CREATIVE_CATEGORIES),
            "internet_categories": len(INTERNET_CATEGORIES), "commerce_categories": len(COMMERCE_CATEGORIES),
            "education_career": len(EDUCATION_CAREER), "security_components": len(SECURITY_COMPONENTS),
            "general_settings": len(GENERAL_SETTINGS), "ternary_settings": len(TERNARY_SETTINGS),
            "cross_device": len(CROSS_DEVICE), "plugin_types": len(PLUGIN_TYPES),
            "emerging_tech": len(EMERGING_TECH), "storage_examples": len(STORAGE_EXAMPLES),
            "recommended_architecture": len(RECOMMENDED_ARCH), "roadmap": len(ROADMAP),
            "resources": len(RESOURCES), "final_capabilities": len(FINAL_CAPABILITIES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a native hardware, performance or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Ternary computer operating-system reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied ternary computing inventory mapped to Aetherius architecture. **No native ternary hardware, performance, compatibility or implementation claim is made.**", "",
          f"Sections: {v['sections']} · Architectures: {v['architectures']} · Existing projects: {v['existing_projects']} · HW entries: {v['hw_components']} · TRI app concepts: {v['ternary_apps']} · Ternary settings: {v['ternary_settings']} · Roadmap phases: {v['roadmap']}", "",
          "## Section crosswalk", "", "| Ref ID | Ternary inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Architectures: {len(ARCHITECTURES)}; existing historical/experimental projects: {len(EXISTING_PROJECTS)}; architecture stack layers: {len(ARCH_STACK)}; hardware component concepts: {len(HW_COMPONENTS)}",
           f"- Mathematical/logical foundations: {len(MATH_FOUNDATIONS)}; firmware/boot mechanisms: {len(FIRMWARE_BOOT)}; kernel subsystems: {len(KERNEL_SUBSYSTEMS)}; runtime/compatibility: {len(RUNTIME_COMPAT)}; filesystem/storage: {len(FILESYSTEM_STORAGE)}",
           f"- Graphical environment entries: {len(GRAPHICAL_ENV)}; standard app categories: {len(STANDARD_APP_CATEGORIES)}; proposed ternary apps: {len(TERNARY_APPS)}",
           f"- AI subsystems: {len(AI_SUBSYSTEMS)}; development categories: {len(DEV_CATEGORIES)}; scientific disciplines: {len(SCIENTIFIC_DISCIPLINES)}; engineering disciplines: {len(ENGINEERING_DISCIPLINES)}",
           f"- Office categories: {len(OFFICE_CATEGORIES)}; creative categories: {len(CREATIVE_CATEGORIES)}; internet/communication categories: {len(INTERNET_CATEGORIES)}; commerce/finance categories: {len(COMMERCE_CATEGORIES)}; education/career: {len(EDUCATION_CAREER)}",
           f"- Cybersecurity components: {len(SECURITY_COMPONENTS)}; general settings: {len(GENERAL_SETTINGS)}; ternary-specific settings: {len(TERNARY_SETTINGS)}; cross-device classes: {len(CROSS_DEVICE)}; plugin types: {len(PLUGIN_TYPES)}",
           f"- Emerging technologies: {len(EMERGING_TECH)}; storage examples: {len(STORAGE_EXAMPLES)}; recommended architecture entries: {len(RECOMMENDED_ARCH)}; roadmap phases: {len(ROADMAP)}; resources: {len(RESOURCES)}; final capabilities: {len(FINAL_CAPABILITIES)}", "",
           "## Key limitation notes", "",
           f"- Trit/qutrit: {TRIT_QUTRIT_NOTE}", f"- Historical: {HISTORICAL_NOTE}",
           f"- Compatibility: {COMPAT_NOTE}", f"- Ternary AI: {AI_NOTE}",
           f"- Security permissions: {TERNARY_PERMISSIONS}", f"- Security: {SECURITY_NOTE}",
           f"- Emerging: {EMERGING_NOTE}", f"- Storage: {STORAGE_NOTE}", f"- Final: {FINAL_NOTE}", "",
           "## Proposed hardware and processor components", "", *[f"- {x}" for x in HW_COMPONENTS], "",
           "## Existing ternary computers, projects and applications", "", *[f"- {x}" for x in EXISTING_PROJECTS], "",
           "## Advanced and emerging technologies", "", ", ".join(EMERGING_TECH), "",
           "## Proposed ternary-specific applications", "", *[f"- {x}" for x in TERNARY_APPS], "",
           "## Ternary-specific architecture settings", "", *[f"- {x}" for x in TERNARY_SETTINGS], "",
           "## Roadmap", "", *[f"- {x}" for x in ROADMAP], "",
           "## Research repositories and technical references", "", *[f"- {x}" for x in RESOURCES], "",
           "## Explicit limitations", "",
           "- No established mass-market native ternary desktop/tablet/mobile ecosystem exists; inventory separates historical, experimental, binary-hosted and proposed native capabilities.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL simulation, governance/security tooling, AI registry/protocols) — not ternary hardware, ISA, kernel or runtime parity.",
           "- Existing experimental projects have not been independently built/security-tested in this review; compatibility/licensing/performance require verification.",
           "- TRI app concepts, ternary hardware components, runtime, settings, AI, security and ecosystem items are proposed architecture, not established functionality.",
           "- Ternary information-density advantage is theoretical; no practical performance/energy claim is made.",
           "- A ternary permission system is proposed and must fail closed on undetermined; ternary logic alone is not security.",
           "- Paid hardware/cloud expenditure requires explicit authorisation; no expenditure is authorised here.",
           "- All 32 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 canonical registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

"""Universal alternative-OS master architecture reference baseline.

Consolidates the owner-supplied Omarchy-adjacent project survey and the
60-category master operating-system architecture/features inventory.
Reference only; no implementation or verification claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

SIMILAR_OS = _lines("""
Omarchy | Arch Linux | Preconfigured Hyprland developer environment
Omakub | Ubuntu | Opinionated developer workstation configuration
CachyOS | Arch Linux | Performance-optimised OS
EndeavourOS | Arch Linux | Lightweight flexible desktop installation
Garuda Linux | Arch Linux | Performance, gaming and recovery
Manjaro | Arch Linux | Accessible desktop experience
Archcraft | Arch Linux | Minimalist customised desktops
ArcoLinux | Arch Linux | Customisation and Linux education
ArchLabs | Arch Linux | Minimalist window-manager environment
Mabox Linux | Manjaro | Lightweight configurable desktop
NixOS | Nix | Declarative reproducible OS
GNU Guix System | Guix | Declarative configuration and transactional upgrades
Fedora Atomic Desktops | Fedora | Image-based desktop architecture
Bluefin | Universal Blue | Cloud-native developer workstation
Aurora | Universal Blue | Integrated KDE desktop experience
Bazzite | Universal Blue | Gaming and cross-device optimisation
Vanilla OS | Debian-based | Immutable container-oriented architecture
openSUSE Aeon | openSUSE | Transactional minimal-maintenance desktop
blendOS | Arch Linux | Multiple Linux distribution environments
Bedrock Linux | Multiple distributions | Combines components from different distributions
Pop!_OS | Ubuntu-based | Productivity engineering and tiling workflows
Solus | Independent | Integrated desktop OS
elementary OS | Ubuntu | Consistent design-focused UX
Zorin OS | Ubuntu | Accessible Windows-like desktop experience
Linux Mint | Ubuntu/Debian | Traditional accessible desktop
Regolith Linux | Ubuntu/Debian | Integrated tiling desktop
Nitrux | Debian-based | Alternative desktop and application architecture
Alpine Linux | Independent | Minimal security-oriented system
Void Linux | Independent | Lightweight runit-based system
Gentoo | Independent | Highly configurable source-based system
Clear Linux | Independent | Historical performance-focused architecture (discontinued)
""")

OMARCHY_ALTERNATIVES = _lines("""
ML4W
HyDE
JaKooLit
end-4 / Illogical Impulse
Dank Linux
Noctalia
Caelestia Shell
AMBXST
Nucleus Shell
Ax-Shell
quickshell-omarchy
fufexan dotfiles
coffebar dotfiles
ML4W OS
PikaOS
""")

WINDOW_MANAGERS = _lines("""
Hyprland
Niri
Sway
i3
SwayFX
River
Wayfire
Labwc
MangoWC
DWL
DWM
AwesomeWM
Qtile
XMonad
BSPWM
Herbstluftwm
LeftWM
EXWM
StumpWM
Openbox
Fluxbox
IceWM
JWM
KWin
Mutter
COSMIC Compositor
Weston
Gamescope
Cage
Mir
Smithay
""")

DESKTOP_ENVIRONMENTS = _lines("""
KDE Plasma
GNOME
COSMIC
Cinnamon
Xfce
LXQt
LXDE
MATE
Budgie
Deepin DDE
Pantheon
Enlightenment
Moksha
Trinity
UKUI
Lumina
CDE
GNUstep
Sugar
Phosh
Plasma Mobile
Lomiri
Maui Shell
Sxmo
Glacier
""")

SHELL_FRAMEWORKS = _lines("""
Quickshell
AGS
Astal
Fabric
Eww
Waybar
Polybar
Ironbar
Yambar
Tint2
Conky
Übersicht
Rainmeter
Komorebi
KDE Frameworks
Qt / QML
GTK / Libadwaita
Slint
Iced
egui
Flutter
Tauri
Electron
Avalonia UI
Uno Platform
Fyne
LVGL
""")

CONFIG_FRAMEWORKS = _lines("""
Nix
Home Manager
Nix Flakes
Nix-Darwin
GNU Guix
Chezmoi
YADM
GNU Stow
Ansible
Salt
Puppet
Chef
cloud-init
Ignition
Butane
Packer
Distrobox
Toolbox
Devbox
Dev Containers
Flox
Mise
ASDF
Dotbot
Archinstall
Calamares
BlueBuild
bootc
OSTree
rpm-ostree
""")

NON_LINUX_ENVIRONMENTS = _lines("""
AeroSpace (macOS)
Yabai (macOS)
Amethyst (macOS)
Hammerspoon (macOS)
Raycast (macOS/Windows)
Alfred (macOS)
SketchyBar (macOS)
Karabiner-Elements (macOS)
Komorebi (Windows)
GlazeWM (Windows)
Zebar (Windows)
PowerToys (Windows)
Flow Launcher (Windows)
AutoHotkey (Windows)
Seelen UI (Windows)
Windhawk (Windows)
Cairo Desktop (Windows)
GhostBSD (FreeBSD)
NomadBSD (FreeBSD)
helloSystem (FreeBSD)
MidnightBSD (BSD)
DragonFly BSD (BSD)
""")

EXPERIMENTAL_OS = _lines("""
Redox OS
SerenityOS
Haiku
Fuchsia
Genode
Sculpt OS
Qubes OS
Tails
Whonix
GrapheneOS
postmarketOS
Ubuntu Touch
Sailfish OS
LuneOS
OpenHarmony
Open webOS
AROS
MorphOS
Plan 9
Inferno
HelenOS
seL4
MINIX 3
GNU Hurd
Unikraft
IncludeOS
MirageOS
WASI
OS.js
daedalOS
Puter
WebVM
""")

PRIORITY_PROJECTS = _lines("""
Omarchy | Automated workstation provisioning | Very high
Dank Linux | Integrated shell, settings and widgets | Very high
Noctalia | Modular graphical shell | High
end-4 | Integrated utilities and intelligent interfaces | High
Hyprland | Modern graphical composition | Very high
Niri | Alternative workspace navigation | High
COSMIC | Rust-based modular desktop | Very high
KDE Plasma | Comprehensive desktop functionality | Very high
Quickshell | Programmable graphical interface | Very high
NixOS | Reproducible system configuration | Very high
Bluefin | Cloud-native developer architecture | Very high
bootc | Image-based system deployment | Very high
Qubes OS | Application and workload isolation | Very high
Redox OS | Memory-safe OS architecture | High
seL4 | Formally verified security mechanisms | High
Genode | Component-based system architecture | High
OpenHarmony | Distributed cross-device functionality | Very high
Lomiri | Desktop and mobile convergence | Very high
GrapheneOS | Mobile security and privacy | High
Puter | Browser-accessible operating environment | Very high
WebVM | Browser-based virtualisation | Very high
WASI | Portable application execution | Very high
Tauri | Native and web application integration | High
Distrobox | Cross-distribution compatibility | High
Ansible | Automated infrastructure provisioning | High
""")

FEATURE_EXTENSIONS = _lines("""
Intelligent desktop
Universal graphical shell
Declarative configuration
Dynamic interface engine
Universal application runtime
Secure execution
Distributed computing
Developer workstation
System automation
Resource optimisation
Extensible ecosystem
Offline and online operation
""")

PROPOSED_ARCHITECTURE = _lines("""
Application ecosystem (Native apps/Web apps/Marketplace)
Aetherius ONE / Genesis (Intelligence/Agents/Memory/Reasoning)
Universal graphical shell (Desktop/Mobile/Tablet/Spatial)
System services (Settings/Automation/Identity/Networking)
Agent Bridge (Permissions/Tools/Devices/Execution)
Universal runtime (Native/WASM/Containers/VMs)
System management (Provisioning/Updates/Recovery)
Kernel and hardware abstraction (Scheduling/Memory/Drivers/Security)
Hardware and host platforms (Physical devices/Host OS/Cloud)
""")

# ---- 60 master inventory categories ----
KERNEL_MECHANISMS = _lines("""
Kernel design (monolithic/microkernel/hybrid/modular/exokernel/unikernel/multikernel)
Processor management
Process management
Memory management
Memory protection
Interrupt management
System calls
Interprocess communication
Resource management
Real-time execution
Kernel modules
Fault handling
Synchronisation
Hardware abstraction
Power management
Virtualisation
Security (MAC/capabilities/secure execution)
Observability
Compatibility (POSIX/ABI translation)
Verification (formal/memory safety/fuzz)
""")
KERNEL_REFERENCES = ["Linux", "BSD", "Redox", "seL4", "Zircon", "MINIX", "HelenOS", "GNU Hurd", "Genode", "Unikraft", "MirageOS"]

BOOT_MECHANISMS = _lines("""
BIOS and UEFI compatibility
Secure Boot
Measured Boot
Trusted Boot
TPM integration
Hardware root of trust
Bootloader management
GRUB/systemd-boot alternatives
Multiboot and dual-boot
Network boot/PXE
USB/removable-media boot
Live OS environments
Encrypted boot volumes
Initial RAM filesystem
Hardware discovery
Kernel selection
Boot configuration profiles
Recovery partitions
Safe mode
Emergency shell
Boot failure detection
Automatic rollback
A/B system partitions
Fast boot
Hibernation restoration
Boot splash and animation
First-boot provisioning
Unattended installation
Factory reset
Boot performance diagnostics
Bootable container images
Signed system images
Remote provisioning
""")

HARDWARE_CATEGORIES = _lines("""
CPU
GPU
AI accelerators
Memory
Storage
Displays
Audio
Cameras
Connectivity
Peripheral buses
Sensors
Biometrics
Input
Power
Robotics
Accessibility
Emerging hardware
""")
HARDWARE_SUPPORT_MECHANISMS = _lines("""
Driver discovery
Driver installation
Firmware updates
Hardware monitoring
Compatibility testing
Device permissions
Hot-plugging
Hardware diagnostics
Resource allocation
""")

SYSTEM_SERVICES = _lines("""
systemd/OpenRC/runit/alternative service managers
Service discovery
Service dependency resolution
Background daemons
Scheduled tasks
Startup applications
Session management
Event buses
D-Bus-style messaging
System notifications
Device management
User management
Authentication services
Logging services
Network services
Time synchronisation
Power services
Print services
Audio services
Clipboard services
Accessibility services
File indexing
Search services
Configuration services
Crash reporting
Watchdog services
Automatic service restart
Service isolation
Service health monitoring
Remote service management
Distributed service coordination
AI orchestration services
""")

FILESYSTEM_CATEGORIES = _lines("""
Filesystems (ext4/Btrfs/ZFS/XFS/F2FS/FAT/exFAT/NTFS interoperability)
Virtual filesystems (VFS/FUSE/pseudo-filesystems)
Volume management
Redundancy (RAID/mirroring/parity/replication)
Encryption
Snapshots
Storage efficiency
Network storage
Object storage
Distributed storage
File metadata
Recovery
Search
Storage management
Data portability
Offline access
""")

INSTALLATION_MECHANISMS = _lines("""
Graphical installer
Terminal installer
Automated installer
Minimal installation
Full installation
Developer installation
Gaming installation
Enterprise installation
Education installation
Server installation
Mobile installation
Embedded installation
Custom installation profiles
Hardware compatibility detection
Automatic partitioning
Manual partitioning
Disk encryption configuration
User account creation
Network configuration
Language and region selection
Accessibility setup
Desktop environment selection
Package selection
Driver selection
Offline installation
Network installation
Virtual-machine installation
Container deployment
Cloud image deployment
Browser-based access provisioning
Installation migration
Import existing user settings
Post-installation automation
Installation verification
Recovery media creation
""")

DECLARATIVE_CONFIG = _lines("""
Declarative system configuration
Declarative user configuration
Configuration versioning
Configuration rollback
Dotfile management
Configuration templates
Hardware-specific overrides
Dependency locking
Reproducible builds
Configuration validation
Configuration migration
Configuration inheritance
Configuration synchronisation
Configuration encryption
Secret management
Infrastructure as code
Policy as code
Desired-state reconciliation
Transactional configuration
Configuration auditing
AI-assisted configuration
""")

PACKAGE_MANAGEMENT = _lines("""
Native package manager
Graphical software centre
Command-line package manager
Application marketplace
Package repositories
Private repositories
Community repositories
Package signing
Dependency resolution
Dependency conflict detection
Package pinning
Package version selection
Package caching
Source compilation
Binary installation
Flatpak support
Snap support
AppImage support
OCI container images
Web application installation
Progressive web applications
WebAssembly applications
Plugin installation
Extension installation
Theme installation
Driver installation
Firmware installation
AI model installation
Agent installation
Application sandboxing
Application permissions
Application repair
Application rollback
Automatic updates
Manual updates
Scheduled updates
Offline updates
Delta updates
Transactional updates
Immutable system updates
Update channels
Stable/beta/nightly/experimental releases
Software bill of materials
Vulnerability scanning
Licence compatibility checking
Software provenance verification
""")

DISPLAY_COMPOSITOR = _lines("""
Display protocols (Wayland/X11 compatibility/remote)
Compositor
Window rendering
Animation engine
Display scaling
Colour management
Display synchronisation
Screen orientation
Multiple displays
Screen capture
Input routing
Direct scanout
Remote rendering
Virtual displays
Accessibility
Spatial rendering
""")

WINDOW_MANAGEMENT = _lines("""
Floating windows
Automatic tiling
Manual tiling
Dynamic tiling
Scrollable tiling
Binary-space partitioning
Stacking windows
Tabbed windows
Split-screen windows
Picture-in-picture
Fullscreen applications
Borderless fullscreen
Window snapping
Window grouping
Window docking
Window pinning
Always-on-top windows
Window minimisation
Window maximisation
Window resizing
Window positioning
Window transparency
Window rules
Application-specific layouts
Workspace-specific layouts
Keyboard-driven navigation
Mouse-driven navigation
Touch-driven navigation
Gesture-driven navigation
Focus management
Focus follows mouse
Window switching
Window overview
Application overview
Window history
Session restoration
Saved workspace layouts
Automatic workspace organisation
AI-assisted window organisation
Cross-monitor window movement
Cross-device application handoff
""")

DESKTOP_SHELL = _lines("""
Desktop
Taskbar
Dock
Status bar
Application launcher
Command palette
Control centre
Notification centre
System tray
Workspace switcher
Overview
Dashboard
Sidebar
Lock screen
Login screen
Screensaver
Global search
Clipboard manager
Widget engine
Plugin engine
Context menus
Session manager
AI assistant panel
""")

TABLET_FEATURES = _lines("""
Touch-first interface
Adaptive application layouts
Multi-touch gesture recognition
Tablet home screen
Application library
Floating application dock
Split-screen multitasking
Floating application windows
Full desktop mode
External display support
Keyboard and trackpad integration
Stylus support
Pressure sensitivity
Tilt sensitivity
Palm rejection
Handwriting recognition
Handwritten notes
Digital whiteboard
Drawing canvas
Document annotation
On-screen keyboard
Floating keyboard
Split keyboard
Keyboard shortcuts
Screen rotation
Rotation locking
Touch accessibility
Touch targets and scaling
External storage support
Presentation mode
Reading mode
Kiosk mode
Educational mode
Portable development environment
Remote desktop access
Desktop-to-tablet application continuity
""")

MOBILE_FEATURES = _lines("""
Home screen
Application drawer
Navigation
Cellular
Telephony
Messaging
Connectivity
Notifications
Camera
Location
Sensors
Mobile payments
Power
Emergency
Privacy
Multitasking
Convergence
Foldables
Synchronisation
Device recovery
""")

PERSONALISATION = _lines("""
Global themes
Light and dark modes
Automatic day/night themes
Dynamic colour extraction from wallpapers
Accent colours
Icon themes
Cursor themes
Font themes
Sound themes
Boot themes
Login themes
Lock-screen themes
Animated wallpapers
Live wallpapers
Video wallpapers
Wallpaper rotation
Desktop layout presets
Taskbar positioning
Dock positioning
Panel customisation
Widget positioning
Window border customisation
Window gaps
Rounded corners
Transparency
Blur intensity
Shadow intensity
Animation speed
Animation curves
Reduced-motion mode
Terminal colour schemes
Application theme synchronisation
Device-specific themes
Workspace-specific themes
Theme marketplace
Theme editor
Theme import and export
Theme preview
Theme rollback
AI-generated theme proposals
Accessibility-aware themes
""")

SETTINGS_CATEGORIES = _lines("""
System
Personalisation
Display
Desktop
Windows
Sound
Notifications
Power
Storage
Memory
Processor
Graphics
Network
Bluetooth
Cellular
USB
Devices
Keyboard
Mouse
Touchpad
Touchscreen
Stylus
Controllers
Camera
Microphone
Applications
Accounts
Users
Security
Privacy
Accessibility
Language
Region
Date and time
Search
Clipboard
Backup
Recovery
Developer
Virtualisation
Remote access
Cloud
AI
Automation
Marketplace
Parental controls
Enterprise
Experimental
Sustainability
""")

ADVANCED_CONFIG_MECHANISMS = _lines("""
Graphical settings editor
Command-line settings editor
Configuration-file editor
Settings search
Settings documentation
Settings dependency graph
Default-value registry
Configuration schema registry
Configuration validation
Configuration conflict detection
User-level configuration
System-level configuration
Device-level configuration
Application-level configuration
Organisation-level configuration
Profile-based configuration
Temporary session settings
Environment variables
Feature flags
Policy overrides
Configuration locking
Configuration history
Configuration comparison
Configuration snapshots
Configuration import
Configuration export
Configuration synchronisation
Configuration migration
Configuration repair
Factory defaults
Safe configuration preview
Permission-controlled settings API
AI-assisted settings explanation
AI-assisted configuration proposals
""")

ESSENTIAL_APPS = _lines("""
File Manager
Settings
Terminal
Software Centre
System Monitor
Task Manager
Disk Manager
Device Manager
Update Manager
Backup Manager
Recovery Manager
Network Manager
Firewall Manager
Security Centre
Log Viewer
Credential Manager
Archive Manager
Calculator
Clock
Calendar
Contacts
Notes
Text Editor
Document Viewer
Image Viewer
Media Player
Screenshot Tool
Screen Recorder
Clipboard Manager
Camera
Voice Recorder
Weather
Maps
Help Centre
Accessibility Centre
Notification Manager
Remote Desktop
Device Locator
""")

FILE_MANAGER_MECHANISMS = _lines("""
Single-pane and dual-pane views
Tabs
Tree navigation
Breadcrumb navigation
File previews
Image thumbnails
Metadata inspection
File permissions
File ownership
Batch renaming
Duplicate detection
File comparison
File hashing
File integrity verification
File compression
Archive browsing
Secure deletion where supported
Recycle bin
File recovery
Drag and drop
Clipboard operations
File tagging
Smart folders
Saved searches
Semantic file search
Network drive mounting
Cloud drive integration
Remote filesystem access
Encrypted folders
Version history
File synchronisation
Conflict resolution
File sharing
Temporary sharing links
QR-based sharing
Nearby device sharing
Application integration
Terminal integration
Custom file actions
Plugin support
AI-assisted file organisation
Data provenance and lineage
""")

PRODUCTIVITY_APPS = _lines("""
Word processor
Spreadsheet
Presentation
Database
PDF editor
Email client
Calendar
Task manager
Project manager
Knowledge base
Mind mapping
Whiteboard
Document scanner
Forms
Time tracker
Expense tracker
Personal organiser
Translation
Dictation
Collaboration
""")

COMMUNICATION_SOCIAL = _lines("""
Email
Instant messaging
SMS and RCS
Voice calls
Video calls
Group conferencing
VoIP
SIP communication
Screen sharing
Remote assistance
Contact management
Social networking
Community forums
Groups and channels
Blogging
Microblogging
News aggregation
RSS and Atom feeds
Podcast subscriptions
Livestreaming
Event management
Collaborative workspaces
Federated messaging
Matrix interoperability
ActivityPub interoperability
Nostr interoperability
End-to-end encrypted messaging
Peer-to-peer communication
Offline mesh messaging where supported
Cross-device message synchronisation
AI translation
Meeting transcription
Meeting summarisation
Communication moderation
Spam and abuse prevention
Identity and privacy controls
""")

INTERNET_BROWSER = _lines("""
Native web browser
Multiple rendering engines
Tab management
Tab groups
Workspaces
Browser profiles
Private browsing
Bookmarks
Reading lists
History
Download manager
Password manager
Passkeys
Browser extensions
Developer tools
Web application installation
Progressive web applications
WebAssembly execution
WebGPU
WebGL
WebRTC
Service workers
Offline web applications
Cookie management
Tracker blocking
Site permissions
Certificate inspection
DNS over HTTPS
Proxy configuration
VPN integration
Content filtering
Accessibility tools
Translation
Reader mode
Browser automation
AI-assisted browsing
Sandboxed browser agents
Cross-device browser synchronisation
Browser-based Aetherius desktop access
""")

CREATIVE_FIELDS = _lines("""
Photography
Graphic design
Digital art
Animation
Video editing
Audio editing
Music production
Broadcasting
Publishing
3D modelling
3D rendering
Visual effects
Game design
UI/UX design
Generative media
Spatial design
Asset management
""")

ENGINEERING_MANUFACTURING = _lines("""
2D CAD
3D CAD
Parametric modelling
Direct modelling
Generative design
Topology optimisation
Mechanical simulation
Structural analysis
Finite element analysis
Computational fluid dynamics
Thermal simulation
Electromagnetic simulation
Electrical circuit design
PCB design
Circuit simulation
Semiconductor design
FPGA development
Robotics simulation
Digital twins
Building information modelling
Architectural design
Civil engineering
Surveying
Geographic information systems
CAM
CNC programming
3D printing
Slicing
Additive manufacturing
Manufacturing process simulation
Materials selection
Product lifecycle management
Bill of materials management
Quality control
Industrial automation
PLC programming
SCADA integration
Industrial IoT
Predictive maintenance
Engineering documentation
Laboratory equipment integration
""")

SCIENTIFIC_DISCIPLINES = _lines("""
Mathematics
Physics
Chemistry
Biology
Medicine
Astronomy
Materials science
Earth sciences
Energy
Statistics
Data science
Quantum computing
Research management
Experimental research
Scientific collaboration
""")

DEVELOPER_WORKSTATION = _lines("""
IDE
Code editor
Terminal
Shell
Version control
Git interface
Language servers
Debug adapters
Compilers
Interpreters
Package managers
Build systems
Test frameworks
API client
Database client
Container manager
Virtual machine manager
Remote development
Documentation tools
Security tools
CI/CD
AI coding tools
""")

TERMINAL_ECOSYSTEM = _lines("""
Terminals
Shells
Shell prompts
Multiplexers
Editors
File managers
Search
Navigation
File viewing
File listing
Git interfaces
Git differences
System monitoring
Disk monitoring
System information
Networking
Data processing
Documentation
Task execution
Runtime management
Environment management
Containers
Kubernetes
AI coding
""")

LANGUAGE_SUPPORT = _lines("""
C
C++
Rust
Zig
Go
Python
JavaScript
TypeScript
Java
Kotlin
Swift
C#
F#
Dart
Ruby
PHP
Lua
Perl
R
Julia
Haskell
OCaml
Elixir
Erlang
Scala
Assembly
SQL
HTML and CSS
WebAssembly
Solidity and supported smart-contract languages
Qiskit and other quantum programming environments
VHDL and Verilog
Domain-specific languages
Experimental ternary computing languages and simulators
""")

SDLC_MECHANISMS = _lines("""
Requirements management
Architecture modelling
Technical specifications
Dependency graphs
Project scaffolding
Code generation
Source control
Branch management
Pull requests
Code review
Static analysis
Dynamic analysis
Unit testing
Integration testing
End-to-end testing
Regression testing
Property-based testing
Fuzz testing
Performance testing
Accessibility testing
Compatibility testing
Security testing
Reproducible builds
Artifact signing
Release management
Deployment
Infrastructure provisioning
Observability
Incident management
Rollback
Evidence collection
Independent verification
Continuous improvement
""")

SECURITY_LAYERS = _lines("""
Hardware security
Boot security
Kernel security
Process security
Application security
Network security
Identity
Access control
Data security
Secret management
Supply-chain security
Runtime monitoring
Audit
Recovery
Virtualisation
AI security
Privacy
Enterprise security
""")
SECURITY_REFERENCES = ["Qubes OS", "GrapheneOS", "seL4", "Genode", "Tails", "Whonix", "Redox", "hardened Linux/BSD configurations"]

PRIVACY_PERMISSIONS = _lines("""
Camera permissions
Microphone permissions
Location permissions
Contact permissions
Calendar permissions
File permissions
Storage permissions
Network permissions
Bluetooth permissions
Nearby device permissions
Notification permissions
Clipboard permissions
Screen recording permissions
Accessibility permissions
Background execution permissions
Sensor permissions
AI model permissions
AI agent permissions
Financial transaction permissions
Remote execution permissions
Hardware control permissions
Temporary permissions
One-time permissions
Session-based permissions
Permission expiration
Permission revocation
Permission history
Data export
Data deletion
Telemetry controls
Tracking controls
Privacy dashboard
Sensitive information detection
Data retention policies
Personal information redaction
Private browsing and private workspaces
""")

BACKUP_RESILIENCE = _lines("""
Full system backup
Incremental backup
Differential backup
Application backup
User profile backup
Configuration backup
Encrypted backup
Local backup
Network backup
Cloud backup
Offline backup
Immutable backup
Snapshot management
Restore points
Automatic rollback
Boot recovery
Application recovery
Database recovery
Filesystem recovery
Disaster recovery
Device migration
Failed-update recovery
Crash recovery
Interrupted-task recovery
Power-loss recovery
Network interruption recovery
Corruption detection
Backup integrity verification
Restore testing
Recovery key management
Recovery documentation
AI task checkpointing
Distributed workload recovery
""")

NETWORKING_ARCH = _lines("""
Network stack (TCP/IP/IPv4/IPv6/UDP/QUIC)
Wired networking
Wireless networking
Addressing
Name resolution
Routing
Security
VPN
Remote access
File sharing
Service discovery
Peer-to-peer
Distributed communication
API communication
IoT communication
Network monitoring
Network automation
Edge computing
Offline networking
""")

CROSS_DEVICE = _lines("""
Universal user identity
Device registration
Device discovery
Device authentication
Device trust relationships
Device capability registry
Shared clipboard
Shared files
Shared notifications
Shared calendars
Shared contacts
Shared browser sessions
Shared application state
Shared workspaces
Application handoff
Cross-device calling
Cross-device messaging
Remote keyboard and mouse
Remote display
Secondary display mode
Remote camera access with permission
Remote microphone access with permission
Distributed storage
Distributed computation
Remote GPU access
Distributed AI inference
Task migration
Workload scheduling
Device health monitoring
Device resource discovery
Automatic reconnection
Offline synchronisation
Conflict resolution
End-to-end encrypted synchronisation
Device revocation
Lost-device recovery
Family device management
Enterprise device management
""")
CROSS_DEVICE_REFS = ["OpenHarmony", "Plan 9", "Inferno", "Lomiri", "other distributed/convergent environments"]

VIRTUALISATION_COMPAT = _lines("""
KVM
QEMU
Xen
Firecracker
Cloud Hypervisor
VirtualBox
libvirt
Docker
Podman
containerd
LXC/LXD
Distrobox
Wine
Proton
Box64
FEX
Waydroid
WebAssembly
WASI
WebVM
Remote application streaming
Unikernels
Dev Containers
""")
COMPAT_NOTE = "Compatibility is not universal; proprietary apps/drivers/services may need licensing, compatibility layers or original platform."

AI_ARCH_STACK = _lines("""
User interaction (Voice/Text/Vision/Gesture/Context)
Aetherius ONE (Assistant/Agent orchestration/System intelligence)
Genesis (Cognition/Native model/Memory/Learning)
Agent Bridge (Tools/Permissions/Devices/Secure execution)
AI runtime (Local models/Cloud models/Distributed inference)
Compute abstraction (CPU/GPU/NPU/Remote accelerators)
""")

AI_MODELS_INFERENCE = _lines("""
Local language models
Cloud language models
Multimodal models
Vision models
Speech recognition
Speech synthesis
Audio understanding
Image generation
Video generation
3D generation
Embedding models
Reranking models
Scientific models
Mathematical reasoning models
Code models
Robotics models
Small specialised models
Model registry
Model downloading
Model versioning
Model provenance
Model benchmarking
Model quantisation
Model compression
Model optimisation
Model routing
Model fallback
Model ensembles
Distributed inference
Offline inference
Hardware acceleration
Context management
Inference caching
Cost accounting
Resource budgets
Training and evaluation infrastructure
Native tokenizer development
Dataset governance
Model safety evaluation
""")

AI_AGENT_MECHANISMS = _lines("""
Agent registry
Agent identity
Agent lifecycle
Planning engine
Task scheduler
Tool registry
Agent communication
Agent collaboration
Agent memory
Knowledge retrieval
Skill registry
Workflow engine
Execution sandbox
Permission engine
Approval engine
Budget engine
Evaluation engine
Evidence registry
Checkpoint engine
Observability
Security monitoring
Continuous improvement
Emergency stop
""")

AI_ASSISTANT_APPS = _lines("""
Personal assistant
Operating-system assistant
Research assistant
Scientific assistant
Engineering assistant
Software-development assistant
Cybersecurity assistant
Educational tutor
Business assistant
Financial information assistant
Creative assistant
Medical information assistant
Legal information assistant
Accessibility assistant
Communication assistant
Translation assistant
Travel assistant
Home automation assistant
Robotics assistant
Data analysis assistant
Project management assistant
File organisation assistant
System maintenance assistant
Knowledge management assistant
Multi-agent orchestration dashboard
AI command centre
""")

AI_SETTINGS_GOVERNANCE = _lines("""
AI enable/disable controls
Local-only mode
Cloud-only mode
Hybrid mode
Offline mode
Provider selection
Model selection
Reasoning configuration
Context limits
Memory enable/disable
Memory inspection
Memory retention
Memory export
Data source permissions
Camera access
Microphone access
Screen access
File access
Network access
Tool access
Code execution access
Remote worker access
Financial transaction authorisation
Spending limits
Token budgets
Compute budgets
Energy budgets
Agent concurrency limits
Autonomous execution limits
Approval requirements
Safety policies
Child-safe modes
Audit history
AI activity indicators
Emergency stop
Independent verification requirements
""")

ECOMMERCE_MARKETPLACE = _lines("""
Application store
Digital product marketplace
Physical product marketplace
Software marketplace
AI model marketplace
AI agent marketplace
Plugin marketplace
Theme marketplace
Dataset marketplace
CAD and 3D model marketplace
Educational content marketplace
Professional services marketplace
Seller accounts
Buyer accounts
Product listings
Product search
Shopping carts
Checkout
Payment processing
Subscriptions
Licensing
Digital delivery
Inventory management
Order management
Shipping integration
Returns and refunds
Reviews
Recommendations
Seller analytics
Fraud detection
Dispute resolution
Tax management
Consumer protection
Marketplace moderation
""")

ELEARNING = _lines("""
Learning management system
AI tutor
Virtual classroom
Assessment engine
Curriculum manager
Skills registry
Certification
Digital library
Virtual laboratories
Coding environment
Simulation engine
Collaboration
Accessibility
Parental dashboard
Teacher dashboard
Gamification
Offline learning
Learning marketplace
""")

EMPLOYMENT = _lines("""
Job search
Job aggregation
Professional profiles
CV builder
Cover letter builder
Portfolio management
Skills assessment
Career planning
Job matching
Application tracking
Interview preparation
Recruitment tools
Employer dashboards
Freelance marketplace
Contractor management
Professional networking
Training recommendations
Credential verification
Apprenticeship search
Remote-work marketplace
Contract management
Timesheets
Invoicing
Employment compliance
Professional reputation systems
""")

BUSINESS_ENTERPRISE = _lines("""
Customer relationship management
Enterprise resource planning
Accounting
Bookkeeping
Payroll
Tax management
Procurement
Inventory management
Supply-chain management
Warehouse management
Manufacturing management
Sales management
Marketing automation
Human resources
Customer support
Helpdesk
Contract management
Document management
Business intelligence
Data analytics
Risk management
Compliance management
Governance
Asset management
Fleet management
Facilities management
Construction management
Quality management
Business process automation
Enterprise AI agents
""")

FINANCIAL = _lines("""
Personal budgeting
Income and expense tracking
Financial dashboards
Cash-flow management
Savings management
Financial forecasting
Banking integrations
Payment processing
Invoicing
Tax calculation
Portfolio tracking
Market information
Investment research
Trading simulation
Paper trading
Authorised trading automation
Risk controls
Transaction limits
Digital wallets
Blockchain explorers
Smart-contract interaction
Digital asset management
NFT management
Decentralised finance interfaces
Financial audit trails
Fraud monitoring
Regulatory and jurisdictional controls
Human approval for sensitive transactions
""")

GAMING_ENTERTAINMENT = _lines("""
Game launcher
Game library
Game marketplace
Native games
Compatibility-layer games
Cloud gaming
Remote game streaming
Controller management
Graphics optimisation
Performance overlays
Game recording
Livestreaming
Multiplayer networking
Voice chat
Achievements
Leaderboards
Mod management
Game saves
Cloud save synchronisation
Parental controls
VR gaming
AR gaming
Game development
Emulation where legally permitted
Music streaming
Video streaming
Podcast playback
eBook reading
Audiobook playback
Digital television
Media centre
""")

SMART_TV = _lines("""
Remote-control navigation
Large-screen interface
Streaming applications
Local media library
Casting
Screen mirroring
HDMI-CEC
Audio passthrough
Surround sound
HDR playback
Television tuner support
Electronic programme guide
Gaming mode
Voice control
Multi-user profiles
Parental controls
Smart home dashboard
""")

AUTOMOTIVE = _lines("""
Infotainment
Navigation
Traffic information
Media playback
Hands-free communication
Vehicle telemetry
Diagnostic information
Charging information
Energy consumption
Fleet management
Vehicle maintenance records
Smartphone integration
Voice assistance
Passenger entertainment
Driver distraction controls
Automotive network interfaces
Secure separation from safety-critical vehicle systems
""")

WEARABLES = _lines("""
Smartwatch interface
Smart ring integration
Smart glasses interface
Notifications
Calls and messaging
Activity monitoring
Sleep monitoring
Environmental sensing
Navigation
Voice commands
Gesture recognition
Device authentication
Low-power operation
Bluetooth Low Energy
Health data interoperability
Emergency alerts
Cross-device synchronisation
Privacy controls
""")

SPATIAL = _lines("""
Spatial compositor
3D application windows
Virtual workspaces
Hand tracking
Eye tracking
Head tracking
Gesture input
Voice input
Spatial audio
Environmental mapping
Object recognition
Virtual monitors
Mixed-reality overlays
OpenXR integration
Spatial anchors
Immersive collaboration
Virtual laboratories
Engineering visualisation
Digital twins
Spatial development tools
Safety boundaries
Sensor privacy
""")

ROBOTICS_IOT_EMBEDDED = _lines("""
Embedded operating environments
Real-time scheduling
Sensor integration
Actuator integration
Motor control interfaces
Robot simulation
Robot operating middleware
ROS 2 integration
Computer vision
Mapping and localisation
Navigation
Industrial automation
Smart home integration
Matter interoperability
Thread networking
MQTT messaging
Edge AI
Device provisioning
Firmware management
Over-the-air updates
Device monitoring
Digital twins
Distributed robot coordination
Hardware-in-the-loop testing
Physical safety interlocks
Emergency stop mechanisms
Human authorisation for consequential physical actions
""")

EMERGING_COMPUTE = _lines("""
Binary computing
Balanced ternary
Ternary emulation
Quantum computing
Quantum simulation
Hybrid quantum-classical
Neuromorphic computing
Photonic computing
Analog computing
FPGA computing
GPU computing
NPU computing
Distributed computing
Edge computing
Confidential computing
Post-quantum cryptography
""")
EMERGING_NOTE = "Research/experimental extensions exposed through capability abstraction; not mature universal desktop features."

DATA_KNOWLEDGE = _lines("""
Relational databases
Document databases
Graph databases
Vector databases
Time-series databases
Object storage
Key-value storage
Search indexes
Knowledge graphs
Semantic search
Ontologies
Metadata registries
Dataset catalogues
Data lineage
Data provenance
Data versioning
Data quality management
Data validation
Data deduplication
Data classification
Data transformation
Data pipelines
Stream processing
Event sourcing
Data federation
Data synchronisation
Data governance
Personal knowledge management
Organisational knowledge management
Scientific knowledge management
AI memory architecture
Research evidence registries
""")

SUSTAINABILITY = _lines("""
Energy monitoring
Application-level energy accounting
CPU and GPU power profiles
Battery health monitoring
Adaptive charging
Thermal optimisation
Low-power AI inference
Energy-availability workload scheduling
Resource-aware task execution
Carbon-aware cloud scheduling where reliable
Storage deduplication
Efficient network transfers
Incremental updates
Lightweight application profiles
Legacy hardware support
Modular hardware support
Repairability information
Hardware lifecycle management
Device reuse
Offline-first computing
Distributed resource sharing
Environmental impact reporting
Sustainable procurement tools
""")

REFERENCE_COMPARISON = _lines("""
Omarchy
Omakub
ML4W
HyDE
JaKooLit
end-4
Dank Linux
Noctalia
Caelestia
Archcraft
CachyOS
Garuda
EndeavourOS
NixOS
GNU Guix
Home Manager
Bluefin
Aurora
Bazzite
Fedora Atomic
Vanilla OS
openSUSE Aeon
blendOS
Bedrock Linux
Pop!_OS
COSMIC
KDE Plasma
GNOME
Cinnamon
Xfce
LXQt
Pantheon
Deepin
Enlightenment
Hyprland
Niri
Sway
Wayfire
River
Qtile
AwesomeWM
Quickshell
AGS/Astal
Fabric
Eww
Waybar
Smithay
Lomiri
Phosh
Plasma Mobile
Maui Shell
Sxmo
postmarketOS
Ubuntu Touch
Sailfish OS
GrapheneOS
OpenHarmony
Qubes OS
Tails
Whonix
Redox
seL4
Genode/Sculpt
Fuchsia
MINIX
HelenOS
GNU Hurd
Haiku
SerenityOS
Plan 9
Inferno
FreeBSD
GhostBSD
NomadBSD
Unikraft
MirageOS
WASI
Puter
OS.js
daedalOS
WebVM
Raycast
Hammerspoon
AeroSpace/Yabai
GlazeWM/Komorebi
PowerToys
Windhawk
Seelen UI
Ansible
Chezmoi
Packer
bootc
OSTree
Distrobox
Tauri
Flutter
LVGL
""")

LAYERED_ARCHITECTURE = _lines("""
20 Digital ecosystem (Commerce, education, social, employment, business, entertainment)
19 Application ecosystem (Native, web, mobile, scientific and engineering applications)
18 Marketplace and extensions (Apps, agents, models, plugins, themes and datasets)
17 Intelligent experience (Aetherius ONE, Genesis, voice, vision and contextual assistance)
16 Universal interface (Desktop, tablet, mobile, automotive, wearable and spatial)
15 Graphical shell (Windows, workspaces, widgets, notifications and settings)
14 Developer platform (IDE, SDKs, APIs, compilers, testing and deployment)
13 Knowledge and data (Databases, search, memory, provenance and synchronisation)
12 Automation and orchestration (Workflows, agents, tasks, events and scheduling)
11 Agent Bridge (Secure tool, device, service and execution interoperability)
10 Identity and governance (Permissions, policies, consent, budgets and audit)
09 Application runtime (Native, WASM, containers, virtual machines and compatibility)
08 Distributed services (Device discovery, remote execution and resource sharing)
07 System services (Processes, sessions, audio, networking and background services)
06 System lifecycle (Installation, configuration, packages, updates and recovery)
05 Security and isolation (Sandboxing, encryption, verification and access control)
04 Kernel architecture (Scheduling, memory, IPC, filesystems and system calls)
03 Hardware abstraction (Drivers, firmware, sensors and accelerator interfaces)
02 Boot and trust (UEFI, secure boot, hardware trust and initialisation)
01 Physical and virtual hardware (CPU, GPU, NPU, storage, devices and remote compute)
""")

DEPLOYMENT_MODES = _lines("""
Bare-metal OS
Dual boot
Live OS
Virtual OS
Hosted desktop
Browser OS
PWA
Mobile OS
Mobile application
Tablet OS
Server OS
Cloud OS
Edge OS
Embedded OS
Robotics OS
Automotive environment
Wearable environment
Spatial environment
Offline OS
Hybrid OS
""")

CENTRAL_MANAGEMENT_APPS = _lines("""
Aetherius Settings
Aetherius Control Centre
Aetherius System Manager
Aetherius Device Manager
Aetherius Security Centre
Aetherius Network Centre
Aetherius Storage Centre
Aetherius Recovery Centre
Aetherius Update Centre
Aetherius Software Centre
Aetherius Store
Aetherius Workspace
Aetherius IDE
Aetherius Terminal
Aetherius Cloud
Aetherius Virtualisation
Aetherius Knowledge
Aetherius Automation
Aetherius ONE
Genesis
Agent Bridge
Aetherius Family
Aetherius Enterprise
Aetherius Research Lab
Aetherius Mission Control
""")

HIDDEN_REQUIREMENTS = _lines("""
Identity
Time
Localisation
Accessibility
Compatibility
Configuration
Reliability
Distributed systems
Synchronisation
Storage
Networking
Security
Supply chain
Privacy
Applications
Performance
Observability
Updates
AI
Agents
Finance
Hardware
Testing
Documentation
Governance
Recovery
Sustainability
Legal
Extensibility
""")

REQUIRED_REGISTRIES = _lines("""
Requirements registry
Architecture registry
Application registry
Feature registry
Mechanism registry
Settings registry
API registry
Protocol registry
Driver registry
Runtime registry
Device registry
Model registry
Agent registry
Tool registry
Plugin registry
Security registry
Dependency registry
Licence registry
Research registry
Evidence registry
Test registry
Failure registry
Release registry
Decision registry
Superseded registry
""")

COMPLETION_CHECKLIST = _lines("""
Requirement identified
Research and provenance recorded
Architecture specified
Dependencies resolved
Implementation completed
Integration completed
Functional tests passed
Security tests passed
Compatibility verified
Independent verification completed
Evidence recorded
Release readiness confirmed
""")

RESOURCES = _lines("""
Omarchy
Hyprland
Arch Linux
NixOS
GNU Guix
KDE
GNOME
COSMIC
Quickshell
Wayland
Smithay
Linux kernel
FreeBSD
Redox
seL4
Genode
Qubes OS
Fuchsia
OpenHarmony
postmarketOS
GrapheneOS
Universal Blue
bootc
WebAssembly
Puter
WebVM
Ansible
ROS 2
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("UOS-01", "Kernel architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-02", "Boot and initialisation architecture", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-03", "Hardware and device architecture", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-04", "System services and initialisation", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-05", "Filesystem and storage architecture", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-06", "Operating-system installation", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-07", "Declarative configuration and provisioning", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-08", "Package and application management", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-09", "Display server and compositor", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-10", "Window management", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-11", "Desktop shell", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-12", "Tablet architecture", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-13", "Mobile architecture", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-14", "Interface customisation and personalisation", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-15", "Main system settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-16", "Advanced configuration mechanisms", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-17", "Essential built-in applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-18", "File manager architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-19", "Productivity and office applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-20", "Communication and social applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-21", "Internet and browser architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-22", "Creative and multimedia applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-23", "Engineering and manufacturing applications", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("UOS-24", "Scientific research applications", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-25", "Developer workstation", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-26", "Terminal and command-line ecosystem", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("UOS-27", "Development language support", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("UOS-28", "Software-development lifecycle", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("UOS-29", "Security architecture", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-30", "Privacy and permission settings", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-31", "Backup, recovery and resilience", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-32", "Networking architecture", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-33", "Cross-device architecture", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-34", "Virtualisation and application compatibility", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-35", "Native AI architecture", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-36", "AI models and inference", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-37", "AI agent mechanisms", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-38", "AI assistant applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-39", "AI settings and governance", "security_privacy_sovereignty", "GOV", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-40", "E-commerce and marketplace architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-41", "E-learning and education architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-42", "Employment and professional ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-43", "Business and enterprise applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-44", "Financial and digital asset ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-45", "Gaming and entertainment architecture", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-46", "Smart television and media centre", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-47", "Automotive operating environment", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-48", "Wearables and smart devices", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-49", "AR, VR and spatial computing", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-50", "Robotics, IoT and embedded systems", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-51", "Quantum, ternary and heterogeneous computing", "kernel", "KRN", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("UOS-52", "Data and knowledge architecture", "data_and_storage", "DATA", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("UOS-53", "Sustainability and resource efficiency", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-54", "Reference architecture comparison", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-55", "Complete layered target architecture (20 layers)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("UOS-56", "Universal deployment modes", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("UOS-57", "Central management applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("UOS-58", "Hidden infrastructure and operational requirements", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("UOS-59", "Required architecture registries", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("UOS-60", "Completion criteria and acceptance gate", "security_privacy_sovereignty", "GOV", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 60 or len(set(ids)) != 60:
        problems.append("expected 60 unique master sections")
    if len(LAYERED_ARCHITECTURE) != 20:
        problems.append(f"expected 20 layered architecture entries, got {len(LAYERED_ARCHITECTURE)}")
    if len(DEPLOYMENT_MODES) != 20:
        problems.append(f"expected 20 deployment modes, got {len(DEPLOYMENT_MODES)}")
    if len(CENTRAL_MANAGEMENT_APPS) != 25:
        problems.append(f"expected 25 central management apps, got {len(CENTRAL_MANAGEMENT_APPS)}")
    if len(REQUIRED_REGISTRIES) != 25:
        problems.append(f"expected 25 required registries, got {len(REQUIRED_REGISTRIES)}")
    if len(COMPLETION_CHECKLIST) != 12:
        problems.append(f"expected 12 completion criteria, got {len(COMPLETION_CHECKLIST)}")
    if len(SIMILAR_OS) != 31:
        problems.append(f"expected 31 similar OS entries, got {len(SIMILAR_OS)}")
    if len(OMARCHY_ALTERNATIVES) != 15:
        problems.append("expected 15 Omarchy alternatives")
    if len(PRIORITY_PROJECTS) != 25:
        problems.append("expected 25 priority projects")
    if len(RESOURCES) != 28:
        problems.append("expected 28 resources")
    for name, coll in [("similar OS", SIMILAR_OS), ("Omarchy alternatives", OMARCHY_ALTERNATIVES),
                       ("window managers", WINDOW_MANAGERS), ("desktop environments", DESKTOP_ENVIRONMENTS),
                       ("shell frameworks", SHELL_FRAMEWORKS), ("config frameworks", CONFIG_FRAMEWORKS),
                       ("non-Linux environments", NON_LINUX_ENVIRONMENTS), ("experimental OS", EXPERIMENTAL_OS),
                       ("priority projects", PRIORITY_PROJECTS), ("feature extensions", FEATURE_EXTENSIONS),
                       ("proposed architecture", PROPOSED_ARCHITECTURE), ("kernel mechanisms", KERNEL_MECHANISMS),
                       ("kernel references", KERNEL_REFERENCES), ("boot mechanisms", BOOT_MECHANISMS),
                       ("hardware categories", HARDWARE_CATEGORIES), ("hardware support", HARDWARE_SUPPORT_MECHANISMS),
                       ("system services", SYSTEM_SERVICES), ("filesystem categories", FILESYSTEM_CATEGORIES),
                       ("installation", INSTALLATION_MECHANISMS), ("declarative config", DECLARATIVE_CONFIG),
                       ("package management", PACKAGE_MANAGEMENT), ("display compositor", DISPLAY_COMPOSITOR),
                       ("window management", WINDOW_MANAGEMENT), ("desktop shell", DESKTOP_SHELL),
                       ("tablet features", TABLET_FEATURES), ("mobile features", MOBILE_FEATURES),
                       ("personalisation", PERSONALISATION), ("settings categories", SETTINGS_CATEGORIES),
                       ("advanced config", ADVANCED_CONFIG_MECHANISMS), ("essential apps", ESSENTIAL_APPS),
                       ("file manager", FILE_MANAGER_MECHANISMS), ("productivity apps", PRODUCTIVITY_APPS),
                       ("communication/social", COMMUNICATION_SOCIAL), ("internet/browser", INTERNET_BROWSER),
                       ("creative fields", CREATIVE_FIELDS), ("engineering", ENGINEERING_MANUFACTURING),
                       ("scientific disciplines", SCIENTIFIC_DISCIPLINES), ("developer workstation", DEVELOPER_WORKSTATION),
                       ("terminal ecosystem", TERMINAL_ECOSYSTEM), ("language support", LANGUAGE_SUPPORT),
                       ("SDLC", SDLC_MECHANISMS), ("security layers", SECURITY_LAYERS), ("security refs", SECURITY_REFERENCES),
                       ("privacy permissions", PRIVACY_PERMISSIONS), ("backup resilience", BACKUP_RESILIENCE),
                       ("networking arch", NETWORKING_ARCH), ("cross-device", CROSS_DEVICE),
                       ("cross-device refs", CROSS_DEVICE_REFS), ("virtualisation", VIRTUALISATION_COMPAT),
                       ("AI stack", AI_ARCH_STACK), ("AI models", AI_MODELS_INFERENCE),
                       ("AI agent mechanisms", AI_AGENT_MECHANISMS), ("AI assistant apps", AI_ASSISTANT_APPS),
                       ("AI settings governance", AI_SETTINGS_GOVERNANCE), ("ecommerce", ECOMMERCE_MARKETPLACE),
                       ("elearning", ELEARNING), ("employment", EMPLOYMENT), ("business", BUSINESS_ENTERPRISE),
                       ("financial", FINANCIAL), ("gaming", GAMING_ENTERTAINMENT), ("smart TV", SMART_TV),
                       ("automotive", AUTOMOTIVE), ("wearables", WEARABLES), ("spatial", SPATIAL),
                       ("robotics/IoT", ROBOTICS_IOT_EMBEDDED), ("emerging compute", EMERGING_COMPUTE),
                       ("data/knowledge", DATA_KNOWLEDGE), ("sustainability", SUSTAINABILITY),
                       ("reference comparison", REFERENCE_COMPARISON), ("layered architecture", LAYERED_ARCHITECTURE),
                       ("deployment modes", DEPLOYMENT_MODES), ("management apps", CENTRAL_MANAGEMENT_APPS),
                       ("hidden requirements", HIDDEN_REQUIREMENTS), ("required registries", REQUIRED_REGISTRIES),
                       ("completion checklist", COMPLETION_CHECKLIST), ("resources", RESOURCES)]:
        if not coll:
            problems.append(f"empty {name}")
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
    return {"sections": len(SECTIONS), "similar_os": len(SIMILAR_OS), "omarchy_alternatives": len(OMARCHY_ALTERNATIVES),
            "window_managers": len(WINDOW_MANAGERS), "desktop_environments": len(DESKTOP_ENVIRONMENTS),
            "shell_frameworks": len(SHELL_FRAMEWORKS), "config_frameworks": len(CONFIG_FRAMEWORKS),
            "non_linux_environments": len(NON_LINUX_ENVIRONMENTS), "experimental_os": len(EXPERIMENTAL_OS),
            "priority_projects": len(PRIORITY_PROJECTS), "feature_extensions": len(FEATURE_EXTENSIONS),
            "proposed_architecture": len(PROPOSED_ARCHITECTURE), "kernel_mechanisms": len(KERNEL_MECHANISMS),
            "kernel_references": len(KERNEL_REFERENCES), "boot_mechanisms": len(BOOT_MECHANISMS),
            "hardware_categories": len(HARDWARE_CATEGORIES), "hardware_support": len(HARDWARE_SUPPORT_MECHANISMS),
            "system_services": len(SYSTEM_SERVICES), "filesystem_categories": len(FILESYSTEM_CATEGORIES),
            "installation": len(INSTALLATION_MECHANISMS), "declarative_config": len(DECLARATIVE_CONFIG),
            "package_management": len(PACKAGE_MANAGEMENT), "display_compositor": len(DISPLAY_COMPOSITOR),
            "window_management": len(WINDOW_MANAGEMENT), "desktop_shell": len(DESKTOP_SHELL),
            "tablet_features": len(TABLET_FEATURES), "mobile_features": len(MOBILE_FEATURES),
            "personalisation": len(PERSONALISATION), "settings_categories": len(SETTINGS_CATEGORIES),
            "advanced_config": len(ADVANCED_CONFIG_MECHANISMS), "essential_apps": len(ESSENTIAL_APPS),
            "file_manager": len(FILE_MANAGER_MECHANISMS), "productivity_apps": len(PRODUCTIVITY_APPS),
            "communication_social": len(COMMUNICATION_SOCIAL), "internet_browser": len(INTERNET_BROWSER),
            "creative_fields": len(CREATIVE_FIELDS), "engineering": len(ENGINEERING_MANUFACTURING),
            "scientific_disciplines": len(SCIENTIFIC_DISCIPLINES), "developer_workstation": len(DEVELOPER_WORKSTATION),
            "terminal_ecosystem": len(TERMINAL_ECOSYSTEM), "language_support": len(LANGUAGE_SUPPORT),
            "sdlc": len(SDLC_MECHANISMS), "security_layers": len(SECURITY_LAYERS), "security_refs": len(SECURITY_REFERENCES),
            "privacy_permissions": len(PRIVACY_PERMISSIONS), "backup_resilience": len(BACKUP_RESILIENCE),
            "networking_arch": len(NETWORKING_ARCH), "cross_device": len(CROSS_DEVICE),
            "cross_device_refs": len(CROSS_DEVICE_REFS), "virtualisation": len(VIRTUALISATION_COMPAT),
            "ai_stack": len(AI_ARCH_STACK), "ai_models": len(AI_MODELS_INFERENCE),
            "ai_agent_mechanisms": len(AI_AGENT_MECHANISMS), "ai_assistant_apps": len(AI_ASSISTANT_APPS),
            "ai_settings_governance": len(AI_SETTINGS_GOVERNANCE), "ecommerce": len(ECOMMERCE_MARKETPLACE),
            "elearning": len(ELEARNING), "employment": len(EMPLOYMENT), "business": len(BUSINESS_ENTERPRISE),
            "financial": len(FINANCIAL), "gaming": len(GAMING_ENTERTAINMENT), "smart_tv": len(SMART_TV),
            "automotive": len(AUTOMOTIVE), "wearables": len(WEARABLES), "spatial": len(SPATIAL),
            "robotics_iot": len(ROBOTICS_IOT_EMBEDDED), "emerging_compute": len(EMERGING_COMPUTE),
            "data_knowledge": len(DATA_KNOWLEDGE), "sustainability": len(SUSTAINABILITY),
            "reference_comparison": len(REFERENCE_COMPARISON), "layered_architecture": len(LAYERED_ARCHITECTURE),
            "deployment_modes": len(DEPLOYMENT_MODES), "central_management_apps": len(CENTRAL_MANAGEMENT_APPS),
            "hidden_requirements": len(HIDDEN_REQUIREMENTS), "required_registries": len(REQUIRED_REGISTRIES),
            "completion_checklist": len(COMPLETION_CHECKLIST), "resources": len(RESOURCES), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Master reference inventory crosswalk only; not an implementation or verification claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Universal operating-system master architecture reference baseline", "",
          "**Status:** owner-supplied Omarchy-adjacent survey plus 60-category master OS architecture/features inventory mapped to Aetherius architecture. **No implementation or independent verification claim is made.**", "",
          f"Master sections: {v['sections']} · Similar OS entries: {v['similar_os']} · Omarchy alternatives: {v['omarchy_alternatives']} · Priority projects: {v['priority_projects']} · Layered architecture: {v['layered_architecture']} · Deployment modes: {v['deployment_modes']} · Central app concepts: {v['central_management_apps']} · Required registries: {v['required_registries']} · Completion criteria: {v['completion_checklist']}", "",
          "## Master section crosswalk", "", "| Ref ID | Master inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference project survey", "",
           "### Operating systems similar to Omarchy", "", ", ".join(SIMILAR_OS), "",
           "### Direct Omarchy alternatives", "", ", ".join(OMARCHY_ALTERNATIVES), "",
           "### Window managers/compositors", "", ", ".join(WINDOW_MANAGERS), "",
           "### Desktop environments", "", ", ".join(DESKTOP_ENVIRONMENTS), "",
           "### Shell/framework development", "", ", ".join(SHELL_FRAMEWORKS), "",
           "### Configuration/provisioning frameworks", "", ", ".join(CONFIG_FRAMEWORKS), "",
           "### Non-Linux environments", "", ", ".join(NON_LINUX_ENVIRONMENTS), "",
           "### Experimental/unconventional OS", "", ", ".join(EXPERIMENTAL_OS), "",
           "### Priority projects", "", *[f"- {x}" for x in PRIORITY_PROJECTS], "",
           "### Proposed feature extensions", "", ", ".join(FEATURE_EXTENSIONS), "",
           "### Proposed architecture layers", "", *[f"- {x}" for x in PROPOSED_ARCHITECTURE], "",
           "## Master inventory families", "",
           f"- Kernel: {len(KERNEL_MECHANISMS)} mechanisms / {len(KERNEL_REFERENCES)} references; boot: {len(BOOT_MECHANISMS)}; hardware: {len(HARDWARE_CATEGORIES)} categories + {len(HARDWARE_SUPPORT_MECHANISMS)} support mechanisms; system services: {len(SYSTEM_SERVICES)}",
           f"- Filesystem categories: {len(FILESYSTEM_CATEGORIES)}; installation mechanisms: {len(INSTALLATION_MECHANISMS)}; declarative config: {len(DECLARATIVE_CONFIG)}; package/application management: {len(PACKAGE_MANAGEMENT)}",
           f"- Display compositor: {len(DISPLAY_COMPOSITOR)}; window management: {len(WINDOW_MANAGEMENT)}; desktop shell: {len(DESKTOP_SHELL)}; tablet: {len(TABLET_FEATURES)}; mobile: {len(MOBILE_FEATURES)}; personalisation: {len(PERSONALISATION)}",
           f"- Settings categories: {len(SETTINGS_CATEGORIES)}; advanced config: {len(ADVANCED_CONFIG_MECHANISMS)}; essential apps: {len(ESSENTIAL_APPS)}; file manager: {len(FILE_MANAGER_MECHANISMS)}; productivity: {len(PRODUCTIVITY_APPS)}",
           f"- Communication/social: {len(COMMUNICATION_SOCIAL)}; internet/browser: {len(INTERNET_BROWSER)}; creative: {len(CREATIVE_FIELDS)}; engineering/manufacturing: {len(ENGINEERING_MANUFACTURING)}; scientific: {len(SCIENTIFIC_DISCIPLINES)}",
           f"- Developer workstation: {len(DEVELOPER_WORKSTATION)}; terminal ecosystem: {len(TERMINAL_ECOSYSTEM)}; language support: {len(LANGUAGE_SUPPORT)}; SDLC: {len(SDLC_MECHANISMS)}",
           f"- Security layers: {len(SECURITY_LAYERS)} + {len(SECURITY_REFERENCES)} refs; privacy/permissions: {len(PRIVACY_PERMISSIONS)}; backup/resilience: {len(BACKUP_RESILIENCE)}; networking: {len(NETWORKING_ARCH)}; cross-device: {len(CROSS_DEVICE)}; virtualisation/compat: {len(VIRTUALISATION_COMPAT)}",
           f"- AI stack: {len(AI_ARCH_STACK)}; models/inference: {len(AI_MODELS_INFERENCE)}; agent mechanisms: {len(AI_AGENT_MECHANISMS)}; assistant apps: {len(AI_ASSISTANT_APPS)}; AI governance settings: {len(AI_SETTINGS_GOVERNANCE)}",
           f"- Ecosystem: e-commerce {len(ECOMMERCE_MARKETPLACE)}, e-learning {len(ELEARNING)}, employment {len(EMPLOYMENT)}, business {len(BUSINESS_ENTERPRISE)}, finance {len(FINANCIAL)}, gaming/entertainment {len(GAMING_ENTERTAINMENT)}",
           f"- Devices: Smart TV {len(SMART_TV)}, automotive {len(AUTOMOTIVE)}, wearables {len(WEARABLES)}, spatial {len(SPATIAL)}, robotics/IoT/embedded {len(ROBOTICS_IOT_EMBEDDED)}, emerging compute {len(EMERGING_COMPUTE)}",
           f"- Data/knowledge: {len(DATA_KNOWLEDGE)}; sustainability: {len(SUSTAINABILITY)}; reference comparison projects: {len(REFERENCE_COMPARISON)}; layered architecture: {len(LAYERED_ARCHITECTURE)}; deployment modes: {len(DEPLOYMENT_MODES)}",
           f"- Central management apps: {len(CENTRAL_MANAGEMENT_APPS)}; hidden requirement domains: {len(HIDDEN_REQUIREMENTS)}; required registries: {len(REQUIRED_REGISTRIES)}; completion checklist: {len(COMPLETION_CHECKLIST)}; resources: {len(RESOURCES)}", "",
           "## Communication and social reference entries", "", ", ".join(COMMUNICATION_SOCIAL), "",
           "## Proposed 20-layer target architecture", "", *[f"- {x}" for x in LAYERED_ARCHITECTURE], "",
           "## Universal deployment modes", "", ", ".join(DEPLOYMENT_MODES), "",
           "## Proposed central management applications", "", ", ".join(CENTRAL_MANAGEMENT_APPS), "",
           "## Hidden infrastructure domains", "", ", ".join(HIDDEN_REQUIREMENTS), "",
           "## Required architecture registries", "", ", ".join(REQUIRED_REGISTRIES), "",
           "## Completion criteria (12)", "", *[f"- [ ] {x}" for x in COMPLETION_CHECKLIST], "",
           "## Key limitation notes", "",
           f"- Compatibility: {COMPAT_NOTE}",
           f"- Emerging compute: {EMERGING_NOTE}", "",
           "## Explicit limitations", "",
           "- This is a consolidated reference/requirements catalogue, not a verified implementation report or exhaustive inventory of every project's configuration keys.",
           "- Reference survey includes complete OSes, desktop environments, compositors, shells, frameworks, configuration systems and experimental architectures; they are not all direct Omarchy replacements.",
           "- Historical/discontinued or experimental projects are design references, not production dependencies.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL sim, resource fabric, mesh/network sim, communication service, AI registry/protocols, hybrid memory/knowledge, governance/security tooling, IDE workspace) — not parity.",
           "- AI, quantum/ternary/heterogeneous, spatial, robotics and ecosystem sections include proposals/research and are not claims of implemented capability.",
           "- Acceptance checklist 0/12 is a template; no requirement is marked complete merely because a file, spec, interface or placeholder exists.",
           "- All 60 sections seed as L0 reference items until implemented/tested/independently verified; L0 seeding blocks release.",
           "- Existing 620/620 Aetherius ONE registry and canonical IDs are unchanged; new capabilities require deduplicated reconciliation."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

"""Game Engine OS reference baseline mapped to Aetherius OS.

Owner-supplied game engine architecture, 100 app concepts, engines, gameplay,
graphics, simulation, worlds, AI, audio/video, networking, UI/XR, cloud,
security, settings, hardware, domains, QA, advanced research and roadmap.
Reference only; no game engine, runtime or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

BENCHMARKS = _lines("""
Unreal Engine
Unity
Godot
CryEngine
O3DE
Roblox Studio
UEFN
GameMaker
Construct
GDevelop
Defold
Cocos Creator
Stride
Flax Engine
Bevy
Fyrox
MonoGame
libGDX
LÖVE
Ren'Py
RPG Maker
Babylon.js
Three.js
PlayCanvas
Phaser
Panda3D
UPBGE
NVIDIA Omniverse
NVIDIA Isaac Sim
Gazebo
CARLA
Microsoft Flight Simulator technology
Cesium
Minecraft ecosystem
Steam ecosystem
""")

ARCH_LAYERS = _lines("""
18 Applications and experiences
17 Distribution and commercial ecosystem
16 Development environment
15 Artificial intelligence
14 Online services
13 Gameplay systems
12 World and environment systems
11 Scene and entity management
10 Simulation systems
09 Media engines
08 Asset and resource management
07 Core game runtime
06 Security and isolation
05 Platform abstraction
04 System libraries and APIs
03 Operating-system kernel
02 Hardware abstraction and drivers
01 Physical hardware
""")
ARCH_NOTE = "Layered approach consistent with Godot-style scene/subsystem/driver/platform separation, extended into OS/scientific capabilities."

GE_APP_BLOCKS = [
("001-020", """
Game Engine Hub
Game Studio
2D Game Studio
3D Game Studio
World Studio
Universe Studio
Level Editor
Scene Editor
Character Studio
Avatar Studio
Creature Studio
Animation Studio
Motion Capture Studio
Facial Animation Studio
Rigging Studio
Terrain Studio
Vegetation Studio
Weather Studio
Ocean Studio
Building Studio
"""),
("021-040", """
City Studio
Vehicle Studio
Robotics Studio
Physics Laboratory
Chemistry Laboratory
Biology Laboratory
Material Studio
Shader Studio
Texture Studio
3D Modelling Studio
Sculpting Studio
Voxel Studio
Pixel Art Studio
Sprite Studio
Particle Studio
Visual Effects Studio
Audio Studio
Music Studio
Voice Studio
Cinematic Studio
"""),
("041-060", """
Virtual Production Studio
Story Studio
Dialogue Editor
Quest Designer
Gameplay Designer
AI Studio
NPC Studio
Procedural Generation Studio
Visual Scripting Studio
Game IDE
UI/UX Studio
Multiplayer Studio
Server Manager
Database Manager
Economy Designer
Inventory Designer
Skill Tree Designer
Achievement Designer
VR Studio
AR Studio
"""),
("061-080", """
MR Studio
Spatial Computing Studio
Digital Twin Studio
Simulation Studio
Education Studio
Asset Manager
Plugin Manager
Package Manager
Modding Studio
Game Debugger
Performance Profiler
Network Profiler
Memory Profiler
GPU Profiler
Testing Studio
Device Emulator
Build Manager
Deployment Manager
Cloud Gaming Manager
Collaboration Studio
"""),
("081-100", """
Version Control Manager
Game Analytics
Security Centre
Accessibility Studio
Localisation Studio
Game Marketplace
Asset Marketplace
Creator Dashboard
Game Launcher
Game Library
Community Hub
Esports Centre
Streaming Studio
Replay Studio
Documentation Centre
Learning Academy
Research Laboratory
Hardware Manager
Engine Settings
Project Settings
"""),
]
GE_APPS: list[str] = []
for _range, _block in GE_APP_BLOCKS:
    GE_APPS.extend(_lines(_block))
GE_APPS = [f"GE-APP-{idx:03d} {name}" for idx, name in enumerate(GE_APPS, 1)]
GE_APPS_NOTE = "GE-APP-001–100 are proposed inventory identifiers, not existing Aetherius registry IDs."

CORE_ENGINES = _lines("""
Core runtime
Game loop
Entity engine
Scene engine
Event engine
Task engine
Memory engine
Resource engine
Serialization engine
Reflection engine
Plugin engine
Time engine
State engine
Math engine
Compute engine
Input engine
Configuration engine
Logging engine
Recovery engine
Compatibility engine
Messaging engine
Data engine
World streaming engine
Deterministic runtime
Scripting runtime
""")

GRAPHICS_FEATURES = _lines("""
2D rendering
3D rendering
Rasterisation
Ray tracing
Path tracing
Lighting
Global illumination
Shadows
Materials
Shaders
Geometry
Textures
Reflections
Transparency
Atmosphere
Water
Post-processing
Anti-aliasing
Upscaling
Frame generation
Optimisation
Display
XR rendering
GPU computation
Rendering diagnostics
Advanced representations
""")

PHYSICS_SIM = _lines("""
Rigid body
Soft body
Collision
Constraints
Destruction
Cloth
Hair
Fluid
Gas
Granular materials
Vehicle
Aerodynamics
Hydrodynamics
Thermodynamics
Electromagnetism
Acoustics
Optics
Structural engineering
Chemistry
Biology
Orbital mechanics
Relativity
Quantum simulation
Robotics
Environmental simulation
Numerical solvers
Simulation validation
""")
PHYSICS_NOTE = "Scientific/engineering simulations must use separately validated solvers; visually realistic gameplay physics is not automatically scientifically accurate."

WORLD_SYSTEMS = _lines("""
Terrain
Geological
Planetary
Astronomical
World partition
Infinite worlds
Biomes
Vegetation
Ecosystems
Weather
Climate
Hydrology
Oceans
Day/night
Seasons
Urban generation
Interior generation
Population
Transportation
Resource distribution
Environmental persistence
Geospatial
Navigation
World history
Destructible worlds
Procedural settlements
""")

CHARACTER_ANIMATION = _lines("""
Character construction
Skeletons
Rigging
Animation
Inverse kinematics
Forward kinematics
Animation blending
Motion matching
Motion capture
Facial animation
Procedural animation
Physical animation
Locomotion
Character interaction
Retargeting
Muscle simulation
Clothing
Hair
Crowd animation
Digital humans
Creature animation
Animation compression
Animation events
Emotion systems
""")

AI_SUBSYSTEMS = _lines("""
Behaviour trees
Finite state machines
Utility AI
Goal-oriented planning
Hierarchical planning
Navigation AI
Steering AI
Tactical AI
Strategic AI
Perception
Memory
Conversational AI
Generative AI
Procedural AI
Machine learning
Reinforcement learning
Imitation learning
Multi-agent systems
Evolutionary algorithms
Difficulty adaptation
AI director
AI testing
AI debugging
AI moderation
AI development assistant
Local AI runtime
Cloud AI runtime
AI governance
World models
Synthetic populations
""")
GENESIS_INTEGRATION = _lines("""
Genesis Intelligence (Cognition/Memory/Planning/Learning)
Aetherius ONE (Agent orchestration/task management)
Agent Bridge (Authorised actions/tools/device access)
Game development agents
Autonomous NPCs
Scientific simulations
Procedural world creation
Robotics training
Testing and verification
Virtual human interfaces
Educational characters
""")
GENESIS_NOTE = "Character permissions remain separate from system-level permissions."

GAMEPLAY_SYSTEMS = _lines("""
Player management
Movement
Interaction
Combat
Health
Inventory
Crafting
Building
Destruction
Progression
Skill trees
Quests
Dialogue
Narrative
Economy
Agriculture
Survival
Transportation
Territory
Factions
Diplomacy
Governance
Social simulation
Achievements
Leaderboards
Puzzles
Turn-based systems
Real-time strategy
Time management
Save systems
Replay systems
Randomisation
Accessibility
Game modes
""")

AUDIO_FEATURES = _lines("""
Audio playback
Spatial audio
Surround sound
Audio mixing
Sound effects
Procedural audio
Dynamic music
Voice
Speech recognition
Speech synthesis
Acoustics
Audio effects
Doppler effects
Audio simulation
Accessibility
Audio profiling
MIDI
Haptic audio
Audio formats
""")

VIDEO_FEATURES = _lines("""
Cinematic timeline
Virtual cameras
Camera rigs
Cutscenes
Video playback
Video recording
Live streaming
Virtual production
Motion graphics
Cinematic rendering
Image sequences
Colour management
Media synchronisation
360-degree video
Volumetric video
Replay cameras
Screen capture
Video compression
""")

MULTIPLAYER = _lines("""
Client-server
Peer-to-peer
Listen servers
Dedicated servers
Matchmaking
Lobby management
State replication
RPC
Client prediction
Server reconciliation
Interpolation
Lag compensation
Rollback networking
Lockstep
Interest management
Network compression
Session migration
Cross-play
Cross-progression
Voice chat
Text chat
Spectator mode
Sharding
Server orchestration
Regional routing
Offline synchronisation
Network diagnostics
DDoS mitigation
Anti-cheat
Transport protocols
""")
MULTIPLAYER_NOTE = "Multiplayer architecture should be planned early; networking changes state, physics and authority design."

DEV_ENV = _lines("""
Native programming
Managed programming
Scripting
Platform languages
Web runtime
Shader programming
Visual scripting
No-code development
Domain-specific languages
IDE
Debugging
Hot reload
Live coding
API explorer
SDK manager
Compiler manager
Build automation
Dependency management
Source control
Large asset versioning
Collaboration
CI/CD
Code generation
AI coding agents
Remote development
Test frameworks
Documentation generation
Project templates
Extension development
""")

ASSET_FORMATS = _lines("""
3D models (glTF/GLB/OBJ/FBX/USD/USDZ/DAE)
Engineering models (STEP/IGES/STL/IFC/DXF)
Images (PNG/JPEG/WebP/TIFF/EXR/SVG/AVIF)
Textures (DDS/KTX2/Basis Universal)
Audio (WAV/FLAC/Ogg/Opus/MP3/AAC)
Video (MP4/WebM/MOV/codecs)
Motion capture (BVH/FBX/C3D)
Fonts (TTF/OTF/WOFF2)
Point clouds (PLY/LAS/LAZ/E57)
Volumetric data (OpenVDB/NanoVDB)
Geospatial data (GeoJSON/GeoTIFF/3D Tiles)
Scientific data (HDF5/NetCDF/VTK)
Structured data (JSON/YAML/TOML/XML/CSV)
Databases (SQLite/relational/document)
Packages (ZIP/TAR/engine-specific)
Asset metadata
Asset optimisation
Asset streaming
Asset validation
Asset deduplication
Asset history
Asset security
Asset generation
""")

UI_FEATURES = _lines("""
Window management
Layout engine
Menus
Widgets
HUD
Interface animation
Typography
Themes
Touch
Pen input
Mouse and keyboard
Controllers
Voice control
Gesture control
Eye tracking
Hand tracking
Haptics
Accessibility
Spatial UI
Multi-display
Remote interfaces
Internationalisation
""")

XR_FEATURES = _lines("""
XR abstraction
Head tracking
Hand tracking
Body tracking
Eye tracking
Spatial mapping
SLAM
Spatial anchors
Passthrough
Occlusion
Depth sensing
Foveated rendering
Room-scale interaction
Locomotion
Spatial audio
Haptic devices
Shared XR
AR image tracking
AR object tracking
Geospatial AR
Virtual desktops
Digital twins
Comfort systems
Safety boundaries
""")

CONSUMER_APPS = _lines("""
Game launcher
Game store
Game library
Game centre
Game overlay
Cloud gaming
Remote play
Game recording
Live broadcasting
Community forums
Messaging
Voice chat
Friends manager
Mod workshop
Tournament centre
Parental controls
Family sharing
Controller manager
Game optimiser
Save manager
Screenshot gallery
Achievement centre
Subscription manager
Wallet
Game accessibility centre
Offline gaming centre
Retro gaming centre
Game companion
""")

CLOUD_SERVICES = _lines("""
Identity
Authorisation
Game hosting
Cloud rendering
Cloud gaming
Database services
Object storage
CDN
Serverless functions
API gateway
Multiplayer orchestration
Container management
Auto-scaling
Distributed simulation
Cloud builds
Cloud testing
Telemetry
Analytics
Observability
Notifications
Backup
Disaster recovery
Secrets management
Billing
Edge computing
Hybrid execution
Offline-first services
""")

SECURITY_MECHANISMS = _lines("""
Application sandboxing
Process isolation
Secure boot integration
Signed packages
Signed updates
Permissions
Anti-cheat
Anti-tampering
Encryption
Secure storage
Dependency scanning
SBOM
Supply-chain security
Plugin security
Mod security
Content moderation
Child safety
Parental approval
Privacy management
Account recovery
Fraud detection
Audit logging
AI safety
Network security
Incident response
Responsible monetisation
""")

MARKETPLACE = _lines("""
Game marketplace
Asset marketplace
Plugin marketplace
Template marketplace
Mod marketplace
Creator profiles
Licensing
Entitlements
Payments
Subscriptions
In-app purchases
Revenue sharing
Donations
Crowdfunding
Refunds
Tax management
Regional pricing
Reviews
Content discovery
Copyright management
Digital ownership
Optional blockchain
Optional Nostr
Marketplace governance
""")
MARKETPLACE_NOTE = "Blockchain remains optional, not mandatory for games/assets/offline operation."

SETTINGS_GENERAL = _lines("""
Project identity
Organisation
Project paths
Startup
Runtime
Engine version
Language
Units
Coordinates
Time
Randomness
Saving
Logging
Dependencies
Feature flags
""")
SETTINGS_GRAPHICS = _lines("""
Rendering backend
Rendering pipeline
Resolution
Render scale
Display mode
Frame rate
VSync
Refresh rate
Texture quality
Shadow quality
Lighting quality
Ray tracing
Path tracing
Anti-aliasing
Upscaling
Frame generation
Geometry quality
View distance
Effects quality
HDR
Post-processing
GPU selection
GPU memory
""")
SETTINGS_PHYSICS = _lines("""
Physics backend
Gravity
Physics tick rate
Solver
Collision layers
Collision precision
Friction
Restitution
Mass
Sleeping
Substeps
Fluid resolution
Numerical precision
Determinism
Simulation speed
Scientific units
Error tolerance
Compute allocation
""")
SETTINGS_AUDIO_INPUT = _lines("""
Audio device
Master volume
Channel volume
Sample rate
Audio buffer
Spatial audio
Microphone
Voice chat
Input mapping
Sensitivity
Dead zones
Haptics
Gesture recognition
Touch layout
Accessibility controls
""")
SETTINGS_NETWORK = _lines("""
Server region
Network transport
Ports
Maximum players
Network tick rate
Bandwidth
Timeout
Matchmaking
Encryption
Server authority
Prediction
Interpolation
Rollback
Cross-play
Voice and text
Moderation
Offline mode
""")
SETTINGS_AI = _lines("""
Model provider
Model selection
Compute device
Memory
Inference
AI budget
Agent permissions
NPC intelligence
NPC memory
Agent concurrency
AI update rate
Training
Privacy
Content safety
Human approval
Audit
Fallback
""")
SETTINGS_OTHER = _lines("""
Animation
Asset imports
World streaming
Storage
Build
Publishing
Signing
Security
Plugins
Developer tools
Collaboration
Accessibility
Parental controls
Privacy
Power
Cloud
XR
Marketplace
Backup
Experimental
Recovery
Updates
""")
SETTINGS_CATEGORIES = _lines("""
General and project
Graphics
Physics and simulation
Audio and input
Network and multiplayer
AI
Remaining categories
""")

CROSS_DEVICE = _lines("""
Game runtime | Full | Full* | Full* | Supported subset
2D game editor | Full | Full | Adaptive | Adaptive
3D game editor | Full | Adaptive | Adaptive | Adaptive
Visual scripting | Full | Full | Adaptive | Full
Code editor | Full | Full | Adaptive | Full
Asset editing | Full | Full | Adaptive | Adaptive
Scientific simulation | Full | Hybrid | Hybrid | Hybrid
Advanced rendering | Full* | Adaptive | Adaptive | Hybrid
Multiplayer | Full | Full | Full | Full
AI agents | Full | Hybrid | Hybrid | Hybrid
Local AI | Hardware-dependent | Hardware-dependent | Hardware-dependent | Limited
Native compilation | Full* | Restricted | Restricted | Remote
Cloud compilation | Full | Full | Full | Full
Debugging | Full | Adaptive | Adaptive | Hybrid
Game marketplace | Full | Full | Full | Full
Cloud gaming | Full | Full | Full | Full
Offline development | Full | Supported | Supported | Limited
Remote development | Full | Full | Full | Full
AR development | Supported | Supported | Supported | Limited
VR development | Supported | Companion | Companion | WebXR
""")
CROSS_DEVICE_NOTE = "*Subject to hardware, OS permissions, platform SDKs and distribution restrictions."
TARGET_PLATFORMS = _lines("""
Windows
macOS
Linux
BSD
Android
iOS
iPadOS
HarmonyOS
ChromeOS
SteamOS
Aetherius OS
Consoles
Smart TVs
Smartwatches
Smart glasses
VR headsets
Automotive systems
Virtual machines
Containers
Cloud servers
Embedded systems
Robotics hardware
""")

HARDWARE = _lines("""
CPU
GPU
NPU
TPU
FPGA
RAM
VRAM
SSD
Network adapters
Displays
Touchscreens
Digital pens
Gamepads
Steering wheels
Flight controllers
Cameras
Microphones
LiDAR
IMU
GPS
Eye trackers
Motion capture suits
Haptic suits
Brain-computer interfaces
Robotics controllers
Quantum hardware
Ternary hardware
""")

DOMAINS = _lines("""
Action
Adventure
RPG
Strategy
Simulation
Sandbox
Survival
Racing
Aviation
Maritime
Sports
Puzzle
Education
Social
MMO
Rhythm
Board games
Fitness
Accessibility
Engineering
Architecture
Medicine
Robotics
Research
History
Archaeology
Astronomy
Environment
Film
Manufacturing
Logistics
Emergency planning
Agriculture
E-commerce
Employment
""")

QA_MECHANISMS = _lines("""
Unit testing
Integration testing
Functional testing
Regression testing
Rendering testing
Physics testing
Scientific validation
Multiplayer testing
Latency testing
Load testing
Stress testing
Memory testing
GPU testing
Device testing
Browser testing
Accessibility testing
Security testing
Fuzz testing
AI testing
Determinism testing
Save compatibility
Update testing
Battery testing
Thermal testing
Crash testing
Long-duration testing
Licence testing
Independent verification
""")

ADVANCED_TECH = _lines("""
Neural rendering
Gaussian splatting
Neural radiance fields
Neural materials
Differentiable rendering
Differentiable physics
AI world models
Autonomous NPC societies
Persistent digital organisms
Artificial life
Self-generating worlds
Generative gameplay
Real-time digital twins
Synthetic training data
Planetary-scale worlds
Distributed physics
Edge rendering
Neural animation
AI-assisted motion capture
Volumetric telepresence
Holographic displays
Brain-computer interaction
Quantum optimisation
Ternary computation
Neuromorphic computing
Molecular simulation
Computational biology
Quantum simulation
Decentralised multiplayer
Portable virtual assets
Self-healing runtime
Autonomous development
Energy-aware rendering
Carbon-aware scheduling
Reproducible virtual experiments
Reality synchronisation
Multiscale simulation
Hybrid symbolic-neural AI
""")

TECH_STACK = _lines("""
C++/Rust core engine
Lua/Python/C#/JavaScript scripting
WebAssembly/WebGPU web execution
Vulkan/Metal/Direct3D/OpenGL graphics APIs
wgpu/bgfx/Filament rendering libraries
EnTT/Flecs/Bevy ECS entity systems
Jolt/Bullet/Rapier/PhysX physics
MuJoCo/Gazebo/ROS 2 robotics simulation
NumPy/SciPy/PETSc/OpenFOAM scientific computing
CUDA/HIP/OpenCL/SYCL GPU computing
ONNX Runtime/llama.cpp/TensorFlow Lite/LiteRT AI inference
PyTorch/JAX/TensorFlow machine learning
OpenAL/miniaudio/PortAudio audio
FFmpeg/GStreamer video
OpenUSD/glTF scene interchange
MaterialX material interchange
OpenXR/WebXR XR
GDAL/PROJ/Cesium geospatial
QUIC/WebRTC/ENet networking
SQLite local database
PostgreSQL backend database
Redis/Valkey caching
S3-compatible object storage
gRPC/NATS distributed services
Containers/Kubernetes/WebAssembly runtimes infrastructure
OpenTelemetry/Prometheus monitoring
Git/Git LFS version control
CMake/Cargo/Ninja build systems
TLS/signed packages/capability-based access security
Nostr decentralised social
IPFS optional decentralised storage
Genesis/Aetherius ONE/Agent Bridge AI orchestration
""")

INTEGRATION_ENGINES = _lines("""
Aetherius OS
Genesis
Aetherius ONE
Agent Bridge
Graphics Engine
Video Engine
Audio Engine
Game Engine
Physics Engine
Simulation Engine
Robotics Engine
Scientific Engine
Spatial Engine
Networking
Blockchain
Nostr
Security
Database Engine
Compute Engine
Shared system services (Identity/Storage/Permissions/Scheduling/Hardware/APIs)
""")
INTEGRATION_NOTE = "Game engine should consume shared graphics/audio/video/physics services through stable interfaces rather than duplicate OS engines."

PHASES = _lines("""
Phase 0 Architecture, requirements, licensing and dependency research
Phase 1 Core runtime and platform abstraction
Phase 2 Scene management, ECS and resource management
Phase 3 Shared 2D and 3D rendering
Phase 4 Input, audio and physics integration
Phase 5 Development editor and visual scripting
Phase 6 Animation, assets and world construction
Phase 7 Gameplay systems and scripting
Phase 8 Desktop, tablet, mobile and browser runtimes
Phase 9 Multiplayer and backend services
Phase 10 Genesis and Aetherius ONE integration
Phase 11 Procedural worlds and autonomous NPCs
Phase 12 Marketplace, launcher and creator ecosystem
Phase 13 XR and spatial computing
Phase 14 Scientific and engineering simulation
Phase 15 Digital twins and robotics
Phase 16 Distributed and cloud execution
Phase 17 Experimental quantum, ternary and neuromorphic adapters
Phase 18 Independent verification, optimisation and production qualification
Phase 19 Continuous research, development and improvement
""")

RESOURCES = _lines("""
Unreal Engine features
Unreal Engine systems/workflows comparison
Unreal Engine physics architecture
Godot engine architecture
Godot engine capabilities
Unity documentation
O3DE documentation
Bevy engine
Khronos graphics/compute standards
OpenUSD scene interoperability
OpenXR standards
ROS robotics documentation
NVIDIA Omniverse documentation
""")

SUMMARY = _lines("""
Proposed native applications and studios: 100
Architectural layers: 18
Implementation phases: 20
Potential granular requirements when decomposed: 1,000+ (estimate)
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("GENG-01", "Game engines and ecosystems to benchmark", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GENG-02", "Game engine architecture from kernel upwards", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GENG-03", "Native applications and development studios (GE-APP-001–100)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-04", "Core engines and mechanisms", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-05", "Graphics and rendering engine", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-06", "Physics and scientific simulation engine", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-07", "World and environment engine", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-08", "Character and animation engine", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-09", "Artificial intelligence engine and Genesis integration", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("GENG-10", "Gameplay mechanics and systems", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-11", "Audio engine", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-12", "Video and cinematic engine", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-13", "Multiplayer and networking engine", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("GENG-14", "Game development and programming environment", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("GENG-15", "Asset management and supported formats", "data_and_storage", "DATA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-16", "User interface and interaction engine", "ui_ux", "UI", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-17", "Virtual reality, augmented reality and spatial computing", "ui_ux", "UI", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-18", "Gaming OS consumer applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-19", "Cloud infrastructure and backend services", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-20", "Security, privacy and governance", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("GENG-21", "Marketplace, creator economy and commercial systems", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-22", "Complete settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-23", "Desktop, tablet, mobile and cross-device support", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GENG-24", "Hardware and driver integration", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-25", "Game genres and application domains", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GENG-26", "Testing, verification and quality assurance", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-27", "Advanced technologies and often-missed capabilities", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-28", "Recommended underlying technology stacks", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("GENG-29", "Integration with the wider Aetherius OS", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-30", "Proposed implementation phases", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("GENG-31", "Official technical reference resources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("GENG-32", "Overall architectural scope", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 32 or len(set(ids)) != 32:
        problems.append("expected 32 unique Game Engine sections")
    if len(GE_APPS) != 100:
        problems.append(f"expected 100 GE-APP entries, got {len(GE_APPS)}")
    elif not GE_APPS[0].startswith("GE-APP-001 ") or not GE_APPS[-1].startswith("GE-APP-100 "):
        problems.append("GE-APP IDs must span 001–100")
    if len(ARCH_LAYERS) != 18:
        problems.append(f"expected 18 architecture layers, got {len(ARCH_LAYERS)}")
    if len(PHASES) != 20:
        problems.append(f"expected 20 phases, got {len(PHASES)}")
    if len(BENCHMARKS) != 35:
        problems.append(f"expected 35 benchmark ecosystems, got {len(BENCHMARKS)}")
    if len(RESOURCES) != 13:
        problems.append(f"expected 13 resources, got {len(RESOURCES)}")
    if len(SETTINGS_CATEGORIES) != 7:
        problems.append("expected 7 settings groups")
    if len(TARGET_PLATFORMS) != 22:
        problems.append(f"expected 22 target platforms, got {len(TARGET_PLATFORMS)}")
    for name, coll in [("benchmarks", BENCHMARKS), ("architecture layers", ARCH_LAYERS),
                       ("GE apps", GE_APPS), ("core engines", CORE_ENGINES), ("graphics", GRAPHICS_FEATURES),
                       ("physics/sim", PHYSICS_SIM), ("world systems", WORLD_SYSTEMS),
                       ("character animation", CHARACTER_ANIMATION), ("AI subsystems", AI_SUBSYSTEMS),
                       ("Genesis integration", GENESIS_INTEGRATION), ("gameplay", GAMEPLAY_SYSTEMS),
                       ("audio", AUDIO_FEATURES), ("video", VIDEO_FEATURES), ("multiplayer", MULTIPLAYER),
                       ("dev env", DEV_ENV), ("asset formats", ASSET_FORMATS), ("UI features", UI_FEATURES),
                       ("XR features", XR_FEATURES), ("consumer apps", CONSUMER_APPS), ("cloud services", CLOUD_SERVICES),
                       ("security", SECURITY_MECHANISMS), ("marketplace", MARKETPLACE),
                       ("settings general", SETTINGS_GENERAL), ("settings graphics", SETTINGS_GRAPHICS),
                       ("settings physics", SETTINGS_PHYSICS), ("settings audio/input", SETTINGS_AUDIO_INPUT),
                       ("settings network", SETTINGS_NETWORK), ("settings AI", SETTINGS_AI),
                       ("settings other", SETTINGS_OTHER), ("settings categories", SETTINGS_CATEGORIES),
                       ("cross-device", CROSS_DEVICE), ("target platforms", TARGET_PLATFORMS), ("hardware", HARDWARE),
                       ("domains", DOMAINS), ("QA mechanisms", QA_MECHANISMS), ("advanced tech", ADVANCED_TECH),
                       ("tech stack", TECH_STACK), ("integration engines", INTEGRATION_ENGINES),
                       ("phases", PHASES), ("resources", RESOURCES), ("summary", SUMMARY)]:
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
    return {"sections": len(SECTIONS), "benchmarks": len(BENCHMARKS), "arch_layers": len(ARCH_LAYERS),
            "ge_apps": len(GE_APPS), "ge_app_blocks": len(GE_APP_BLOCKS), "core_engines": len(CORE_ENGINES),
            "graphics_features": len(GRAPHICS_FEATURES), "physics_sim": len(PHYSICS_SIM),
            "world_systems": len(WORLD_SYSTEMS), "character_animation": len(CHARACTER_ANIMATION),
            "ai_subsystems": len(AI_SUBSYSTEMS), "genesis_integration": len(GENESIS_INTEGRATION),
            "gameplay_systems": len(GAMEPLAY_SYSTEMS), "audio_features": len(AUDIO_FEATURES),
            "video_features": len(VIDEO_FEATURES), "multiplayer": len(MULTIPLAYER),
            "dev_env": len(DEV_ENV), "asset_formats": len(ASSET_FORMATS), "ui_features": len(UI_FEATURES),
            "xr_features": len(XR_FEATURES), "consumer_apps": len(CONSUMER_APPS),
            "cloud_services": len(CLOUD_SERVICES), "security_mechanisms": len(SECURITY_MECHANISMS),
            "marketplace": len(MARKETPLACE), "settings_general": len(SETTINGS_GENERAL),
            "settings_graphics": len(SETTINGS_GRAPHICS), "settings_physics": len(SETTINGS_PHYSICS),
            "settings_audio_input": len(SETTINGS_AUDIO_INPUT), "settings_network": len(SETTINGS_NETWORK),
            "settings_ai": len(SETTINGS_AI), "settings_other": len(SETTINGS_OTHER),
            "settings_categories": len(SETTINGS_CATEGORIES), "cross_device": len(CROSS_DEVICE),
            "target_platforms": len(TARGET_PLATFORMS), "hardware": len(HARDWARE), "domains": len(DOMAINS),
            "qa_mechanisms": len(QA_MECHANISMS), "advanced_tech": len(ADVANCED_TECH),
            "tech_stack": len(TECH_STACK), "integration_engines": len(INTEGRATION_ENGINES),
            "phases": len(PHASES), "resources": len(RESOURCES), "summary": len(SUMMARY), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not a game engine, runtime or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Game Engine OS reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied game engine ecosystem inventory mapped to Aetherius architecture. **No game engine, runtime, performance or implementation completion claim is made.**", "",
          f"Sections: {v['sections']} · Benchmark ecosystems: {v['benchmarks']} · Architecture layers: {v['arch_layers']} · GE-APP concepts: {v['ge_apps']} · Core engines: {v['core_engines']} · Settings groups: {v['settings_categories']} · Phases: {v['phases']}", "",
          "## Section crosswalk", "", "| Ref ID | Game Engine inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Benchmark ecosystems: {len(BENCHMARKS)}; architecture layers: {len(ARCH_LAYERS)}; GE-APP entries: {len(GE_APPS)}; core engines: {len(CORE_ENGINES)}",
           f"- Graphics categories: {len(GRAPHICS_FEATURES)}; physics/simulation categories: {len(PHYSICS_SIM)}; world systems: {len(WORLD_SYSTEMS)}; character/animation: {len(CHARACTER_ANIMATION)}",
           f"- AI subsystems: {len(AI_SUBSYSTEMS)}; Genesis integration entries: {len(GENESIS_INTEGRATION)}; gameplay systems: {len(GAMEPLAY_SYSTEMS)}; audio: {len(AUDIO_FEATURES)}; video: {len(VIDEO_FEATURES)}",
           f"- Multiplayer mechanisms: {len(MULTIPLAYER)}; development mechanisms: {len(DEV_ENV)}; asset categories: {len(ASSET_FORMATS)}; UI features: {len(UI_FEATURES)}; XR features: {len(XR_FEATURES)}",
           f"- Consumer apps: {len(CONSUMER_APPS)}; cloud services: {len(CLOUD_SERVICES)}; security mechanisms: {len(SECURITY_MECHANISMS)}; marketplace systems: {len(MARKETPLACE)}",
           f"- Settings groups: {len(SETTINGS_CATEGORIES)}; options: general {len(SETTINGS_GENERAL)}, graphics {len(SETTINGS_GRAPHICS)}, physics {len(SETTINGS_PHYSICS)}, audio/input {len(SETTINGS_AUDIO_INPUT)}, network {len(SETTINGS_NETWORK)}, AI {len(SETTINGS_AI)}, other categories {len(SETTINGS_OTHER)}",
           f"- Cross-device rows: {len(CROSS_DEVICE)}; target platforms: {len(TARGET_PLATFORMS)}; hardware categories: {len(HARDWARE)}; domains/genres: {len(DOMAINS)}; QA mechanisms: {len(QA_MECHANISMS)}",
           f"- Advanced/research technologies: {len(ADVANCED_TECH)}; tech-stack candidates: {len(TECH_STACK)}; integration engines: {len(INTEGRATION_ENGINES)}; phases: {len(PHASES)}; resources: {len(RESOURCES)}; summary metrics: {len(SUMMARY)}", "",
           "## Key limitation notes", "",
           f"- Architecture: {ARCH_NOTE}", f"- GE apps: {GE_APPS_NOTE}", f"- Physics: {PHYSICS_NOTE}",
           f"- Genesis: {GENESIS_NOTE}", f"- Multiplayer: {MULTIPLAYER_NOTE}", f"- Marketplace: {MARKETPLACE_NOTE}",
           f"- Cross-device: {CROSS_DEVICE_NOTE}", f"- Integration: {INTEGRATION_NOTE}", "",
           "## Proposed GE-APP-001–100 app/studio catalogue", "", *[f"- {x}" for x in GE_APPS], "",
           "## Architecture layers", "", *[f"- {x}" for x in ARCH_LAYERS], "",
           "## Core engines", "", ", ".join(CORE_ENGINES), "",
           "## Genesis integration", "", *[f"- {x}" for x in GENESIS_INTEGRATION], "",
           "## Cross-device capability targets", "", *[f"- {x}" for x in CROSS_DEVICE], "",
           "## Target platforms", "", ", ".join(TARGET_PLATFORMS), "",
           "## Advanced/experimental technologies", "", ", ".join(ADVANCED_TECH), "",
           "## Candidate technology stack", "", *[f"- {x}" for x in TECH_STACK], "",
           "## Integration with Aetherius OS", "", *[f"- {x}" for x in INTEGRATION_ENGINES], "",
           "## Proposed implementation phases", "", *[f"- {x}" for x in PHASES], "",
           "## Official technical resources", "", ", ".join(RESOURCES), "",
           "## Explicit limitations", "",
           "- Game engine is not itself a complete OS; this is a proposed shared runtime/development/simulation subsystem inventory.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, communication sim, governance/security tooling) — not rendering/physics/networking/engine parity.",
           "- GE-APP-001–100 are proposed inventory identifiers/app concepts, not implemented apps or existing registry IDs.",
           "- Scientific/engineering simulations require independently validated solvers; gameplay physics is not scientific accuracy.",
           "- Blockchain/Nostr are optional marketplace features, not mandatory dependencies for games/assets/offline operation.",
           "- Multiplayer architecture/authority must be planned early; AI/NPC permissions remain separate from system-level permissions.",
           "- Experimental quantum/ternary/neuromorphic/differentiable technologies are research; no performance claims.",
           "- All 32 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 canonical registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

"""Autodesk design/engineering/manufacturing ecosystem reference baseline.

Owner-supplied Autodesk application, mechanism, API, settings, infrastructure
and extension inventory. Reference only; no Autodesk parity or implementation
claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

CORE_ARCHITECTURE = _lines("""
Autodesk Forma | Architecture, infrastructure, construction and building operations
Autodesk Fusion | Product engineering, electronics and manufacturing
Autodesk Flow | Media, animation and entertainment
Autodesk Platform Services (APS) | APIs, integrations and shared cloud services
Autodesk AI | Intelligent design and workflow assistance
Autodesk Account | Identity, subscriptions and administration
Autodesk App Store | Extensions and third-party applications
Autodesk Research | Experimental and emerging technologies
""")

CAD_APPS = _lines("""
AutoCAD
AutoCAD LT
AutoCAD for Mac
AutoCAD LT for Mac
AutoCAD Web
AutoCAD Mobile
AutoCAD Architecture
AutoCAD Mechanical
AutoCAD Electrical
AutoCAD MEP
AutoCAD Map 3D
AutoCAD Plant 3D
AutoCAD Raster Design
AutoCAD OEM
Autodesk Inventor
Autodesk Fusion
Alias
Alias Concept
Alias Surface
Alias AutoStudio
PowerShape
FormIt
DWG TrueView
Design Review
Autodesk Viewer
""")

MECHANICAL_APPS = _lines("""
Inventor Professional
Inventor CAM
Inventor Nastran
Inventor Nesting
Inventor Tolerance Analysis
Factory Design Utilities
Fusion for Design
Fusion Design Extension
Fusion for Manufacturing
Fusion Manufacturing Extension
Fusion Simulation Extension
Fusion Contributor
Fusion Manage
Fusion Operations
Fusion Machine Connect
Informed Design for Inventor
Configurator 360
""")

ARCH_BIM_APPS = _lines("""
Autodesk Revit
Revit LT
AutoCAD Revit LT Suite
Civil 3D
InfraWorks
Advance Steel
Robot Structural Analysis Professional
Navisworks Manage
Navisworks Simulate
Navisworks Freedom
Fabrication CADmep
Fabrication CAMduct
Fabrication ESTmep
Autodesk Insight
Informed Design for Revit
Autodesk ReCap Pro
Autodesk ReCap Photo
Assemble
Forma Site Design
Forma Building Design
Forma for Buildings
Forma for Model Management
Dynamo
""")

CONSTRUCTION_APPS = _lines("""
Autodesk Construction Cloud
Forma Build
Forma Build Essentials
Forma Data Management
Forma Design Collaboration
Forma Takeoff
Forma Estimate
Forma Construction Connect
Forma for Construction
Forma for Preconstruction
Forma for Construction Operations
BuildingConnected
BuildingConnected Pro
Bid Board Pro
TradeTapp
BIM 360 Docs
BIM 360 Field
BIM 360 Glue
BIM 360 Design
BIM 360 Plan
BIM 360 Ops
PlanGrid
Pype
""")

MANUFACTURING_APPS = _lines("""
Fusion CAM
PowerMill
PowerInspect
PowerShape
FeatureCAM
CAMplete TruePath
CAMplete TurnMill
Netfabb
Fusion additive manufacturing tools
Inventor Nesting
Fusion Operations
Fusion Machine Connect
FlexSim
Factory Design Utilities
MaintainX
""")

ELECTRONICS_APPS = _lines("""
Autodesk EAGLE
Fusion Electronics
Fusion PCB Editor
Fusion Schematic Editor
Fusion Electronics Library
Fusion SPICE simulation
AutoCAD Electrical
Inventor Cable and Harness
Inventor electromechanical workflows
Tinkercad Circuits
Tinkercad Arduino simulation
""")

SIMULATION_APPS = _lines("""
Autodesk CFD
Inventor Nastran
Fusion Simulation
Moldflow Adviser
Moldflow Insight
Moldflow Synergy
Helius Composite
Helius PFA
Robot Structural Analysis
Autodesk Insight
FlexSim
Netfabb simulation capabilities
Fusion generative design
""")

WATER_ENV_APPS = _lines("""
InfoWorks ICM
ICMLive
InfoWorks WS Pro
InfoWater Pro
InfoDrainage
InfoAsset Manager
Info360 Asset
Info360 Insight
Info360 Plant
IWlive Pro
Civil 3D
InfraWorks
Forma environmental analysis
""")

ANIMATION_APPS = _lines("""
Autodesk Maya
Maya Creative
Maya LT
Autodesk 3ds Max
MotionBuilder
Mudbox
Arnold
Bifrost for Maya
Golaem
Flame
Flame Assist
Flare
Lustre
Flow Production Tracking
Flow Capture
Flow Studio
Character Generator
FBX
FBX Review
Autodesk Rendering
Flow Graph Engine
""")

DIGITAL_TWIN_APPS = _lines("""
Autodesk Tandem
Tandem Free
Tandem Connect
Tandem Connect Free
Autodesk ReCap
Forma operations services
Info360 Asset
MaintainX
Autodesk Platform Services Viewer
""")

EDUCATION_MAKER = _lines("""
Tinkercad
Tinkercad Circuits
Tinkercad Codeblocks
Instructables
Autodesk Education
Autodesk University
Autodesk Learning
Autodesk Community
Autodesk Certification
Autodesk Design Academy
SketchBook
""")

SYSTEM_UTILITIES = _lines("""
Autodesk Access
Autodesk Desktop App
Autodesk Desktop Connector
Autodesk Account
Autodesk Identity
Autodesk Licensing Service
Autodesk Single Sign-On
Autodesk Genuine Service
Autodesk Customer Error Reporting
Autodesk Drive
Autodesk Vault Basic
Autodesk Vault Professional
Autodesk Vault Office
Autodesk Vault Gateway
Autodesk Vault Mobile
Autodesk App Store
Autodesk Network License Manager
Autodesk deployment tools
Autodesk Health Dashboard
Autodesk Flex
""")

PLATFORM_SUPPORT = _lines("""
Windows
macOS
Linux
iPadOS
iOS
Android
ChromeOS
Web browsers
Virtual machines
Cloud workstations
XR devices
Industrial computers
""")

MOBILE_APPS = _lines("""
AutoCAD Mobile
Fusion mobile
Autodesk construction mobile app
BIM 360 Field
BIM 360 Glue
BIM 360 mobile
PlanGrid Build
Vault Mobile
FormIt for iPad
FBX Review
ReCap mobile technologies
Instructables
Tinkercad
Flow Capture
Fusion Operations
Autodesk Viewer
""")

MOBILE_MECHANISMS = _lines("""
Touch input
Stylus input
Camera
Location
Sensors
Offline mode
Synchronisation
Notifications
Authentication
Field inspection
Document access
Collaboration
File integration
Model interaction
Remote computing
""")

GEOMETRY_MECHANISMS = _lines("""
Geometric modelling kernel
Autodesk Shape Manager
Boundary representation (B-rep)
Constructive solid geometry
NURBS
T-splines
Subdivision surfaces
Polygon meshes
Parametric modelling
Direct modelling
Procedural modelling
History-based modelling
Constraint solver
Topology management
Tessellation
Geometry healing
Mesh reconstruction
Boolean operations
Coordinate systems
Transformation matrices
Numerical precision
Spatial indexing
Collision detection
Curve interpolation
Surface continuity
""")

DRAFTING_2D = _lines("""
Drawing primitives
Editing
Transformation
Layers
Blocks
Constraints
Annotation
Dimensions
Hatching
References
Layouts
Drawing standards
Measurement
Printing
Automation
""")

MODELLING_3D = _lines("""
Solid creation
Solid modification
Surface modelling
Mesh modelling
Freeform modelling
Sheet metal
Assembly modelling
Mechanical motion
Pattern generation
Thread generation
Hole generation
Fasteners
Weldments
Frame design
Pipe and tube routing
Cable routing
Configurations
Generative design
Reverse engineering
Technical documentation
""")

PHYSICS_SIM_FIELDS = _lines("""
Structural mechanics
Static analysis
Dynamic analysis
Modal analysis
Buckling
Nonlinear analysis
Thermal analysis
Fluid dynamics
Aerodynamics
Conjugate heat transfer
Mechanical contact
Fatigue
Impact
Composite analysis
Injection moulding
Manufacturing simulation
Additive manufacturing
Electronic simulation
Hydraulic modelling
Environmental modelling
Discrete-event simulation
Optimisation
""")
SIM_INFRA = _lines("""
Preprocessor
Material database
Meshing engine
Boundary condition manager
Solver
Convergence monitor
Compute scheduler
Postprocessor
Reporting engine
Validation tools
Parameter studies
""")

CAM_MECHANISMS = _lines("""
CNC milling
CNC turning
Turn-mill
Toolpath generation
Tool libraries
Machine libraries
Post-processing
G-code generation
Stock simulation
Collision verification
Workholding
Probing
Cutting parameters
Nesting
Laser and plasma workflows
Additive manufacturing
Metal additive
Hybrid manufacturing
Inspection
Quality assurance
MES
Scheduling
Traceability
Machine monitoring
""")

ELECTRONICS_MECHANISMS = _lines("""
Schematic design
PCB layout
Routing
Autorouting
Design rule checks
Electrical rule checks
Component libraries
SPICE
Multilayer boards
Differential pairs
Copper pours
Mechanical integration
Bill of materials
Manufacturing output
Cable harnesses
Microcontrollers
""")

BIM_MECHANISMS = _lines("""
BIM objects
Building families
Architectural modelling
Structural modelling
MEP modelling
Site modelling
Civil design
Geospatial references
Clash detection
Quantity takeoff
Cost estimation
4D BIM
5D BIM
Energy analysis
Carbon analysis
Asset information
Construction sequencing
RFIs
Submittals
Site inspections
Defect management
Document control
Contractor management
Progress tracking
Handover
Facilities integration
""")

VFX_MECHANISMS = _lines("""
Polygon modelling
Digital sculpting
Rigging
Skinning
Keyframe animation
Motion capture
Inverse kinematics
Forward kinematics
Facial animation
Character simulation
Crowd simulation
Particle systems
Fluid simulation
Cloth simulation
Hair and fur
Rigid bodies
Soft bodies
Procedural effects
UV mapping
Texturing
Shading
Lighting
Ray tracing
Rendering
Compositing
Colour grading
Virtual production
Asset management
Render farms
Scene interchange
""")

REALITY_SPATIAL = _lines("""
Photogrammetry
LiDAR processing
Point cloud processing
Scan registration
Coordinate registration
Point cloud classification
Noise removal
Mesh reconstruction
Orthophoto generation
Texture reconstruction
Scan-to-BIM
Scan-to-CAD
Drone imagery processing
Spatial measurements
Digital terrain models
Digital twins
AR integration
VR integration
Spatial annotations
""")

AI_AUTOMATION = _lines("""
Generative design
Topology optimisation
Constraint-based optimisation
Drawing recognition
Smart Blocks
Markup assistance
Intelligent object placement
Automated toolpaths
Automated design documentation
Predictive construction analytics
Building performance analysis
AI-assisted visual effects
Motion capture assistance
Intelligent production scheduling
Automated classification
Natural-language assistance
Automated reporting
Design exploration
Cloud AI processing
""")

SETTINGS_GENERAL = _lines("""
User profile
Language
Regional settings
Units
Precision
Theme
Accessibility
Workspace
Ribbon
Keyboard
Mouse
Stylus
Notifications
Default templates
Startup behaviour
File locations
Autosave
Backup
Update settings
Telemetry
Help
Experimental features
""")
SETTINGS_CAD = _lines("""
Drawing units
Angular units
Coordinate systems
Grid
Snap
Constraints
Ortho mode
Polar tracking
Layers
Line styles
Dimension styles
Text styles
Materials
Object properties
Selection
Geometry tolerance
Mesh settings
Surface settings
Assembly settings
Component libraries
Drawing standards
Import/export
Plotting
""")
SETTINGS_GRAPHICS = _lines("""
GPU acceleration
Graphics API
Display resolution
Anti-aliasing
Visual styles
Texture quality
Lighting
Shadows
Ambient occlusion
Reflections
Transparency
Viewport performance
Camera
Field of view
Render engine
Render resolution
Sampling
Denoising
Colour management
Render output
Distributed rendering
""")
SETTINGS_SIMULATION = _lines("""
Solver
Analysis type
Mesh
Materials
Boundary conditions
Loads
Contact
Time stepping
Convergence
Iterations
Accuracy
Parallel processing
Compute location
Results storage
Visualisation
Reporting
Parameter sweeps
""")
SETTINGS_MANUFACTURING = _lines("""
Machine profiles
Tool libraries
Work coordinate systems
Stock
Fixtures
Feed rates
Spindle speed
Cutting depth
Tool compensation
Coolant
Post-processors
NC programs
Collision checking
Printer profiles
Build orientation
Layer height
Support generation
Material profiles
Inspection
Production schedules
""")
SETTINGS_BIM = _lines("""
Project location
Survey points
Levels
Grids
Project phases
Design options
Worksets
Families
Shared parameters
View templates
Discipline
Building codes
Clash rules
Issue categories
Approval workflows
Cost codes
Schedule settings
Document naming
Revision management
Permissions
Handover settings
""")
SETTINGS_CLOUD = _lines("""
Cloud account
Organisations
Projects
Cloud storage
Synchronisation
Offline cache
Conflict handling
Version control
Sharing
Regional hosting
Compute resources
Render jobs
API usage
Webhooks
Integration credentials
Retention
Backup
Service status
""")
SECURITY_ENTERPRISE = _lines("""
Identity management
Single sign-on
Multi-factor authentication
OAuth 2.0
Role-based permissions
Organisation management
User provisioning
Project permissions
Folder permissions
Licence assignment
Encryption in transit
Encryption at rest
Audit logging
Session management
API scopes
Credential management
Secure updates
Data residency
Privacy management
Account recovery
Error reporting
Incident management
Enterprise deployment
Network configuration
""")

APS_APIS = _lines("""
Authentication API
Data Management API
Object Storage Service
Model Derivative API
Viewer SDK
Automation API
AutoCAD Automation
Revit Automation
Inventor Automation
Fusion Automation
3ds Max Automation
Reality Capture API
Webhooks API
AEC Data Model API
Manufacturing Data Model API
Data Exchange API
Forma APIs
BIM 360 APIs
BuildingConnected API
Data Visualization extensions
Flow Graph Engine API
""")

DESKTOP_SDKS = _lines("""
ObjectARX
AutoLISP
Visual LISP
AutoCAD .NET API
AutoCAD ActiveX
RealDWG SDK
AutoCAD OEM SDK
Revit .NET API
Dynamo
Dynamo Zero-Touch
Inventor API
Inventor iLogic
Fusion API
Maya Python API
Maya C++ API
MEL
3ds Max SDK
MAXScript
3ds Max Python
Arnold SDK
FBX SDK
Vault SDK
Bifrost SDK and graph tools
Civil 3D APIs
Navisworks API
""")

LANGUAGES_INTEGRATION = _lines("""
C
C++
C#
Python
JavaScript
TypeScript
AutoLISP
MEL
MAXScript
Visual Basic
HTML/CSS
REST
GraphQL
JSON
XML
OAuth
Webhooks
Visual programming
Shader languages
""")

PLUGIN_ARCHITECTURE = _lines("""
Plugin manager
Extension loader
Application marketplace
Developer registration
SDK documentation
API credentials
Custom commands
Custom toolbars
Custom panels
Script libraries
Visual programming nodes
Geometry extensions
Material libraries
Rendering plugins
Simulation extensions
File translators
Enterprise connectors
Licensing integration
Version compatibility
""")

FILE_FORMATS = _lines("""
DWG/DXF/DWT/DWS
IPT/IAM/IDW/IPN
F3D/F3Z
RVT/RFA/RTE/IFC
NWD/NWC/NWF
STEP/STP/IGES/IGS/SAT
Parasolid/JT/third-party CAD formats
STL/3MF/OBJ
FBX/MA/MAX/Alembic
USD/USDA/USDC/USDZ
RCP/RCS/E57/LAS/PTS/PTX
SHP/GeoTIFF/KML/KMZ
LandXML
BRD/SCH/Gerber/Excellon
NC/TAP/G-code
PDF/DWF/DWFx
PNG/JPEG/TIFF/BMP/EXR
CSV/XML/JSON
SVF/SVF2
BCF
""")

PRODUCT_DATA = _lines("""
PDM
PLM
BOM
EBOM
MBOM
File versioning
Change requests
Engineering change orders
Revision control
Check-in/check-out
Dependency tracking
Product configurations
Classification
Metadata indexing
Approval workflows
Release management
Supplier collaboration
ERP integration
MES integration
Digital thread
Digital twin
Asset lifecycle
""")

CLOUD_DISTRIBUTED = _lines("""
Cloud storage
Distributed processing
Cloud rendering
Cloud simulation
Job scheduling
Compute queues
API gateways
Event-driven processing
File translation
Model streaming
Content delivery
Collaboration services
Identity services
Usage metering
Subscription management
Service monitoring
Backup and recovery
Data synchronisation
Remote automation
Enterprise integration
""")

HARDWARE_INTEGRATION = _lines("""
CPUs
GPUs
Multi-core processors
Engineering workstations
Cloud compute servers
Touchscreens
Digital styluses
3D navigation controllers
CNC machines
Industrial robots
3D printers
Laser cutters
Coordinate measuring machines
3D scanners
LiDAR scanners
Cameras
Drones
Motion capture systems
IoT sensors
Industrial controllers
AR/VR headsets
Industrial tablets
""")

HISTORICAL = _lines("""
Autodesk 123D Design
Autodesk 123D Catch
Autodesk 123D Sculpt
Autodesk 123D Make
Autodesk 123D Circuits
Autodesk 123D Creature
Meshmixer
Autodesk Memento
Autodesk Remake
Autodesk A360
Fusion 360
Autodesk Forge
Shotgun
ShotGrid
Moxion
Wonder Studio
Autodesk Stingray
Autodesk Softimage
Autodesk HumanIK
Autodesk Kynapse
Autodesk Beast
Autodesk Scaleform
Autodesk Gameware
Autodesk SketchBook
Autodesk Pixlr
Autodesk Homestyler
Autodesk EAGLE
Autodesk Ecotect Analysis
Autodesk Green Building Studio
Autodesk Simulation Mechanical
Autodesk Simulation Multiphysics
Autodesk Simulation CFD
Autodesk Project Dreamcatcher
Autodesk Project Dasher
Autodesk Project Vasari
Autodesk Project Cyborg
Autodesk Project Falcon
Autodesk Project Photofly
Autodesk Project Miller
Autodesk Project Shapeshifter
Autodesk Graphic
""")
HISTORICAL_NOTE = "Historical/discontinued/acquired technologies are design/research references, not currently supported software."

ADVANCED_SCIENCE_APPS = _lines("""
Scientific Workbench
Mathematics Studio
Physics Studio
Chemistry Studio
Biology Studio
Molecular Design Studio
Materials Studio
Nanotechnology Studio
Quantum Engineering Studio
Electromagnetic Studio
Photonics Studio
Acoustics Studio
Thermodynamics Studio
Plasma Simulation Studio
Semiconductor Studio
FPGA Studio
Aerospace Studio
Automotive Studio
Marine Engineering Studio
Robotics Studio
Mechatronics Studio
Biomedical Engineering Studio
Agricultural Engineering Studio
Energy Engineering Studio
Geology Studio
Astronomy Studio
Environmental Studio
Experimental Research Studio
""")

ADVANCED_MANUFACTURING_APPS = _lines("""
Robotics Control Centre
Industrial Automation Studio
PLC Programming Studio
SCADA Studio
Factory Digital Twin
Autonomous Manufacturing Manager
Supply Chain Intelligence
Sustainable Manufacturing Studio
Circular Economy Manager
Materials Recovery Studio
Advanced Additive Studio
PCB Manufacturing Studio
Microfabrication Studio
Semiconductor Fabrication Studio
Automated Quality Control
Predictive Maintenance
Industrial IoT Manager
Hardware-in-the-loop Studio
Software-in-the-loop Studio
Experimental Hardware Lab
""")

OPEN_SOURCE_FOUNDATIONS = _lines("""
Open CASCADE
FreeCAD
OpenSCAD
SolveSpace
CadQuery
build123d
Blender
OpenUSD
OpenVDB
MaterialX
OpenColorIO
OpenImageIO
OpenFOAM
SU2
CalculiX
Code_Aster
Elmer FEM
Gmsh
FEniCS
PETSc
MOOSE
ParaView
VTK
KiCad
ngspice
Qucs-S
Yosys
Verilator
OpenROAD
KLayout
ROS 2
Gazebo
MuJoCo
Bullet
Project Chrono
LinuxCNC
GRBL
Klipper
Marlin
CuraEngine
PrusaSlicer
QGIS
GDAL
PostGIS
IfcOpenShell
Bonsai
EnergyPlus
OpenStudio
OpenModelica
OpenCV
Open3D
CloudCompare
COLMAP
OpenMVG
SymPy
NumPy
SciPy
Jupyter
Qiskit
PennyLane
QuTiP
LAMMPS
GROMACS
RDKit
Biopython
Quantum ESPRESSO
OpenMDAO
""")
OPEN_SOURCE_NOTE = "Each dependency requires individual licence, maintenance, compatibility, performance and security assessment before integration."

UNIFIED_ARCH_NOTE = "Proposed Aetherius Design, Science and Engineering Environment uses shared engines with specialised workspaces; not currently implemented."

SHARED_ENGINES = _lines("""
Geometry Engine
Constraint Engine
Physics Engine
Multiphysics Engine
Mathematics Engine
Materials Engine
Rendering Engine
Spatial Engine
Procedural Engine
Electronics Engine
Manufacturing Engine
Robotics Engine
Digital Twin Engine
Optimisation Engine
AI Engine
Knowledge Engine
Workflow Engine
Plugin Engine
File Translation Engine
Distributed Compute Engine
Verification Engine
Sustainability Engine
Security Engine
Synchronisation Engine
Provenance Engine
Experiment Engine
Versioning Engine
Device Abstraction Engine
""")

UNIQUE_CAPABILITIES = _lines("""
Unified AI engineering assistant
Autonomous research agents
Multi-agent engineering teams
Natural-language CAD
Natural-language simulation
Cross-disciplinary simulation
Research-to-prototype workflows
AI-generated engineering test plans
Scientific evidence tracking
Engineering knowledge graphs
Autonomous design exploration
Digital laboratory notebooks
Failure knowledge database
Patent research integration
Automated standards checking
Lifecycle carbon tracking
Material passport system
Local-first engineering
Federated computing
Edge AI
Quantum computing adapters
Ternary computing research
Neuromorphic computing adapters
Spatial engineering interface
Voice-controlled engineering
Gesture-based modelling
Physical prototype monitoring
Self-documenting projects
Cross-device workspace continuity
Unified engineering marketplace
Integrated e-learning
Integrated e-commerce
Integrated collaboration
Independent verification agents
Budget-controlled computation
Secure physical-device control
Reproducible engineering
Automated regression testing
Open-format project ownership
""")

IMPLEMENTATION_PHASES = _lines("""
01 Engineering foundations: geometry kernels, mathematics, project storage, file formats, rendering, device abstraction
02 Design workspaces: 2D/3D CAD, parametric modelling, electronics, BIM, shared component libraries
03 Simulation and verification: structural, thermal, fluid, electronic and multidisciplinary analysis
04 Manufacturing integration: CAM, additive manufacturing, machine profiles, inspection, robotics
05 Scientific expansion: chemistry, biology, materials, aerospace, energy, experimental research
06 AI engineering intelligence: Genesis/Aetherius ONE integration, governed automation, research, independent verification
07 Connected physical systems: digital twins, IoT, factories, laboratories, AR/VR
08 Ecosystem expansion: marketplace, education, collaboration, commerce, third-party development
09 Experimental computing: quantum, ternary, neuromorphic and other emerging computing integrations
""")
PHASES_NOTE = "Phases may overlap; security, testing, evidence collection and interoperability should begin in phase one."

CROSS_DEVICE_REQUIREMENTS = _lines("""
2D CAD | Full | Full target | Adaptive | Full target
3D CAD | Full | Full target | Adaptive | Full target
BIM | Full | Adaptive | Review/edit | Full target
Electronics | Full | Full target | Adaptive | Full target
Simulation setup | Full | Full target | Adaptive | Full target
Heavy computation | Local/cloud | Local/cloud | Remote preferred | Remote/local where feasible
CAM | Full | Adaptive | Monitor | Full target
Scientific research | Full | Full target | Full target | Full target
AI assistance | Full | Full target | Full target | Full target
Digital twins | Full | Full target | Full target | Full target
Project management | Full | Full target | Full target | Full target
File management | Full | Full target | Full target | Full target
Marketplace | Full | Full target | Full target | Full target
Offline operation | Full target | Full target | Full target | Cached/PWA limitations
Hardware control | Authorised | Authorised | Authorised | Secure bridge
Extensions | Native/sandboxed | Sandboxed | Sandboxed | Web/sandboxed
""")
CROSS_DEVICE_NOTE = "Proposed targets, not current implementation status; native/hosted/virtualised/browser execution have different restrictions."

FINAL_ASSESSMENT = _lines("""
Inventory sections: 52
Core Autodesk industry clouds: 3
Proposed shared engines: 28
Proposed development phases: 9
""")
LIFECYCLE_SPINE = "IDEA → RESEARCH → DISCOVERY → DESIGN → MODEL → SIMULATE → OPTIMISE → PROTOTYPE → TEST → VERIFY → MANUFACTURE → DEPLOY → MONITOR → MAINTAIN → RECYCLE → IMPROVE"
ASSESSMENT_NOTE = "Proposed integration target: Aetherius OS hardware/app management, Aetherius ONE orchestration, Genesis intelligence, Agent Bridge execution, IDE Workspace development/science, Aetherius Store distribution."

RESOURCES = _lines("""
Autodesk complete product catalogue
Autodesk UK product catalogue
Autodesk Design and Make Platform
Autodesk Platform Services
API documentation
APS Learning
Mobile applications
Autodesk Research
Autodesk App Store
Technical documentation / Autodesk Help
Autodesk University
Instructables
Tinkercad
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("ADK-01", "Autodesk core ecosystem architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-02", "Computer-aided design applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-03", "Mechanical and product engineering", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-04", "Architecture, construction and BIM", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-05", "Construction management ecosystem", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-06", "Manufacturing and fabrication", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-07", "Electronics and electrical engineering", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-08", "Engineering simulation and scientific analysis", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-09", "Water, environmental and infrastructure engineering", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-10", "Animation, entertainment and visual effects", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-11", "Digital twins and intelligent asset management", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-12", "Educational, maker and creative applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-13", "System utilities and administrative applications", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-14", "Device and operating-system support", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-15", "Tablet and mobile applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-16", "Mobile-specific mechanisms", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-17", "Geometry and mathematical modelling engines", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-18", "2D drafting functions", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-19", "3D modelling functions", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-20", "Physics and engineering simulation mechanisms", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-21", "CAM and manufacturing mechanisms", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-22", "Electronics mechanisms", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-23", "BIM and construction mechanisms", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-24", "Animation and visual effects mechanisms", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-25", "Reality capture and spatial computing", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-26", "Artificial intelligence and intelligent automation", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("ADK-27", "General application settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-28", "CAD and modelling configuration", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-29", "Graphics, display and rendering settings", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-30", "Engineering simulation settings", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-31", "Manufacturing configuration", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-32", "Construction and BIM configuration", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-33", "Cloud and synchronisation settings", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-34", "Security, privacy and enterprise administration", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("ADK-35", "Autodesk Platform Services APIs", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("ADK-36", "Desktop SDKs and programming interfaces", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-37", "Programming languages and integration technologies", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-38", "Plugins, extensions and marketplace architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-39", "File formats and interoperability", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-40", "Product and engineering data management", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-41", "Cloud and distributed computing mechanisms", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-42", "Hardware integration architecture", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-43", "Historical, discontinued and acquired technologies", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ADK-44", "Advanced scientific and engineering application proposals", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-45", "Advanced manufacturing and automation proposals", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-46", "Open-source and interoperable technology foundations", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("ADK-47", "Proposed unified Aetherius engineering architecture", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-48", "Shared engine requirements (28 engines)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-49", "Unique capabilities beyond Autodesk", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-50", "Recommended implementation phases", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-51", "Cross-device implementation requirements", "ui_ux", "UI", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ADK-52", "Final architecture assessment", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 52 or len(set(ids)) != 52:
        problems.append("expected 52 unique Autodesk sections")
    if len(CORE_ARCHITECTURE) != 8:
        problems.append("expected 8 core ecosystem entries")
    if len(SHARED_ENGINES) != 28:
        problems.append(f"expected 28 shared engines, got {len(SHARED_ENGINES)}")
    if len(IMPLEMENTATION_PHASES) != 9:
        problems.append("expected 9 implementation phases")
    if len(CROSS_DEVICE_REQUIREMENTS) != 16:
        problems.append("expected 16 cross-device requirement rows")
    if len(UNIQUE_CAPABILITIES) != 39:
        problems.append(f"expected 39 unique capabilities, got {len(UNIQUE_CAPABILITIES)}")
    if len(RESOURCES) != 13:
        problems.append(f"expected 13 resources, got {len(RESOURCES)}")
    for name, coll in [("core architecture", CORE_ARCHITECTURE), ("CAD apps", CAD_APPS),
                       ("mechanical apps", MECHANICAL_APPS), ("architecture/BIM", ARCH_BIM_APPS),
                       ("construction", CONSTRUCTION_APPS), ("manufacturing apps", MANUFACTURING_APPS),
                       ("electronics apps", ELECTRONICS_APPS), ("simulation apps", SIMULATION_APPS),
                       ("water/environment", WATER_ENV_APPS), ("animation apps", ANIMATION_APPS),
                       ("digital twin apps", DIGITAL_TWIN_APPS), ("education/maker", EDUCATION_MAKER),
                       ("utilities", SYSTEM_UTILITIES), ("platform support", PLATFORM_SUPPORT),
                       ("mobile apps", MOBILE_APPS), ("mobile mechanisms", MOBILE_MECHANISMS),
                       ("geometry mechanisms", GEOMETRY_MECHANISMS), ("2D drafting", DRAFTING_2D),
                       ("3D modelling", MODELLING_3D), ("physics fields", PHYSICS_SIM_FIELDS),
                       ("simulation infra", SIM_INFRA), ("CAM mechanisms", CAM_MECHANISMS),
                       ("electronics mechanisms", ELECTRONICS_MECHANISMS), ("BIM mechanisms", BIM_MECHANISMS),
                       ("VFX mechanisms", VFX_MECHANISMS), ("reality/spatial", REALITY_SPATIAL),
                       ("AI/automation", AI_AUTOMATION), ("settings general", SETTINGS_GENERAL),
                       ("settings CAD", SETTINGS_CAD), ("settings graphics", SETTINGS_GRAPHICS),
                       ("settings simulation", SETTINGS_SIMULATION), ("settings manufacturing", SETTINGS_MANUFACTURING),
                       ("settings BIM", SETTINGS_BIM), ("settings cloud", SETTINGS_CLOUD),
                       ("security enterprise", SECURITY_ENTERPRISE), ("APS APIs", APS_APIS),
                       ("desktop SDKs", DESKTOP_SDKS), ("languages/integration", LANGUAGES_INTEGRATION),
                       ("plugin architecture", PLUGIN_ARCHITECTURE), ("file formats", FILE_FORMATS),
                       ("product data", PRODUCT_DATA), ("cloud/distributed", CLOUD_DISTRIBUTED),
                       ("hardware integration", HARDWARE_INTEGRATION), ("historical", HISTORICAL),
                       ("advanced science apps", ADVANCED_SCIENCE_APPS),
                       ("advanced manufacturing apps", ADVANCED_MANUFACTURING_APPS),
                       ("open-source foundations", OPEN_SOURCE_FOUNDATIONS), ("shared engines", SHARED_ENGINES),
                       ("unique capabilities", UNIQUE_CAPABILITIES), ("implementation phases", IMPLEMENTATION_PHASES),
                       ("cross-device requirements", CROSS_DEVICE_REQUIREMENTS), ("final assessment", FINAL_ASSESSMENT),
                       ("resources", RESOURCES)]:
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
    return {"sections": len(SECTIONS), "core_architecture": len(CORE_ARCHITECTURE), "cad_apps": len(CAD_APPS),
            "mechanical_apps": len(MECHANICAL_APPS), "arch_bim_apps": len(ARCH_BIM_APPS),
            "construction_apps": len(CONSTRUCTION_APPS), "manufacturing_apps": len(MANUFACTURING_APPS),
            "electronics_apps": len(ELECTRONICS_APPS), "simulation_apps": len(SIMULATION_APPS),
            "water_env_apps": len(WATER_ENV_APPS), "animation_apps": len(ANIMATION_APPS),
            "digital_twin_apps": len(DIGITAL_TWIN_APPS), "education_maker": len(EDUCATION_MAKER),
            "system_utilities": len(SYSTEM_UTILITIES), "platform_support": len(PLATFORM_SUPPORT),
            "mobile_apps": len(MOBILE_APPS), "mobile_mechanisms": len(MOBILE_MECHANISMS),
            "geometry_mechanisms": len(GEOMETRY_MECHANISMS), "drafting_2d": len(DRAFTING_2D),
            "modelling_3d": len(MODELLING_3D), "physics_sim_fields": len(PHYSICS_SIM_FIELDS),
            "sim_infra": len(SIM_INFRA), "cam_mechanisms": len(CAM_MECHANISMS),
            "electronics_mechanisms": len(ELECTRONICS_MECHANISMS), "bim_mechanisms": len(BIM_MECHANISMS),
            "vfx_mechanisms": len(VFX_MECHANISMS), "reality_spatial": len(REALITY_SPATIAL),
            "ai_automation": len(AI_AUTOMATION), "settings_general": len(SETTINGS_GENERAL),
            "settings_cad": len(SETTINGS_CAD), "settings_graphics": len(SETTINGS_GRAPHICS),
            "settings_simulation": len(SETTINGS_SIMULATION), "settings_manufacturing": len(SETTINGS_MANUFACTURING),
            "settings_bim": len(SETTINGS_BIM), "settings_cloud": len(SETTINGS_CLOUD),
            "security_enterprise": len(SECURITY_ENTERPRISE), "aps_apis": len(APS_APIS),
            "desktop_sdks": len(DESKTOP_SDKS), "languages_integration": len(LANGUAGES_INTEGRATION),
            "plugin_architecture": len(PLUGIN_ARCHITECTURE), "file_formats": len(FILE_FORMATS),
            "product_data": len(PRODUCT_DATA), "cloud_distributed": len(CLOUD_DISTRIBUTED),
            "hardware_integration": len(HARDWARE_INTEGRATION), "historical": len(HISTORICAL),
            "advanced_science_apps": len(ADVANCED_SCIENCE_APPS),
            "advanced_manufacturing_apps": len(ADVANCED_MANUFACTURING_APPS),
            "open_source_foundations": len(OPEN_SOURCE_FOUNDATIONS), "shared_engines": len(SHARED_ENGINES),
            "unique_capabilities": len(UNIQUE_CAPABILITIES), "implementation_phases": len(IMPLEMENTATION_PHASES),
            "cross_device_requirements": len(CROSS_DEVICE_REQUIREMENTS), "final_assessment": len(FINAL_ASSESSMENT),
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
        "note": "Reference inventory crosswalk only; not an Autodesk parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Autodesk design, science and engineering ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied Autodesk inventory mapped to Aetherius architecture. **No Autodesk parity, exhaustive command/config extraction or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Core clouds/platforms: {v['core_architecture']} · CAD apps: {v['cad_apps']} · Advanced science proposals: {v['advanced_science_apps']} · Open-source foundations: {v['open_source_foundations']} · Shared engines: {v['shared_engines']} · Implementation phases: {v['implementation_phases']} · Cross-device targets: {v['cross_device_requirements']}", "",
          "## Section crosswalk", "", "| Ref ID | Autodesk inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Core ecosystem: {len(CORE_ARCHITECTURE)}; CAD apps: {len(CAD_APPS)}; mechanical/product engineering: {len(MECHANICAL_APPS)}; architecture/BIM: {len(ARCH_BIM_APPS)}; construction: {len(CONSTRUCTION_APPS)}; manufacturing/fabrication: {len(MANUFACTURING_APPS)}; electronics: {len(ELECTRONICS_APPS)}",
           f"- Simulation apps: {len(SIMULATION_APPS)}; water/environment: {len(WATER_ENV_APPS)}; animation/VFX: {len(ANIMATION_APPS)}; digital twins: {len(DIGITAL_TWIN_APPS)}; education/maker: {len(EDUCATION_MAKER)}; system utilities: {len(SYSTEM_UTILITIES)}",
           f"- Platform support rows: {len(PLATFORM_SUPPORT)}; mobile apps: {len(MOBILE_APPS)}; mobile mechanisms: {len(MOBILE_MECHANISMS)}",
           f"- Geometry mechanisms: {len(GEOMETRY_MECHANISMS)}; 2D drafting categories: {len(DRAFTING_2D)}; 3D modelling categories: {len(MODELLING_3D)}; physics/simulation fields: {len(PHYSICS_SIM_FIELDS)} + {len(SIM_INFRA)} infrastructure components",
           f"- CAM mechanisms: {len(CAM_MECHANISMS)}; electronics mechanisms: {len(ELECTRONICS_MECHANISMS)}; BIM mechanisms: {len(BIM_MECHANISMS)}; VFX mechanisms: {len(VFX_MECHANISMS)}; reality/spatial: {len(REALITY_SPATIAL)}; AI/automation: {len(AI_AUTOMATION)}",
           f"- Settings: general {len(SETTINGS_GENERAL)}, CAD {len(SETTINGS_CAD)}, graphics/render {len(SETTINGS_GRAPHICS)}, simulation {len(SETTINGS_SIMULATION)}, manufacturing {len(SETTINGS_MANUFACTURING)}, BIM {len(SETTINGS_BIM)}, cloud/sync {len(SETTINGS_CLOUD)}",
           f"- Security/enterprise: {len(SECURITY_ENTERPRISE)}; APS APIs: {len(APS_APIS)}; desktop SDKs: {len(DESKTOP_SDKS)}; languages/integration: {len(LANGUAGES_INTEGRATION)}; plugin architecture: {len(PLUGIN_ARCHITECTURE)}; file format families: {len(FILE_FORMATS)}",
           f"- Product/engineering data: {len(PRODUCT_DATA)}; cloud/distributed: {len(CLOUD_DISTRIBUTED)}; hardware integration: {len(HARDWARE_INTEGRATION)}; historical/acquired: {len(HISTORICAL)}; advanced science proposals: {len(ADVANCED_SCIENCE_APPS)}; advanced manufacturing proposals: {len(ADVANCED_MANUFACTURING_APPS)}",
           f"- Open-source foundations: {len(OPEN_SOURCE_FOUNDATIONS)}; shared engines: {len(SHARED_ENGINES)}; unique capabilities: {len(UNIQUE_CAPABILITIES)}; phases: {len(IMPLEMENTATION_PHASES)}; cross-device rows: {len(CROSS_DEVICE_REQUIREMENTS)}; resources: {len(RESOURCES)}", "",
           "## Key limitation notes", "",
           f"- Historical: {HISTORICAL_NOTE}", f"- Open-source: {OPEN_SOURCE_NOTE}",
           f"- Unified architecture: {UNIFIED_ARCH_NOTE}", f"- Phases: {PHASES_NOTE}",
           f"- Cross-device: {CROSS_DEVICE_NOTE}", f"- Lifecycle spine: {LIFECYCLE_SPINE}",
           f"- Assessment: {ASSESSMENT_NOTE}", "",
           "## CAD applications", "", ", ".join(CAD_APPS), "",
           "## Mechanical and product engineering applications", "", ", ".join(MECHANICAL_APPS), "",
           "## Architecture, construction and BIM applications", "", ", ".join(ARCH_BIM_APPS), "",
           "## Animation, entertainment and VFX applications", "", ", ".join(ANIMATION_APPS), "",
           "## Proposed advanced scientific and engineering applications", "", ", ".join(ADVANCED_SCIENCE_APPS), "",
           "## Open-source and interoperable technology foundations", "", ", ".join(OPEN_SOURCE_FOUNDATIONS), "",
           "## Proposed shared engines", "", ", ".join(SHARED_ENGINES), "",
           "## Proposed implementation phases", "", *[f"- {x}" for x in IMPLEMENTATION_PHASES], "",
           "## Cross-device implementation targets", "", *[f"- {x}" for x in CROSS_DEVICE_REQUIREMENTS], "",
           "## Unique capabilities beyond Autodesk", "", *[f"- {x}" for x in UNIQUE_CAPABILITIES], "",
           "## Explicit limitations", "",
           "- Autodesk is an engineering/design/manufacturing software ecosystem across host platforms, not a conventional operating system; no direct Autodesk parity is claimed.",
           "- Inventory is a consolidated research catalogue, not exhaustive extraction of every command, registry setting, configuration key, proprietary library or marketplace plugin.",
           "- Historical/discontinued/acquired technologies are design references, not currently supported dependencies.",
           "- Open-source components require individual licence, maintenance, compatibility, performance and security assessment before integration.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, governance/security tooling, resource allocation, communication sim, IDE workspace) — not engineering/CAD/CAM capability.",
           "- AI, quantum/ternary/neuromorphic, spatial, robotics, lab and ecosystem proposals are research/extensions, not implemented features.",
           "- Cross-device table contains proposed targets, not current implementation status; hardware/host restrictions differ by execution mode.",
           "- All 52 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

# Autodesk design, science and engineering ecosystem reference baseline — Aetherius OS crosswalk

**Status:** owner-supplied Autodesk inventory mapped to Aetherius architecture. **No Autodesk parity, exhaustive command/config extraction or implementation completion is claimed.**

Sections: 52 · Core clouds/platforms: 8 · CAD apps: 25 · Advanced science proposals: 28 · Open-source foundations: 67 · Shared engines: 28 · Implementation phases: 9 · Cross-device targets: 16

## Section crosswalk

| Ref ID | Autodesk inventory section | Architecture layer | Namespace | Proposed owner | Status |
|---|---|---|---|---|---|
| ADK-01 | Autodesk core ecosystem architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-02 | Computer-aided design applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-03 | Mechanical and product engineering | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-04 | Architecture, construction and BIM | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-05 | Construction management ecosystem | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-06 | Manufacturing and fabrication | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-07 | Electronics and electrical engineering | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-08 | Engineering simulation and scientific analysis | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-09 | Water, environmental and infrastructure engineering | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-10 | Animation, entertainment and visual effects | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-11 | Digital twins and intelligent asset management | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-12 | Educational, maker and creative applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-13 | System utilities and administrative applications | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-14 | Device and operating-system support | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-15 | Tablet and mobile applications | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-16 | Mobile-specific mechanisms | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-17 | Geometry and mathematical modelling engines | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-18 | 2D drafting functions | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-19 | 3D modelling functions | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-20 | Physics and engineering simulation mechanisms | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-21 | CAM and manufacturing mechanisms | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-22 | Electronics mechanisms | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-23 | BIM and construction mechanisms | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-24 | Animation and visual effects mechanisms | `store_and_application_ecosystem` | `APP` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-25 | Reality capture and spatial computing | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-26 | Artificial intelligence and intelligent automation | `aetherius_one_ai_intelligence` | `AI` | Aetherius-One | PARTIAL_LOCAL_ANALOGUE |
| ADK-27 | General application settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-28 | CAD and modelling configuration | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-29 | Graphics, display and rendering settings | `ui_ux` | `UI` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-30 | Engineering simulation settings | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-31 | Manufacturing configuration | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-32 | Construction and BIM configuration | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-33 | Cloud and synchronisation settings | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-34 | Security, privacy and enterprise administration | `security_privacy_sovereignty` | `SEC` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| ADK-35 | Autodesk Platform Services APIs | `networking_and_distributed_computing` | `NET` | Agent-Bridge | PARTIAL_LOCAL_ANALOGUE |
| ADK-36 | Desktop SDKs and programming interfaces | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-37 | Programming languages and integration technologies | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-38 | Plugins, extensions and marketplace architecture | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-39 | File formats and interoperability | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-40 | Product and engineering data management | `data_and_storage` | `DATA` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-41 | Cloud and distributed computing mechanisms | `networking_and_distributed_computing` | `DIST` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-42 | Hardware integration architecture | `physical_and_virtual_hardware` | `HW` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-43 | Historical, discontinued and acquired technologies | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |
| ADK-44 | Advanced scientific and engineering application proposals | `store_and_application_ecosystem` | `APP` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-45 | Advanced manufacturing and automation proposals | `store_and_application_ecosystem` | `APP` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-46 | Open-source and interoperable technology foundations | `development_environment` | `IDE` | IDE-Workspace | REFERENCE_BASELINE_ONLY |
| ADK-47 | Proposed unified Aetherius engineering architecture | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-48 | Shared engine requirements (28 engines) | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-49 | Unique capabilities beyond Autodesk | `system_services` | `INF` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-50 | Recommended implementation phases | `system_services` | `SYS` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-51 | Cross-device implementation requirements | `ui_ux` | `UI` | Aetherius-OS | PROPOSED_EXTENSION |
| ADK-52 | Final architecture assessment | `system_services` | `SYS` | Aetherius-OS | REFERENCE_BASELINE_ONLY |

## Reference inventory families

- Core ecosystem: 8; CAD apps: 25; mechanical/product engineering: 17; architecture/BIM: 23; construction: 23; manufacturing/fabrication: 15; electronics: 11
- Simulation apps: 13; water/environment: 13; animation/VFX: 21; digital twins: 9; education/maker: 11; system utilities: 20
- Platform support rows: 12; mobile apps: 16; mobile mechanisms: 15
- Geometry mechanisms: 25; 2D drafting categories: 15; 3D modelling categories: 20; physics/simulation fields: 22 + 11 infrastructure components
- CAM mechanisms: 24; electronics mechanisms: 16; BIM mechanisms: 26; VFX mechanisms: 30; reality/spatial: 19; AI/automation: 19
- Settings: general 22, CAD 23, graphics/render 21, simulation 17, manufacturing 20, BIM 21, cloud/sync 18
- Security/enterprise: 24; APS APIs: 21; desktop SDKs: 25; languages/integration: 19; plugin architecture: 19; file format families: 20
- Product/engineering data: 22; cloud/distributed: 20; hardware integration: 22; historical/acquired: 41; advanced science proposals: 28; advanced manufacturing proposals: 20
- Open-source foundations: 67; shared engines: 28; unique capabilities: 39; phases: 9; cross-device rows: 16; resources: 13

## Key limitation notes

- Historical: Historical/discontinued/acquired technologies are design/research references, not currently supported software.
- Open-source: Each dependency requires individual licence, maintenance, compatibility, performance and security assessment before integration.
- Unified architecture: Proposed Aetherius Design, Science and Engineering Environment uses shared engines with specialised workspaces; not currently implemented.
- Phases: Phases may overlap; security, testing, evidence collection and interoperability should begin in phase one.
- Cross-device: Proposed targets, not current implementation status; native/hosted/virtualised/browser execution have different restrictions.
- Lifecycle spine: IDEA → RESEARCH → DISCOVERY → DESIGN → MODEL → SIMULATE → OPTIMISE → PROTOTYPE → TEST → VERIFY → MANUFACTURE → DEPLOY → MONITOR → MAINTAIN → RECYCLE → IMPROVE
- Assessment: Proposed integration target: Aetherius OS hardware/app management, Aetherius ONE orchestration, Genesis intelligence, Agent Bridge execution, IDE Workspace development/science, Aetherius Store distribution.

## CAD applications

AutoCAD, AutoCAD LT, AutoCAD for Mac, AutoCAD LT for Mac, AutoCAD Web, AutoCAD Mobile, AutoCAD Architecture, AutoCAD Mechanical, AutoCAD Electrical, AutoCAD MEP, AutoCAD Map 3D, AutoCAD Plant 3D, AutoCAD Raster Design, AutoCAD OEM, Autodesk Inventor, Autodesk Fusion, Alias, Alias Concept, Alias Surface, Alias AutoStudio, PowerShape, FormIt, DWG TrueView, Design Review, Autodesk Viewer

## Mechanical and product engineering applications

Inventor Professional, Inventor CAM, Inventor Nastran, Inventor Nesting, Inventor Tolerance Analysis, Factory Design Utilities, Fusion for Design, Fusion Design Extension, Fusion for Manufacturing, Fusion Manufacturing Extension, Fusion Simulation Extension, Fusion Contributor, Fusion Manage, Fusion Operations, Fusion Machine Connect, Informed Design for Inventor, Configurator 360

## Architecture, construction and BIM applications

Autodesk Revit, Revit LT, AutoCAD Revit LT Suite, Civil 3D, InfraWorks, Advance Steel, Robot Structural Analysis Professional, Navisworks Manage, Navisworks Simulate, Navisworks Freedom, Fabrication CADmep, Fabrication CAMduct, Fabrication ESTmep, Autodesk Insight, Informed Design for Revit, Autodesk ReCap Pro, Autodesk ReCap Photo, Assemble, Forma Site Design, Forma Building Design, Forma for Buildings, Forma for Model Management, Dynamo

## Animation, entertainment and VFX applications

Autodesk Maya, Maya Creative, Maya LT, Autodesk 3ds Max, MotionBuilder, Mudbox, Arnold, Bifrost for Maya, Golaem, Flame, Flame Assist, Flare, Lustre, Flow Production Tracking, Flow Capture, Flow Studio, Character Generator, FBX, FBX Review, Autodesk Rendering, Flow Graph Engine

## Proposed advanced scientific and engineering applications

Scientific Workbench, Mathematics Studio, Physics Studio, Chemistry Studio, Biology Studio, Molecular Design Studio, Materials Studio, Nanotechnology Studio, Quantum Engineering Studio, Electromagnetic Studio, Photonics Studio, Acoustics Studio, Thermodynamics Studio, Plasma Simulation Studio, Semiconductor Studio, FPGA Studio, Aerospace Studio, Automotive Studio, Marine Engineering Studio, Robotics Studio, Mechatronics Studio, Biomedical Engineering Studio, Agricultural Engineering Studio, Energy Engineering Studio, Geology Studio, Astronomy Studio, Environmental Studio, Experimental Research Studio

## Open-source and interoperable technology foundations

Open CASCADE, FreeCAD, OpenSCAD, SolveSpace, CadQuery, build123d, Blender, OpenUSD, OpenVDB, MaterialX, OpenColorIO, OpenImageIO, OpenFOAM, SU2, CalculiX, Code_Aster, Elmer FEM, Gmsh, FEniCS, PETSc, MOOSE, ParaView, VTK, KiCad, ngspice, Qucs-S, Yosys, Verilator, OpenROAD, KLayout, ROS 2, Gazebo, MuJoCo, Bullet, Project Chrono, LinuxCNC, GRBL, Klipper, Marlin, CuraEngine, PrusaSlicer, QGIS, GDAL, PostGIS, IfcOpenShell, Bonsai, EnergyPlus, OpenStudio, OpenModelica, OpenCV, Open3D, CloudCompare, COLMAP, OpenMVG, SymPy, NumPy, SciPy, Jupyter, Qiskit, PennyLane, QuTiP, LAMMPS, GROMACS, RDKit, Biopython, Quantum ESPRESSO, OpenMDAO

## Proposed shared engines

Geometry Engine, Constraint Engine, Physics Engine, Multiphysics Engine, Mathematics Engine, Materials Engine, Rendering Engine, Spatial Engine, Procedural Engine, Electronics Engine, Manufacturing Engine, Robotics Engine, Digital Twin Engine, Optimisation Engine, AI Engine, Knowledge Engine, Workflow Engine, Plugin Engine, File Translation Engine, Distributed Compute Engine, Verification Engine, Sustainability Engine, Security Engine, Synchronisation Engine, Provenance Engine, Experiment Engine, Versioning Engine, Device Abstraction Engine

## Proposed implementation phases

- 01 Engineering foundations: geometry kernels, mathematics, project storage, file formats, rendering, device abstraction
- 02 Design workspaces: 2D/3D CAD, parametric modelling, electronics, BIM, shared component libraries
- 03 Simulation and verification: structural, thermal, fluid, electronic and multidisciplinary analysis
- 04 Manufacturing integration: CAM, additive manufacturing, machine profiles, inspection, robotics
- 05 Scientific expansion: chemistry, biology, materials, aerospace, energy, experimental research
- 06 AI engineering intelligence: Genesis/Aetherius ONE integration, governed automation, research, independent verification
- 07 Connected physical systems: digital twins, IoT, factories, laboratories, AR/VR
- 08 Ecosystem expansion: marketplace, education, collaboration, commerce, third-party development
- 09 Experimental computing: quantum, ternary, neuromorphic and other emerging computing integrations

## Cross-device implementation targets

- 2D CAD | Full | Full target | Adaptive | Full target
- 3D CAD | Full | Full target | Adaptive | Full target
- BIM | Full | Adaptive | Review/edit | Full target
- Electronics | Full | Full target | Adaptive | Full target
- Simulation setup | Full | Full target | Adaptive | Full target
- Heavy computation | Local/cloud | Local/cloud | Remote preferred | Remote/local where feasible
- CAM | Full | Adaptive | Monitor | Full target
- Scientific research | Full | Full target | Full target | Full target
- AI assistance | Full | Full target | Full target | Full target
- Digital twins | Full | Full target | Full target | Full target
- Project management | Full | Full target | Full target | Full target
- File management | Full | Full target | Full target | Full target
- Marketplace | Full | Full target | Full target | Full target
- Offline operation | Full target | Full target | Full target | Cached/PWA limitations
- Hardware control | Authorised | Authorised | Authorised | Secure bridge
- Extensions | Native/sandboxed | Sandboxed | Sandboxed | Web/sandboxed

## Unique capabilities beyond Autodesk

- Unified AI engineering assistant
- Autonomous research agents
- Multi-agent engineering teams
- Natural-language CAD
- Natural-language simulation
- Cross-disciplinary simulation
- Research-to-prototype workflows
- AI-generated engineering test plans
- Scientific evidence tracking
- Engineering knowledge graphs
- Autonomous design exploration
- Digital laboratory notebooks
- Failure knowledge database
- Patent research integration
- Automated standards checking
- Lifecycle carbon tracking
- Material passport system
- Local-first engineering
- Federated computing
- Edge AI
- Quantum computing adapters
- Ternary computing research
- Neuromorphic computing adapters
- Spatial engineering interface
- Voice-controlled engineering
- Gesture-based modelling
- Physical prototype monitoring
- Self-documenting projects
- Cross-device workspace continuity
- Unified engineering marketplace
- Integrated e-learning
- Integrated e-commerce
- Integrated collaboration
- Independent verification agents
- Budget-controlled computation
- Secure physical-device control
- Reproducible engineering
- Automated regression testing
- Open-format project ownership

## Explicit limitations

- Autodesk is an engineering/design/manufacturing software ecosystem across host platforms, not a conventional operating system; no direct Autodesk parity is claimed.
- Inventory is a consolidated research catalogue, not exhaustive extraction of every command, registry setting, configuration key, proprietary library or marketplace plugin.
- Historical/discontinued/acquired technologies are design references, not currently supported dependencies.
- Open-source components require individual licence, maintenance, compatibility, performance and security assessment before integration.
- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocols, governance/security tooling, resource allocation, communication sim, IDE workspace) — not engineering/CAD/CAM capability.
- AI, quantum/ternary/neuromorphic, spatial, robotics, lab and ecosystem proposals are research/extensions, not implemented features.
- Cross-device table contains proposed targets, not current implementation status; hardware/host restrictions differ by execution mode.
- All 52 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged.

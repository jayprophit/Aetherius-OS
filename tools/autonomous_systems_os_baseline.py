"""Autonomous Systems OS reference baseline mapped to Aetherius OS.

Owner-supplied autonomous architecture, AS-001–400 applications/services,
16 layers, 10 autonomy levels, protocols, settings, hardware, governance,
recovery, observability, research and integration inventory. Reference only.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

ARCH_LAYERS = _lines("""
16 Human interfaces
15 Application ecosystem
14 Mission control
13 Collective intelligence
12 Autonomous intelligence
11 Learning and adaptation
10 Knowledge and memory
09 Execution and orchestration
08 Simulation and verification
07 Perception and control
06 Communication middleware
05 Distributed infrastructure
04 Security and governance
03 System services
02 Kernel and hypervisor
01 Hardware abstraction
""")
ARCH_NOTE = "Security, observability, safety and governance operate across every layer."

AS_BLOCKS = [
("001-015", """
Autonomous Command Centre
Mission Control
Autonomous System Manager
AI Agent Manager
Multi-Agent Coordinator
Autonomous Task Manager
Goal Manager
Decision Centre
Planning Studio
Workflow Studio
Autonomous Scheduler
Operations Dashboard
Human Supervision Centre
Autonomous System Explorer
Emergency Control Centre
"""),
("016-035", """
Agent Builder
Agent Registry
Agent Marketplace
Agent Communication Hub
Agent Workforce Manager
Agent Team Builder
Agent Supervisor
Agent Delegation Manager
Agent Memory Manager
Agent Skill Manager
Agent Tool Manager
Agent Identity Manager
Agent Personality Studio
Agent Budget Manager
Agent Lifecycle Manager
Agent Sandbox
Agent Evaluation Lab
Agent Interoperability Bridge
Agent Negotiation Engine
Agent Conflict Resolver
"""),
("036-055", """
Cognitive Engine
Logical Reasoning Engine
Causal Reasoning Engine
Probabilistic Reasoning Engine
Symbolic Reasoning Engine
Neuro-Symbolic Engine
Spatial Reasoning Engine
Temporal Reasoning Engine
Mathematical Reasoning Engine
Context Awareness Engine
Intent Recognition Engine
Predictive Intelligence Engine
Counterfactual Reasoning Engine
Hypothesis Generator
Metacognitive Monitor
Creativity Engine
Constraint Solver
Uncertainty Manager
Ethical Policy Engine
Explainability Centre
"""),
("056-080", """
Strategic Planner
Tactical Planner
Operational Planner
Hierarchical Task Planner
Dynamic Replanning Engine
Resource Allocation Manager
Dependency Manager
Behaviour Tree Editor
State Machine Designer
Rule Engine
Event Processing Engine
Action Execution Engine
Parallel Execution Manager
Distributed Execution Manager
Durable Workflow Engine
Priority Manager
Deadline Manager
Retry Controller
Checkpoint Manager
Rollback Manager
Transaction Manager
Compensation Engine
Task Verification Engine
Completion Evidence Manager
Autonomous Experiment Manager
"""),
("081-100", """
Knowledge Centre
Semantic Memory
Episodic Memory
Procedural Memory
Working Memory
Long-Term Memory
Spatial Memory
Temporal Memory
Knowledge Graph Studio
Vector Database Manager
Ontology Editor
World Model Studio
Environmental State Manager
Digital Twin Manager
Knowledge Federation
Data Provenance Manager
Evidence Registry
Contradiction Detector
Knowledge Validation Engine
Memory Governance Manager
"""),
("101-125", """
Learning Centre
Model Training Studio
Reinforcement Learning Lab
Supervised Learning Studio
Unsupervised Learning Studio
Self-Supervised Learning Studio
Federated Learning Manager
Continual Learning Engine
Transfer Learning Manager
Meta-Learning Lab
Curriculum Learning Manager
Active Learning Engine
Evolutionary Computing Lab
Genetic Algorithm Studio
Model Evaluation Centre
Model Registry
Dataset Manager
Training Provenance Manager
Drift Detection Centre
Catastrophic Forgetting Monitor
Hyperparameter Optimiser
Neural Architecture Search
Failure Learning Registry
Improvement Proposal Engine
Independent Validation Centre
"""),
("126-150", """
Robotics Command Centre
Robot Designer
Robot Programming Studio
Robot Fleet Manager
Humanoid Robot Controller
Robotic Arm Controller
Mobile Robot Controller
Collaborative Robot Manager
Soft Robotics Controller
Modular Robotics Manager
Swarm Robotics Controller
Robot Teleoperation
Motion Planning Studio
Inverse Kinematics Engine
Forward Kinematics Engine
Grasp Planning Engine
Robot Calibration Centre
Actuator Manager
Robotic Maintenance Centre
Human–Robot Interaction Studio
Robot Safety Controller
Robot Simulation Studio
Robot Firmware Manager
Robotic Charging Manager
Robot Capability Registry
"""),
("151-175", """
Autonomous Vehicle Centre
Autonomous Driving Manager
Drone Command Centre
Maritime Autonomy Centre
Underwater Autonomy Centre
Autonomous Railway Manager
Agricultural Vehicle Manager
Construction Vehicle Manager
Mining Vehicle Manager
Spacecraft Autonomy Centre
Fleet Dispatch Manager
Route Planning Engine
Navigation Centre
Obstacle Detection Engine
Collision Avoidance Controller
Traffic Coordination Manager
Geofencing Manager
Vehicle Telemetry Centre
Remote Assistance Centre
Vehicle Health Manager
Charging and Refuelling Manager
Transport Simulation Studio
Operational Domain Manager
Safe-State Controller
Transport Compliance Manager
"""),
("176-200", """
Sensor Manager
Sensor Fusion Engine
Computer Vision Studio
Object Recognition Engine
Object Tracking Engine
Scene Understanding Engine
Depth Perception Engine
LiDAR Manager
Radar Manager
Sonar Manager
Thermal Imaging Manager
Acoustic Perception Engine
Speech Recognition Engine
Gesture Recognition Engine
Tactile Sensor Manager
Chemical Sensor Manager
Environmental Monitoring Centre
GNSS Manager
Inertial Measurement Manager
SLAM Engine
3D Mapping Studio
Sensor Health Monitor
Sensor Calibration Studio
Anomaly Detection Engine
Perception Confidence Manager
"""),
("201-225", """
Industrial Command Centre
Smart Factory Manager
Production Planning Centre
Assembly Line Controller
Warehouse Autonomy Centre
Supply Chain Intelligence
Inventory Automation Manager
Predictive Maintenance Centre
Quality Inspection Engine
CNC Automation Manager
Additive Manufacturing Manager
PLC Manager
SCADA Centre
Distributed Control Manager
Energy Grid Manager
Microgrid Controller
Renewable Energy Manager
Water Infrastructure Manager
Smart Building Manager
Smart City Operations Centre
Agricultural Autonomy Centre
Environmental Restoration Manager
Waste Management Automation
Resource Optimisation Engine
Industrial Safety Centre
"""),
("226-250", """
Autonomous IDE
Software Engineering Agent
Architecture Design Agent
Code Review Agent
Testing Agent
Debugging Agent
Documentation Agent
Repository Manager
CI/CD Manager
Release Manager
Deployment Manager
Infrastructure-as-Code Studio
Autonomous SysAdmin
Network Operations Agent
Database Operations Agent
Cloud Operations Agent
Site Reliability Agent
Incident Response Agent
Dependency Update Manager
Vulnerability Remediation Agent
Software Migration Agent
API Integration Agent
Requirements Traceability Centre
Independent Engineering Auditor
Autonomous Engineering Manager
"""),
("251-280", """
Personal Autonomous Assistant
Personal Knowledge Assistant
Calendar Automation
Email Automation
Personal Finance Automation
Household Automation
Autonomous Education Assistant
Career and Job Search Agent
Travel Planning Agent
Accessibility Assistant
Autonomous Business Manager
E-commerce Automation
Customer Service Agent
Marketing Automation
Accounting Automation
Procurement Agent
Legal Research Assistant
Compliance Agent
Human Resources Assistant
Research Assistant
Autonomous Laboratory Manager
Materials Discovery Engine
Scientific Literature Agent
Experiment Design Agent
Medical Research Assistant
Environmental Research Agent
Patent Research Assistant
Engineering Design Agent
Financial Market Analysis Agent
Autonomous Organisation Manager
"""),
("281-305", """
Universal Simulation Studio
Physics Simulation Engine
Robotics Simulator
Vehicle Simulator
Environment Simulator
Multi-Agent Simulator
Industrial Simulator
Network Simulator
Economic Simulator
Energy Simulator
Scenario Generator
Synthetic Data Studio
Monte Carlo Simulator
Discrete Event Simulator
Agent-Based Modelling Studio
Hardware-in-the-Loop Lab
Software-in-the-Loop Lab
Model-in-the-Loop Lab
Fault Injection Lab
Stress Testing Centre
Adversarial Testing Centre
Formal Verification Studio
Scenario Replay Manager
Sim-to-Real Manager
Safety Case Manager
"""),
("306-330", """
Distributed Compute Manager
Edge Computing Centre
Cloud Computing Centre
Cluster Manager
Container Manager
Virtual Machine Manager
Serverless Execution Manager
Peer-to-Peer Network Manager
Distributed Storage Manager
Consensus Manager
Service Discovery Manager
Load Balancer
Distributed Task Queue
Compute Marketplace
Swarm Intelligence Engine
Hive Mind Coordinator
Federation Manager
Distributed Ledger Manager
Distributed Lock Manager
Network Partition Recovery
Distributed Time Manager
Conflict Resolution Engine
Worker Qualification Centre
Cross-Device Continuity Manager
Offline Execution Manager
"""),
("331-360", """
Autonomous Security Centre
Identity and Access Manager
Secrets Vault
Capability Permission Manager
Zero Trust Manager
Policy Enforcement Engine
Human Approval Centre
Network Firewall Manager
Intrusion Detection Centre
Data Loss Prevention Centre
Privacy Dashboard
Encryption Manager
Cryptographic Key Manager
Certificate Manager
Secure Boot Manager
Supply Chain Security Centre
Software Bill of Materials Manager
Audit Log Manager
Threat Modelling Studio
Agent Behaviour Monitor
Prompt Injection Defence
Data Poisoning Detector
Model Security Centre
Remote Attestation Manager
Quarantine Manager
Emergency Revocation Manager
Child Safety Manager
Governance Centre
Regulatory Compliance Centre
Independent Safety Supervisor
"""),
("361-380", """
Self-Diagnostics Centre
Self-Healing Manager
System Health Monitor
Watchdog Manager
Fault Isolation Engine
Redundancy Manager
Failover Controller
Disaster Recovery Centre
Backup Manager
Snapshot Manager
Configuration Recovery Manager
Autonomous Update Manager
Resource Leak Detector
Performance Optimisation Centre
Energy Optimisation Centre
Thermal Management Centre
Capacity Planning Manager
Degraded Operation Manager
Recovery Evidence Registry
System Retirement Manager
"""),
("381-400", """
Observability Centre
Telemetry Manager
Metrics Explorer
Log Explorer
Distributed Trace Explorer
Event Timeline
Alert Manager
Incident Management Centre
Root Cause Analysis Engine
Performance Profiler
Resource Monitor
Network Monitor
Cost Analytics Centre
Energy Analytics Centre
Carbon Footprint Monitor
Agent Performance Dashboard
Decision History Explorer
Mission Progress Analytics
Reliability Analytics Centre
Reporting Studio
"""),
]
AS_APPS: list[str] = []
for _r, _b in AS_BLOCKS:
    AS_APPS.extend(_lines(_b))
AS_APPS = [f"AS-{i:03d} {n}" for i, n in enumerate(AS_APPS, 1)]
AS_NOTE = "AS-001–400 are provisional architectural capability identifiers, not 400 installed apps or verified implementations."

KERNEL_MECHANISMS = _lines("""
Boot infrastructure
Kernel architecture
Process management
CPU scheduling
Memory management
Hardware abstraction
Processor support
Accelerator support
Device drivers
Interrupt handling
Real-time execution
Interprocess communication
Filesystems
Storage management
Networking
Virtualisation
Containerisation
Power management
Thermal management
Time management
Fault management
Safety isolation
Resource governance
Hardware trust
Update infrastructure
Compatibility
Embedded support
Quantum integration
Ternary integration
""")
KERNEL_NOTE = "Quantum/ternary integration treated initially as specialised backends; no universal commercial quantum/ternary OS assumed."

PROTOCOLS = _lines("""
Agent communication (A2A/capability discovery/task contracts)
AI tool integration (MCP/function calling/structured schemas)
Robotics communication (ROS 2/DDS/Zenoh)
IoT communication (MQTT/CoAP/Matter/AMQP)
Industrial communication (OPC UA/Modbus/EtherCAT/CANopen)
Automotive communication (CAN/CAN FD/LIN/Automotive Ethernet/SOME-IP)
Drone communication (MAVLink/telemetry)
Web communication (HTTP/HTTPS/WebSockets/WebTransport)
Service communication (REST/GraphQL/gRPC)
Event streaming (Kafka/NATS/event buses)
Wireless connectivity (Wi-Fi/BLE/Zigbee/Thread/cellular)
Long-range connectivity (LoRaWAN/satellite)
Decentralised communication (Nostr/libp2p/federated messaging)
Data serialisation (JSON/CBOR/Protocol Buffers/MessagePack)
Identity federation (OAuth 2.0/OpenID Connect/SAML)
Time synchronisation (NTP/PTP/hardware clocks)
Service security (TLS/mTLS/signed messages)
Data contracts (versioned schemas/interface contracts/validation)
Reliability (acknowledgements/deduplication/retries/idempotency)
Network resilience (store-and-forward/mesh/offline queues)
""")

SETTINGS_GENERAL = _lines("""
System name
Language
Region
Time zone
Units
Appearance
Themes
Layouts
Dashboards
Accessibility
Autonomy levels
Scope
Boundaries
Escalation
Agent roles/models/tools/skills/identities
Model providers/context/sampling/routing
Reasoning effort/time limits/confidence thresholds
Planning horizon/decomposition/replanning
Concurrency/deadlines/timeouts/retry limits
Recurrence/triggers/quiet hours/priorities
Memory retention/retrieval/isolation/deletion
Knowledge sources/trust/validation
Learning policies/data/lr
Improvement evaluation gates/regression/promotion
Human approval/escalation/overrides
Budgets/spending/transaction permissions
CPU/GPU/NPU/RAM/accelerator allocation
Cloud providers/regions/credentials/quotas
Edge local processing/caching/sync
Worker registration/qualification/dispatch
Interfaces/DNS/proxies/VPN/firewall
Protocols/message formats/discovery
Robot types/joints/actuator constraints
Sensor sampling/calibration/sensitivity
Maps/localisation/route constraints
Vehicle operating domains/speed/safety limits
Swarms membership/coordination/separation
Physics/fidelity/scenarios/seeds
Digital twin sync/state mapping
Encryption/authentication/trust
Consent/retention/collection permissions
Camera access/resolution/privacy zones
Microphone access/recording
Location precision/background/geofences
Data ownership/provenance/classification
Logging verbosity/retention/export/redaction
Metrics/tracing/dashboards/alerts
Notification channels/urgency/escalation
Emergency stops/interlocks/safe states
Backup/failover/restore
Update channels/signatures/maintenance windows
Application installation/permissions/background
Plugin permissions/trusted repositories
Voice control/captions/assistive interfaces
Age restrictions/guardian approvals
Energy budgets/compute efficiency
Debugging/SDKs/test environments
Feature flags/sandbox restrictions
External platforms/adapters/API versions
Federation trust/cross-system access
Jurisdiction/retention/audit
Emergency shutdown/quarantine/revocation
""")
AUTONOMY_UI = _lines("""
Autonomy mode: Manual/Assisted/Supervised/Bounded/Mission autonomy
Risk tolerance: Conservative
Require additional approval for sensitive operations
Prefer local and offline execution
Daily authorised spending limit
Maximum automatic retries: 3
""")
AUTONOMY_UI_NOTE = "Illustrative interactive control; independent safety policies, mandatory permissions and emergency controls remain enforced regardless of autonomy mode."

DEVICE_MATRIX = _lines("""
Mission Control | Full | Full | Compact
AI assistant | Full | Full | Full
Agent Builder | Full | Full | Simplified
Agent management | Full | Full | Full
Workflow design | Full | Full | Simplified
Autonomous IDE | Full | Full where supported | Limited
Model training | Local/remote | Limited/remote | Remote
Simulation | Local/remote | Limited/remote | Remote
Digital twins | Full | Full | Viewer/control
Robotics control | Full | Full | Supported control
Fleet management | Full | Full | Full
System administration | Full | Full | Remote/limited
Monitoring | Full | Full | Full
Security management | Full | Full | Full
Approval centre | Full | Full | Full
Emergency controls | Full | Full | Full
Voice interaction | Full | Full | Full
Camera perception | Supported | Supported | Supported
Offline agents | Hardware-dependent | Hardware-dependent | Hardware-dependent
Background execution | Extensive | OS-restricted | OS-restricted
Kernel administration | Native/privileged | OS-dependent | OS-dependent
""")
ADDITIONAL_ENVIRONMENTS = _lines("""
Smartwatch
Smart glasses
XR headset
Smart television
Vehicle infotainment
Embedded controller
Microcontroller
Home server
Enterprise server
Cloud infrastructure
Edge gateway
Web browser
Virtual machine
Native OS installation
""")
DEVICE_NOTE = "Mobile/browser environments cannot universally provide native privileges, persistent background execution and hardware access."

ECOSYSTEMS = _lines("""
ROS 2
PX4
ArduPilot
AUTOSAR
Autoware
Apollo
NVIDIA Isaac
Gazebo
MuJoCo
CARLA
Webots
Open-RMF
MoveIt
Nav2
OpenCV
BehaviorTree.CPP
FreeRTOS
Zephyr
NuttX
QNX
Linux PREEMPT_RT
seL4
Kubernetes
KubeEdge
Ray
Temporal
Apache Airflow
Node-RED
Home Assistant
OpenHAB
LangGraph
AutoGen
CrewAI
Semantic Kernel
OpenHands
OpenCode
MLflow
Kubeflow
PyTorch
TensorFlow
JAX
ONNX Runtime
llama.cpp
Ollama
OpenTelemetry
Prometheus
Grafana
Open Policy Agent
SPIFFE/SPIRE
Sigstore
TLA+
UPPAAL
""")
ECOSYSTEM_NOTE = "PX4 separates estimation/control from reusable robotics middleware, async modular components, supports simulation and physical execution; ROS 2 adds perception/communication/high-level control."

AUTONOMY_LEVELS = _lines("""
A0 Manual
A1 Assisted
A2 Partial automation
A3 Conditional autonomy
A4 Bounded autonomy
A5 Mission autonomy
A6 Collaborative autonomy
A7 Adaptive autonomy
A8 Governed self-improvement
A9 Federated autonomy
""")
AUTONOMY_LEVEL_NOTE = "Higher autonomy must not automatically grant greater permissions; system must never authorise itself to exceed assigned authority. Not equivalent to SAE driving levels."

LIFECYCLE = _lines("""
01 Recover and orient
02 Observe and investigate
03 Reason and prioritise
04 Plan and architect
05 Authorise
06 Execute
07 Evaluate and improve
08 Assure and verify
09 Publish and release
10 Observe and recover
11 Learn and advance
""")
LIFECYCLE_NOTE = "Incorporates Autonomous Engineering and Continuous Improvement Protocol v2.0 nested loops. Every operation retains authorisation, evidence, verification, resource consumption and recovery info."

ADVANCED_TECH = _lines("""
Autonomic computing
Artificial immune systems
Neuromorphic computing
Spiking neural networks
Embodied intelligence
Active inference
Artificial life
Morphological computing
Reservoir computing
Liquid neural networks
Differentiable simulation
Differentiable programming
World foundation models
Autonomous scientific discovery
Self-reconfigurable robotics
Self-assembly systems
Digital evolution
Collective machine intelligence
Federated agent intelligence
Market-based task allocation
Artificial societies
Computational governance
Runtime assurance
Proof-carrying code
Verifiable computation
Confidential computing
Homomorphic encryption
Post-quantum cryptography
Quantum optimisation
Ternary computing
Optical computing
Analog AI accelerators
Biohybrid computing
Autonomous resource economics
Autonomous circular manufacturing
Sustainable compute orchestration
""")

CONFIG_STRUCTURE = _lines("""
kernel
boot
hypervisor
hardware
drivers
runtimes (binary/ternary/quantum/realtime)
system-services
autonomy (cognition/reasoning/planning/execution/decision-making/learning/improvement/recovery)
agents (registry/orchestration/communication/skills/workers/evaluation)
knowledge
memory
world-models
digital-twins
perception
robotics
vehicles
industrial
simulation
distributed-compute
cloud
edge
networking
security
privacy
safety
governance
permissions
observability
applications (desktop/tablet/mobile/web/wearable/embedded/xr)
extensions
plugins
integrations
marketplace
sdk
api
cli
configuration (system/autonomy/agents/models/devices/networking/permissions/budgets/policies/safety/recovery)
registries
evidence
tests
benchmarks
documentation
deployment
compliance
""")

PROJECT_MAPPING = [
    ("Aetherius OS", "Kernel, hardware, applications, operating environment and system services"),
    ("Genesis", "Native intelligence, cognition, reasoning, memory and learning"),
    ("Genesis Model", "Native model architecture, tokenizer, training and inference"),
    ("Aetherius ONE", "Autonomous agents, orchestration, delegation and execution"),
    ("Agent Bridge", "Universal communication, external agents, protocols and integrations"),
    ("IDE Workspace", "Autonomous engineering, testing, development and deployment"),
    ("Genesis World", "World modelling, simulation and virtual environments"),
    ("Hive Mind", "Collective intelligence and distributed agent coordination"),
]

SUMMARY = _lines("""
Application and service entries: 400
Architecture layers: 16
Autonomy levels: 10
Settings categories: 50+
Cognition/planning/memory/learning: 90
Robotics/vehicles/perception: 75
Industrial/software/commercial: 80
Core autonomy and AI agents: 35
Simulation/distributed computing: 50
Security/governance: 30
Recovery/observability: 40
""")

REQUIREMENT_FIELDS = _lines("""
Unique permanent ID
Name and description
Parent subsystem
Functions and subfunctions
Functional and non-functional requirements
Supported operating systems and devices
Hardware requirements
Dependencies and interfaces
API and SDK specifications
Permissions and security policies
Resource and energy requirements
Offline and online capabilities
Free, paid and hybrid execution options
Failure modes and recovery procedures
Safety requirements
Implementation status
Testing status
Independent verification status
Authentic completion evidence
Documentation and provenance
Version history
Known limitations
Acceptance criteria
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("ASOS-01", "Autonomous OS architecture layers", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-02", "Core autonomous system applications (AS-001–015)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-03", "AI agents and digital workers (AS-016–035)", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-04", "Autonomous reasoning and cognitive systems (AS-036–055)", "aetherius_one_ai_intelligence", "AI", "Genesis-Model", "PROPOSED_EXTENSION"),
    ("ASOS-05", "Autonomous planning and execution (AS-056–080)", "system_services", "SYS", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-06", "Memory, knowledge and world modelling (AS-081–100)", "genesis_persistent_intelligence", "GEN", "Genesis-Model", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-07", "Autonomous learning and continuous improvement (AS-101–125)", "aetherius_one_ai_intelligence", "AI", "Genesis-Model", "PROPOSED_EXTENSION"),
    ("ASOS-08", "Robotics and physical autonomous systems (AS-126–150)", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-09", "Autonomous vehicles and transportation (AS-151–175)", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-10", "Sensors, perception and environmental awareness (AS-176–200)", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-11", "Industrial and infrastructure autonomy (AS-201–225)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-12", "Autonomous software engineering and IT (AS-226–250)", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-13", "Personal, commercial and scientific autonomy (AS-251–280)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-14", "Simulation, testing and digital twins (AS-281–305)", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-15", "Distributed computing and collective intelligence (AS-306–330)", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-16", "Security, privacy and autonomous governance (AS-331–360)", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-17", "Autonomous recovery and self-maintenance (AS-361–380)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-18", "Monitoring, analytics and observability (AS-381–400)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-19", "Kernel-level and low-level system mechanisms", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-20", "Autonomous communication protocols and middleware", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("ASOS-21", "Complete autonomous system settings and configurations", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-22", "Desktop, tablet and mobile application distribution", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ASOS-23", "Existing autonomous technology ecosystems", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ASOS-24", "Autonomous operating modes (A0–A9)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-25", "Universal autonomous execution lifecycle", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-26", "Advanced and emerging capabilities often missed", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-27", "Universal autonomous OS configuration structure", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-28", "Integration with Aetherius OS and Genesis", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("ASOS-29", "Master inventory summary", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("ASOS-30", "Requirements for master build incorporation", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 30 or len(set(ids)) != 30:
        problems.append("expected 30 unique ASOS sections")
    if len(AS_APPS) != 400:
        problems.append(f"expected 400 AS entries, got {len(AS_APPS)}")
    elif not AS_APPS[0].startswith("AS-001 ") or not AS_APPS[-1].startswith("AS-400 "):
        problems.append("AS IDs must span 001–400")
    if len(ARCH_LAYERS) != 16:
        problems.append(f"expected 16 layers, got {len(ARCH_LAYERS)}")
    if len(AUTONOMY_LEVELS) != 10:
        problems.append(f"expected 10 autonomy levels, got {len(AUTONOMY_LEVELS)}")
    if len(LIFECYCLE) != 11:
        problems.append(f"expected 11 lifecycle steps, got {len(LIFECYCLE)}")
    if len(ECOSYSTEMS) != 52:
        problems.append(f"expected 52 existing ecosystems, got {len(ECOSYSTEMS)}")
    if len(REQUIREMENT_FIELDS) != 23:
        problems.append(f"expected 23 requirement fields, got {len(REQUIREMENT_FIELDS)}")
    if len(PROJECT_MAPPING) != 8:
        problems.append("expected 8 project mappings")
    if len(DEVICE_MATRIX) != 21:
        problems.append(f"expected 21 device-matrix rows, got {len(DEVICE_MATRIX)}")
    for name, coll in [("arch layers", ARCH_LAYERS), ("AS apps", AS_APPS), ("kernel mechanisms", KERNEL_MECHANISMS),
                       ("protocols", PROTOCOLS), ("settings", SETTINGS_GENERAL), ("autonomy UI", AUTONOMY_UI),
                       ("device matrix", DEVICE_MATRIX), ("additional environments", ADDITIONAL_ENVIRONMENTS),
                       ("ecosystems", ECOSYSTEMS), ("autonomy levels", AUTONOMY_LEVELS),
                       ("lifecycle", LIFECYCLE), ("advanced tech", ADVANCED_TECH),
                       ("config structure", CONFIG_STRUCTURE), ("project mapping", PROJECT_MAPPING),
                       ("summary", SUMMARY), ("requirement fields", REQUIREMENT_FIELDS)]:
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
    return {"sections": len(SECTIONS), "arch_layers": len(ARCH_LAYERS), "as_apps": len(AS_APPS),
            "as_blocks": len(AS_BLOCKS), "kernel_mechanisms": len(KERNEL_MECHANISMS),
            "protocols": len(PROTOCOLS), "settings_general": len(SETTINGS_GENERAL),
            "autonomy_ui": len(AUTONOMY_UI), "device_matrix": len(DEVICE_MATRIX),
            "additional_environments": len(ADDITIONAL_ENVIRONMENTS), "ecosystems": len(ECOSYSTEMS),
            "autonomy_levels": len(AUTONOMY_LEVELS), "lifecycle": len(LIFECYCLE),
            "advanced_tech": len(ADVANCED_TECH), "config_structure": len(CONFIG_STRUCTURE),
            "project_mapping": len(PROJECT_MAPPING), "summary": len(SUMMARY),
            "requirement_fields": len(REQUIREMENT_FIELDS), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an autonomous OS deployment, safety certification or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# Autonomous Systems OS reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied autonomous systems architecture inventory mapped to Aetherius architecture. **No autonomous deployment, safety certification, hardware capability or implementation completion claim is made.**", "",
          f"Sections: {v['sections']} · Architecture layers: {v['arch_layers']} · AS entries: {v['as_apps']} · Autonomy levels: {v['autonomy_levels']} · Lifecycle steps: {v['lifecycle']} · Settings entries: {v['settings_general']} · Existing ecosystems: {v['ecosystems']}", "",
          "## Section crosswalk", "", "| Ref ID | ASOS inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Architecture layers: {len(ARCH_LAYERS)}; AS application/service concepts: {len(AS_APPS)} across {len(AS_BLOCKS)} ranges; kernel mechanisms: {len(KERNEL_MECHANISMS)}; protocol categories: {len(PROTOCOLS)}",
           f"- Settings options: {len(SETTINGS_GENERAL)}; autonomy UI controls: {len(AUTONOMY_UI)}; device matrix rows: {len(DEVICE_MATRIX)}; additional device environments: {len(ADDITIONAL_ENVIRONMENTS)}",
           f"- Existing ecosystems: {len(ECOSYSTEMS)}; autonomy levels: {len(AUTONOMY_LEVELS)}; lifecycle steps: {len(LIFECYCLE)}; advanced/emerging capabilities: {len(ADVANCED_TECH)}; configuration tree entries: {len(CONFIG_STRUCTURE)}",
           f"- Project mappings: {len(PROJECT_MAPPING)}; summary metrics: {len(SUMMARY)}; requirement record fields: {len(REQUIREMENT_FIELDS)}", "",
           "## Key limitation notes", "",
           f"- Architecture: {ARCH_NOTE}", f"- AS entries: {AS_NOTE}", f"- Kernel: {KERNEL_NOTE}",
           f"- Autonomy UI: {AUTONOMY_UI_NOTE}", f"- Devices: {DEVICE_NOTE}", f"- Ecosystems: {ECOSYSTEM_NOTE}",
           f"- Autonomy levels: {AUTONOMY_LEVEL_NOTE}", f"- Lifecycle: {LIFECYCLE_NOTE}", "",
           "## Proposed AS-001–400 application/service catalogue", "", *[f"- {x}" for x in AS_APPS], "",
           "## Autonomy levels A0–A9", "", *[f"- {x}" for x in AUTONOMY_LEVELS], "",
           "## Universal autonomous execution lifecycle", "", *[f"- {x}" for x in LIFECYCLE], "",
           "## Existing reference ecosystems", "", ", ".join(ECOSYSTEMS), "",
           "## Integration with Aetherius OS and Genesis", "", "| Project | Responsibility |", "|---|---|"] + [f"| {a} | {b} |" for a, b in PROJECT_MAPPING] + ["", "## Requirement record fields", "", ", ".join(REQUIREMENT_FIELDS), "",
           "## Explicit limitations", "",
           "- No single existing autonomous OS contains every capability; this is a consolidated proposed reference architecture combining established, research-stage and proposed extensions.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (AI registry/protocol/agent simulation, hybrid memory, communication/mesh sim, governance/security tooling, IDE workspace, kernel/HAL sim) — not autonomy, robotics or OS parity.",
           "- AS-001–400 are provisional architectural capability identifiers, not existing installed apps or verified implementations or canonical requirement IDs.",
           "- High-impact financial, medical, legal, employment and physical-system decisions require appropriate authorisation, oversight and regulatory controls.",
           "- Mobile/browser environments cannot universally provide native privileges, persistent background execution or hardware access.",
           "- Safety-critical autonomy requires independent safety supervision, interlocks, emergency stop and runtime assurance outside agent control; higher autonomy never automatically grants greater permissions and system cannot authorise itself beyond assigned authority.",
           "- Quantum/ternary/neuromorphic/biohybrid/optical/active-inference research capabilities are experimental; no mathematical or performance claims.",
           "- All 30 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 canonical registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

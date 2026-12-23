"""IoT, Robotics and Machine Learning OS reference baseline.

Owner-supplied 16-layer cyber-physical OS architecture, 250 numbered app/engine
concepts (IOT-001–060, ROB-001–080, ML-001–080, SIM-001–030), protocols,
security/safety, settings, hardware and research inventory. Reference only.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

ARCH_LAYERS = _lines("""
16 User applications and intelligent workspaces
15 AI assistants, autonomous agents and orchestration
14 Machine learning, reasoning and cognition
13 Robotics, autonomy and motion planning
12 Simulation, digital twins and virtual environments
11 IoT automation and device management
10 Data processing, storage and knowledge systems
09 Cloud, edge and distributed computing
08 Communication protocols and networking
07 Security, identity and safety services
06 Middleware, APIs and interoperability
05 Application runtimes and virtualisation
04 Real-time execution and hardware abstraction
03 Kernel, scheduling and resource management
02 Firmware, bootloaders and device drivers
01 Physical hardware, sensors and actuators
""")
ARCH_NOTE = "Security, privacy, safety, observability, energy management and governance span every layer."

IOT_EMBEDDED_OS = _lines("""
Embedded Linux
Ubuntu Core
Raspberry Pi OS
Zephyr RTOS
FreeRTOS
Eclipse ThreadX
Apache NuttX
RIOT OS
Contiki-NG
TinyOS
Mbed OS
RT-Thread
QNX
VxWorks
INTEGRITY RTOS
Tizen
HarmonyOS / OpenHarmony
Android / AOSP
Windows IoT
BalenaOS
OpenWrt
Yocto Project
Buildroot
ESP-IDF
Arduino ecosystem
MicroPython
CircuitPython
Tock OS
seL4
Fuchsia / Zircon
""")
IOT_OS_NOTE = "Zephyr exemplifies modular embedded architecture with RT scheduling, drivers, memory protection and networking."

ROBOTICS_PLATFORMS = _lines("""
ROS
ROS 2
micro-ROS
ROS-Industrial
NVIDIA Isaac ROS
NVIDIA Isaac Lab
YARP
Orocos
OpenRTM-aist
MRPT
Drake
Robot Raconteur
Open-RMF
PX4
ArduPilot
Autoware
Apollo
MOOS-IvP
BehaviorTree.CPP
MoveIt 2
Navigation2
ros2_control
""")
ROBOTICS_NOTE = "ROS 2 is not a bootable OS; it supplies communication/modular components/tools/perception/navigation/simulation/control above underlying OS."

ML_ECOSYSTEMS = _lines("""
PyTorch
TensorFlow
Keras
JAX
Flax
Scikit-learn
XGBoost
LightGBM
CatBoost
Hugging Face
ONNX
ONNX Runtime
OpenVINO
TensorRT
Core ML
LiteRT
ExecuTorch
MLX
Apache TVM
MLIR
llama.cpp
Ollama
vLLM
SGLang
DeepSpeed
Megatron-LM
Ray
Kubeflow
MLflow
Edge Impulse
TinyML ecosystem
Apache Spark MLlib
NVIDIA NeMo
Google MediaPipe
""")
ML_ECOSYSTEM_NOTE = "MLflow/Kubeflow reference experiment tracking, model registries, reproducibility, deployment and scalable workflows."

KERNEL_MECHANISMS = _lines("""
Boot manager
Kernel architecture
Process manager
Real-time scheduler
Memory manager
Hardware abstraction
Interrupt manager
Driver manager
Power manager
Thermal manager
Storage manager
Filesystem manager
Network stack
Device tree manager
Firmware manager
Watchdog manager
Time manager
Virtualisation manager
Resource governor
Fault manager
Safety supervisor
""")

HARDWARE_CATEGORIES = _lines("""
CPUs
Microcontrollers
GPUs
NPUs
TPUs
DSPs
FPGAs
ASICs
SoCs
PLCs
Neuromorphic processors
Photonic processors
Ternary processors
Quantum processors
Sensor hubs
Motor controllers
Safety controllers
""")
HARDWARE_NOTE = "Experimental hardware accessed through capability-based adapters, not assumed interchangeable with conventional CPUs."

IOT_BLOCKS = [
("001-020", """
IoT Control Centre
Device Manager
Device Provisioning
Device Registry
Device Explorer
Device Group Manager
Device Health Monitor
Firmware Manager
OTA Update Centre
Hardware Inventory
Device Diagnostics
Sensor Manager
Actuator Manager
Gateway Manager
Edge Node Manager
Device Lifecycle Manager
Device Compatibility Centre
Remote Configuration
Device Backup
Device Certificate Manager
"""),
("021-045", """
Smart Home
Smart Lighting
Climate Control
Smart Energy
Smart Water
Smart Appliances
Home Security
Smart Garden
Smart Agriculture
Smart Building
Smart Factory
Smart City
Smart Transport
Smart Parking
Smart Waste
Smart Grid
Renewable Energy Manager
Environmental Monitor
Smart Healthcare
Smart Construction
Smart Warehouse
Smart Retail
Smart Laboratory
Smart Aquaculture
Smart Infrastructure
"""),
("046-060", """
Automation Studio
Rules Engine
Scene Manager
Schedule Manager
Trigger Manager
Notification Centre
Geofencing
Event Processing Studio
Workflow Designer
Automation Simulator
Automation Marketplace
Energy Optimisation Engine
Predictive Maintenance
Digital Twin Manager
IoT API Gateway
"""),
]
IOT_APPS: list[str] = []
for _r, _b in IOT_BLOCKS:
    IOT_APPS.extend(_lines(_b))
IOT_APPS = [f"IOT-{i:03d} {n}" for i, n in enumerate(IOT_APPS, 1)]
IOT_NOTE = "Existing references include Home Assistant, openHAB, Node-RED, ThingsBoard, EdgeX Foundry, Eclipse Kura/Ditto, ESPHome, AWS/Azure IoT. EdgeX separates device connectivity, core data, commands, config, scheduling, analytics, notifications."

PROTOCOLS = _lines("""
IPv4/IPv6/TCP/UDP/QUIC
HTTP/HTTPS/WebSocket/WebTransport
MQTT/MQTT-SN/CoAP/AMQP
DDS/RTPS/Zenoh/ROS interfaces
LwM2M/OMA-DM/SNMP
Matter/Thread/Zigbee/Z-Wave/HomeKit integrations
Wi-Fi/Bluetooth/BLE/Wi-Fi Direct
LoRaWAN/NB-IoT/LTE-M
4G/5G/private cellular
Satellite IoT/remote telemetry
OPC UA/Modbus/PROFINET/EtherNet-IP
EtherCAT/CANopen/TSN/Sercos
CAN/CAN FD/LIN/Automotive Ethernet
BACnet/KNX/DALI
IEC 61850/OpenADR/OCPP/SunSpec
I2C/SPI/UART/USB/PCIe
RFID/NFC/QR codes
UWB/GNSS/RTK
MAVLink/NMEA
RTSP/RTP/WebRTC/ONVIF
mDNS/DNS-SD/service registries
NTP/PTP/hardware timestamps
libp2p/mesh/delay-tolerant networking
SSH/VPN/WireGuard
Optical communication/underwater acoustic networking
""")
NETWORK_MECHANISMS = _lines("""
Bandwidth prioritisation
Quality of service
Message persistence
Retransmission
Network failover
Offline buffering
Congestion management
Device authentication
Network segmentation
""")

ROB_BLOCKS = [
("001-020", """
Robotics Control Centre
Robot Manager
Robot Builder
Robot Designer
Robot IDE
Robot Configuration Studio
Robot Model Editor
URDF Editor
SDF Editor
Robot Driver Manager
Robot Diagnostics
Robot Calibration Studio
Robot Maintenance
Robot Firmware Studio
Robot Package Manager
Robot Marketplace
Robot Documentation
Robot Testing Centre
Robot Digital Twin
Robot Deployment Manager
"""),
("021-040", """
Motion Control Studio
Joint Controller
Motor Controller
Servo Controller
Stepper Controller
Kinematics Engine
Dynamics Engine
Trajectory Planner
Path Planner
Collision Detection
Collision Avoidance
Manipulation Engine
Grasp Planning
Balance Controller
Gait Generator
Locomotion Engine
Force Feedback
Impedance Controller
Adaptive Controller
Whole-Body Controller
"""),
("041-060", """
Computer Vision
Object Detection
Object Tracking
Depth Estimation
Sensor Fusion
SLAM Engine
Mapping Studio
Localisation Engine
Navigation Studio
Terrain Analysis
LiDAR Processing
Radar Processing
Sonar Processing
IMU Processing
GNSS Manager
Semantic Mapping
Scene Understanding
Spatial Intelligence
Obstacle Prediction
Environmental Awareness
"""),
("061-080", """
Mission Planner
Task Planner
Behaviour Designer
Behaviour Tree Editor
State Machine Editor
Decision Engine
Robot Learning Studio
Learning from Demonstration
Reinforcement Learning
Skill Library
Fleet Manager
Swarm Coordinator
Multi-Robot Scheduler
Human-Robot Interaction
Teleoperation Centre
Robot Communication
Autonomous Charging
Recovery Engine
Safety Supervisor
Emergency Control
"""),
]
ROB_APPS: list[str] = []
for _r, _b in ROB_BLOCKS:
    ROB_APPS.extend(_lines(_b))
ROB_APPS = [f"ROB-{i:03d} {n}" for i, n in enumerate(ROB_APPS, 1)]

ROBOTICS_MODULES = _lines("""
Humanoid Robotics
Quadruped Robotics
Industrial Robotics
Collaborative Robotics
Mobile Robotics
Warehouse Robotics
Agricultural Robotics
Construction Robotics
Medical Robotics
Rehabilitation Robotics
Exoskeleton Systems
Prosthetic Systems
Domestic Robotics
Service Robotics
Aerial Robotics
Marine Robotics
Space Robotics
Autonomous Vehicles
Railway Robotics
Mining Robotics
Disaster Response Robotics
Soft Robotics
Modular Robotics
Micro-Robotics
Nano-Robotics
Biohybrid Robotics
Educational Robotics
Robotic Manufacturing
Laboratory Robotics
""")

ML_BLOCKS = [
("001-025", """
AI Control Centre
Dataset Manager
Data Collector
Data Importer
Data Cleaning Studio
Data Transformation
Data Annotation Studio
Image Annotation
Video Annotation
Audio Annotation
Text Annotation
Sensor Annotation
Point Cloud Annotation
Dataset Version Control
Data Quality Monitor
Data Provenance
Data Governance
Synthetic Data Studio
Data Augmentation
Feature Store
Data Explorer
Data Pipeline Designer
Privacy Processing
Data Validation
Dataset Marketplace
"""),
("026-055", """
Machine Learning Studio
Neural Network Designer
AI IDE
Notebook Studio
Model Builder
Model Trainer
Distributed Trainer
Hyperparameter Optimiser
AutoML Studio
Neural Architecture Search
Transfer Learning Studio
Fine-Tuning Studio
Tokeniser Studio
Embedding Studio
Reinforcement Learning Studio
Federated Learning Studio
Continual Learning Studio
Curriculum Learning
Self-Supervised Learning
Active Learning
Multimodal Training
Training Scheduler
Checkpoint Manager
Experiment Tracker
Training Visualiser
Gradient Inspector
Model Debugger
Distributed Compute Manager
Model Compression
Quantisation Studio
"""),
("056-080", """
Model Registry
Model Marketplace
Model Downloader
Model Converter
Model Compiler
Model Benchmark Centre
Model Evaluation
AI Safety Evaluator
Bias and Fairness Monitor
Explainability Studio
Adversarial Robustness Testing
Model Deployment
Inference Server
Local AI Runtime
Edge AI Runtime
Model Router
AI Gateway
Model Load Balancer
Model Performance Monitor
Model Drift Monitor
Model Rollback
Model Access Manager
AI Cost Manager
Model Energy Monitor
AI Audit Centre
"""),
]
ML_APPS: list[str] = []
for _r, _b in ML_BLOCKS:
    ML_APPS.extend(_lines(_b))
ML_APPS = [f"ML-{i:03d} {n}" for i, n in enumerate(ML_APPS, 1)]

ML_ALGORITHMS = _lines("""
Supervised learning
Unsupervised learning
Semi-supervised learning
Self-supervised learning
Reinforcement learning
Offline reinforcement learning
Imitation learning
Deep learning (CNN/RNN/LSTM/GRU/MLP)
Transformer architectures
State-space models
Mixture of experts
Generative AI (diffusion/GAN/VAE/autoregressive)
Graph neural networks
Bayesian learning
Evolutionary computing
Swarm intelligence
Symbolic AI
Neurosymbolic AI
Causal AI
Meta-learning
Continual learning
Federated learning
Multi-agent learning
Neuroevolution
Neuromorphic learning
Reservoir computing
Physics-informed learning
Scientific machine learning
World models
Vision-language-action models
Embodied intelligence
Quantum machine learning
Ternary machine learning
Hybrid intelligence
""")

AI_PERCEPTION = _lines("""
Language Engine
Speech Recognition
Speech Synthesis
Audio Intelligence
Vision Engine
OCR Engine
Multimodal Engine
Spatial Intelligence
Temporal Intelligence
Predictive Intelligence
Context Engine
Knowledge Engine
Reasoning Engine
Planning Engine
Decision Engine
Memory Engine
Semantic Memory
Procedural Memory
Retrieval Engine
Knowledge Graph
World Model
Goal Manager
Curiosity Engine
Self-Monitoring
Learning Engine
Reflection Engine
Creativity Engine
Human Interaction Engine
Ethical Policy Engine
Uncertainty Engine
Cognitive Orchestrator
""")
COGNITION_NOTE = "Functional engineering modules; inclusion does not establish machine consciousness, human-equivalent cognition or AGI."

SIM_ENGINES = _lines("""
Gazebo
Webots
CoppeliaSim
NVIDIA Isaac Sim
MuJoCo
PyBullet
Drake
SOFA
Project Chrono
CARLA
SUMO
FlightGear
JSBSim
Unreal Engine
Unity
Godot
O3DE
Blender
OpenModelica
MATLAB / Simulink
""")
SIM_BLOCKS = [("001-030", """
Simulation Studio
Digital Twin Studio
Virtual Robot Builder
Virtual Sensor Studio
Virtual Environment Builder
Physics Engine
Fluid Simulation
Thermal Simulation
Electrical Simulation
Electromagnetic Simulation
Structural Simulation
Soft Body Simulation
Human Simulation
Weather Simulation
Sensor Noise Simulator
Fault Injection Studio
Scenario Generator
Synthetic Data Generator
Domain Randomisation
Sim-to-Real Studio
Real-to-Sim Studio
Hardware-in-the-Loop
Software-in-the-Loop
Model-in-the-Loop
Multi-Robot Simulator
Factory Simulator
Smart City Simulator
Network Simulator
Replay Studio
Simulation Validation
""")]
SIM_APPS: list[str] = []
for _r, _b in SIM_BLOCKS:
    SIM_APPS.extend(_lines(_b))
SIM_APPS = [f"SIM-{i:03d} {n}" for i, n in enumerate(SIM_APPS, 1)]
SIM_NOTE = "Gazebo/ROS 2 demonstrate simulated robot message exchange with control/visualisation systems using standard robotics interfaces."

SENSORS_ACTUATORS = _lines("""
Visual sensors
Spatial sensors
Motion sensors
Position sensors
Environmental sensors
Chemical sensors
Biological sensors
Mechanical sensors
Tactile sensors
Acoustic sensors
Electrical sensors
Radiation sensors
Motors
Linear actuators
Soft actuators
Grippers
Haptic devices
Fluid actuators
Thermal actuators
Optical actuators
Energy systems
""")
SENSOR_NOTE = "Sensors expose units/calibration/sampling/uncertainty/timestamps/health/permissions; actuators expose limits/feedback/safety state/authorised control/fault handling."

EMBEDDED_DEV = _lines("""
Embedded IDE
Microcontroller Programmer
Embedded Debugger
Electronics Design Studio
Circuit Simulator
PCB Designer
FPGA Studio
HDL Simulator
Logic Analyser
Oscilloscope
Serial Monitor
Bus Analyser
Firmware Builder
Bootloader Studio
Hardware Test Studio
Component Library
Bill of Materials Manager
Schematic Editor
Wiring Designer
Pin Configuration
Power Budget Calculator
Battery Management Studio
Signal Processing Studio
RF Design Studio
Device Emulator
""")

INDUSTRIAL_APPS = _lines("""
PLC Programming Studio
Ladder Logic Editor
Structured Text Editor
Function Block Editor
Sequential Function Chart
SCADA Control Centre
HMI Designer
DCS Manager
MES Manager
Manufacturing Analytics
Quality Control
Machine Vision
Predictive Maintenance
Industrial Historian
Asset Management
Process Control
Industrial Scheduling
CNC Integration
Additive Manufacturing
Robotic Assembly
Material Handling
Industrial Safety
Energy Management
Supply Chain Integration
Industrial Digital Twin
""")

EDGE_CLOUD = _lines("""
Edge Compute Manager
Cloud Control Centre
Cluster Manager
Container Manager
Kubernetes Manager
Lightweight Cluster Manager
Virtual Machine Manager
Serverless Runtime
Workload Scheduler
Distributed Task Queue
GPU Scheduler
Compute Marketplace
Edge AI Scheduler
Cloud AI Scheduler
Offline Execution Manager
Synchronisation Engine
Distributed Storage
Service Discovery
Service Mesh
API Gateway
Message Broker
Event Bus
Stream Processor
Load Balancer
Failover Manager
Disaster Recovery
Resource Quota Manager
Compute Cost Manager
Energy-Aware Scheduler
Remote Worker Manager
""")
EDGE_NOTE = "References: Docker/Podman/Kubernetes/K3s/containerd/KubeEdge/Ray/Dask/Kafka/NATS/RabbitMQ/WebAssembly runtimes."

STORAGE_TYPES = _lines("""
Relational database
Document database
Time-series database
Vector database
Graph database
Key-value storage
Object storage
Distributed filesystem
Analytical database
Data lake
Lakehouse
Model storage
Sensor data storage
Robotics recordings
Event storage
Knowledge storage
Memory storage
Configuration storage
Secret storage
Backup storage
""")

SECURITY_SAFETY = _lines("""
Security Control Centre
Identity Manager
Access Control
Device Trust Manager
Certificate Authority
Key Vault
Secrets Manager
Hardware Security
Secure Boot
Firmware Signing
Application Signing
Model Signing
Network Firewall
Network Segmentation
Intrusion Detection
Endpoint Protection
Vulnerability Scanner
Dependency Scanner
SBOM Manager
AI Security Monitor
Prompt Injection Protection
Model Integrity Monitor
Data Poisoning Detection
Privacy Manager
Camera and Microphone Permissions
Geolocation Permissions
Remote Access Manager
Audit Log
Incident Response
Emergency Isolation
Safety Interlock Manager
Emergency Stop
Dead-Man Control
Safety Zone Manager
Force and Speed Limits
Collision Safety
Functional Safety Manager
Human Approval Gateway
AI Capability Governor
Secure Decommissioning
""")
SAFETY_NOTE = "Applicable standards may include IEC 61508, IEC 62443, ISO 10218, ISO/TS 15066, ISO 13849, ISO 12100, ISO 26262, ISO/SAE 21434, ISO 14971 and privacy regulations. Safety-critical physical control must not depend solely on LLM/cloud/general AI agent."

SETTINGS_CATEGORIES = _lines("""
General
Appearance
User accounts
Device settings
Hardware settings
Kernel settings
Real-time settings
Network settings
Bluetooth settings
Cellular settings
IoT settings
MQTT settings
DDS settings
Industrial settings
Sensor settings
Camera settings
Audio settings
LiDAR settings
Motor settings
Joint settings
Robot settings
Navigation settings
Safety settings
Automation settings
AI settings
Training settings
Inference settings
Tokeniser settings
Dataset settings
Memory settings
Agent settings
Model routing
Learning settings
Compute settings
Cloud settings
Edge settings
Offline settings
Storage settings
Database settings
Synchronisation settings
Backup settings
Update settings
Developer settings
Simulation settings
Digital twin settings
Security settings
Privacy settings
Energy settings
Thermal settings
Budget settings
Notification settings
Compliance settings
Accessibility settings
Family settings
Recovery settings
""")

DEVICE_MATRIX = _lines("""
IoT dashboard | Full | Full | Full
Smart home | Full | Full | Full
Device configuration | Full | Full | Full
Robot monitoring | Full | Full | Full
Remote robot control | Supported | Supported | Supported
Visual programming | Full | Full | Simplified
Code development | Full | Local/remote | Local/remote
Electronics design | Full | Adapted | Viewer/basic
Robotics simulation | Full | Local/remote | Lightweight/remote
AI inference | Full | Hardware dependent | Hardware dependent
Large-model training | Local/remote | Primarily remote | Primarily remote
Dataset annotation | Full | Full | Adapted
Digital twins | Full | Full | Adapted
Firmware development | Full | Local/remote | Limited/remote
Kernel configuration | Supported | Platform dependent | Platform dependent
Industrial HMI | Full | Full | Adapted
Security monitoring | Full | Full | Full
Voice assistant | Full | Full | Full
AR robotics interfaces | Hardware dependent | Supported devices | Supported devices
Offline operation | Supported | Supported | Supported
""")
DEVICE_NOTE = "iPadOS/standard Android restrict low-level hardware, background execution, virtualisation and deterministic real-time control; dedicated edge controllers execute those workloads while mobile/tablet provide secure interfaces."

ADVANCED_TECH = _lines("""
TinyML
Edge AI
Federated learning
Neuromorphic computing
Spiking neural networks
Event-based vision
Vision-language-action models
Robot foundation models
World models
Continual learning
Lifelong robot learning
Autonomous scientific discovery
Self-supervised robotics
Soft robotics
Artificial muscles
Artificial skin
Brain-computer interfaces
Biohybrid computing
DNA computing
Organoid intelligence
Photonic AI
Memristor computing
Analog AI
Ternary neural networks
Quantum machine learning
Quantum sensing
Molecular robotics
Self-reconfiguring robots
Swarm robotics
Self-healing materials
Energy harvesting IoT
Battery-free IoT
Semantic communication
Ambient intelligence
Spatial computing
6G IoT integration
Autonomous digital twins
""")
ADVANCED_NOTE = "Maturity varies substantially; experimental capabilities require separate validation before production integration."

MISSED_MECHANISMS = _lines("""
Universal capability registry
Device-independent skill format
Semantic device discovery
Hardware compatibility negotiation
Automatic unit conversion
Coordinate frame management
Time synchronisation
Uncertainty propagation
Physical action transaction manager
Command idempotency
Command expiry
Stale-state detection
Independent safety verification
Simulation-first execution
Human takeover
Graceful degradation
Network partition handling
Device ownership transfer
Device end-of-life management
Component repair registry
Spare-parts prediction
Carbon accounting
Water consumption accounting
Hardware recycling
Model energy benchmarking
AI learning provenance
Model licence enforcement
Reproducible experimentation
Negative results registry
Automated regression testing
Independent acceptance testing
Data sovereignty
Cryptographic agility
Post-quantum security
Multi-agent permission boundaries
Capability revocation
Physical-digital identity
Tamper-evident operational records
Continuous improvement engine
""")

INTEGRATION_ARCH = _lines("""
Aetherius OS unified operating system/application ecosystem
Aetherius ONE AI orchestration/user interaction/agents/authorised task management
Genesis Organism
Genesis Model
Genesis Human
Agent Bridge secure tools/devices/protocols/permissions/execution
IoT Engine
Robotics Engine
Machine Learning Engine
Simulation Engine
Industrial Engine
Edge Compute Engine
Hardware abstraction and independent safety control
Real-time controllers/drivers/firmware/physical hardware
Processors/Sensors/Robots/IoT devices/Factories/Compute nodes
""")
APP_FAMILIES = _lines("""
Aetherius Things
Aetherius Robotics
Aetherius Intelligence
Aetherius Simulation
Aetherius Twin
Aetherius Automation
Aetherius Industrial
Aetherius Edge
Aetherius Electronics
Aetherius Sensors
Aetherius Motion
Aetherius Fleet
Aetherius Data
Aetherius Models
Aetherius Research
Aetherius Compute
Aetherius Connect
Aetherius Safety
Aetherius Energy
Aetherius Diagnostics
Aetherius Store
Aetherius Settings
Aetherius ONE
Agent Bridge
Genesis
""")
APP_FAMILIES_NOTE = "Working architectural names, not existing implemented applications."

TECH_STACK = _lines("""
General-purpose kernel: Linux
Real-time Linux: PREEMPT_RT
Embedded kernel: Zephyr/FreeRTOS
High-assurance isolation: seL4 where appropriate
Systems programming: Rust/C/C++
Scientific programming: Python/Julia
Mobile development: Swift/Kotlin
Cross-platform UI: Flutter/Qt/native
Web workspace: TypeScript/WebAssembly/WebGPU
Robotics middleware: ROS 2/micro-ROS
Robotics control: ros2_control
Robot navigation: Navigation2
Robot manipulation: MoveIt 2
IoT middleware: EdgeX Foundry
Smart home: Matter/Home Assistant integrations
IoT messaging: MQTT/CoAP
Industrial communication: OPC UA/EtherCAT
Robotics communication: DDS/Zenoh
Machine learning: PyTorch/JAX
Portable AI inference: ONNX Runtime
Embedded AI: LiteRT Micro/ExecuTorch
Local language models: llama.cpp-compatible runtimes
Model management: MLflow
Distributed training: Ray/PyTorch distributed
Simulation: Gazebo/MuJoCo
Digital twin representation: Asset Administration Shell/OpenUSD where appropriate
Computer vision: OpenCV
Numerical computing: NumPy/SciPy
Primary database: PostgreSQL
Local database: SQLite
Vector storage: pgvector/Qdrant
Time-series storage: TimescaleDB/InfluxDB
Distributed messaging: NATS/MQTT
Container runtime: containerd/Podman
Cluster orchestration: Kubernetes/K3s
Observability: OpenTelemetry/Prometheus/Grafana
Policy enforcement: Open Policy Agent
Secure networking: TLS/WireGuard
Software supply chain: Sigstore/SPDX/CycloneDX
""")
STACK_NOTE = "Candidate integrations, not mandatory dependencies; alternatives should remain interchangeable where practical."

EXECUTION_LOOP = _lines("""
1 Sense
2 Validate
3 Perceive
4 Understand
5 Predict
6 Plan
7 Simulate
8 Authorise
9 Execute
10 Observe
11 Verify
12 Learn and improve
""")
LOOP_NOTE = "Operates alongside Autonomous Engineering and Continuous Improvement Protocol v2.0; learning/improvement subject to verification, resource governance, security and authorisation, not unrestricted self-modification."

RESOURCES = _lines("""
ROS 2 docs
ROS 2 Control docs
Gazebo docs
MoveIt docs
Navigation2 docs
EdgeX Foundry docs
Zephyr docs
FreeRTOS docs
Home Assistant docs
MQTT docs
OPC Foundation
PyTorch
TensorFlow
Hugging Face docs
ONNX
MLflow
Kubeflow
PX4 docs
ArduPilot docs
OpenCV
Open-RMF docs
Kubernetes docs
KiCad docs
""")

SUMMARY = _lines("""
Numbered IoT applications: 60
Numbered robotics applications: 80
Numbered machine learning applications: 80
Numbered simulation applications: 30
Total explicitly numbered entries: 250
""")

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("IRM-01", "Master operating-system architecture (16 layers)", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-02", "Existing operating systems, platforms and ecosystems", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IRM-03", "Kernel and low-level operating-system mechanisms", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("IRM-04", "Hardware and processor architecture support", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("IRM-05", "IoT application suite (IOT-001–060)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-06", "Communication protocols and networking", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("IRM-07", "Robotics application suite (ROB-001–080)", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-08", "Robotics specialisation modules", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-09", "Machine learning application suite (ML-001–080)", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PROPOSED_EXTENSION"),
    ("IRM-10", "Machine learning algorithms and intelligence mechanisms", "aetherius_one_ai_intelligence", "AI", "Genesis-Model", "REFERENCE_BASELINE_ONLY"),
    ("IRM-11", "Artificial intelligence perception and cognition", "aetherius_one_ai_intelligence", "AI", "Genesis-Model", "PROPOSED_EXTENSION"),
    ("IRM-12", "Simulation, digital twins and virtual environments (SIM-001–030)", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("IRM-13", "Sensor and actuator ecosystem", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-14", "Embedded development and electronics applications", "development_environment", "IDE", "IDE-Workspace", "PROPOSED_EXTENSION"),
    ("IRM-15", "Industrial automation and manufacturing", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-16", "Edge, cloud and distributed computing", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-17", "Database, memory and storage systems", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IRM-18", "Security, privacy and physical safety", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("IRM-19", "Complete settings and configuration inventory", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-20", "Desktop, tablet and mobile application architecture", "ui_ux", "UI", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IRM-21", "Advanced technologies and emerging research", "development_environment", "QA", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-22", "Additional mechanisms frequently missed", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-23", "Proposed integration into Aetherius OS", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-24", "Recommended foundational technology stack", "development_environment", "IDE", "IDE-Workspace", "REFERENCE_BASELINE_ONLY"),
    ("IRM-25", "Universal physical and digital execution loop", "system_services", "SYS", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IRM-26", "Primary technical reference libraries", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IRM-27", "Overall architecture inventory summary", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 27 or len(set(ids)) != 27:
        problems.append("expected 27 unique IoT/Robotics/ML sections")
    if len(ARCH_LAYERS) != 16:
        problems.append(f"expected 16 architecture layers, got {len(ARCH_LAYERS)}")
    if len(IOT_APPS) != 60:
        problems.append(f"expected 60 IOT apps, got {len(IOT_APPS)}")
    if len(ROB_APPS) != 80:
        problems.append(f"expected 80 ROB apps, got {len(ROB_APPS)}")
    if len(ML_APPS) != 80:
        problems.append(f"expected 80 ML apps, got {len(ML_APPS)}")
    if len(SIM_APPS) != 30:
        problems.append(f"expected 30 SIM apps, got {len(SIM_APPS)}")
    if len(RESOURCES) != 23:
        problems.append(f"expected 23 resources, got {len(RESOURCES)}")
    if len(APP_FAMILIES) != 25:
        problems.append(f"expected 25 app families, got {len(APP_FAMILIES)}")
    if len(EXECUTION_LOOP) != 12:
        problems.append(f"expected 12 loop steps, got {len(EXECUTION_LOOP)}")
    for name, coll in [("architecture layers", ARCH_LAYERS), ("IOT OS", IOT_EMBEDDED_OS),
                       ("robotics platforms", ROBOTICS_PLATFORMS), ("ML ecosystems", ML_ECOSYSTEMS),
                       ("kernel mechanisms", KERNEL_MECHANISMS), ("hardware categories", HARDWARE_CATEGORIES),
                       ("IoT apps", IOT_APPS), ("protocols", PROTOCOLS), ("network mechanisms", NETWORK_MECHANISMS),
                       ("robotics apps", ROB_APPS), ("robotics modules", ROBOTICS_MODULES), ("ML apps", ML_APPS),
                       ("ML algorithms", ML_ALGORITHMS), ("AI perception", AI_PERCEPTION),
                       ("sim engines", SIM_ENGINES), ("sim apps", SIM_APPS),
                       ("sensors/actuators", SENSORS_ACTUATORS), ("embedded dev", EMBEDDED_DEV),
                       ("industrial apps", INDUSTRIAL_APPS), ("edge/cloud", EDGE_CLOUD),
                       ("storage types", STORAGE_TYPES), ("security/safety", SECURITY_SAFETY),
                       ("settings categories", SETTINGS_CATEGORIES), ("device matrix", DEVICE_MATRIX),
                       ("advanced tech", ADVANCED_TECH), ("missed mechanisms", MISSED_MECHANISMS),
                       ("integration arch", INTEGRATION_ARCH), ("app families", APP_FAMILIES),
                       ("tech stack", TECH_STACK), ("execution loop", EXECUTION_LOOP),
                       ("resources", RESOURCES), ("summary", SUMMARY)]:
        if not coll:
            problems.append(f"empty {name}")
    for listname, coll, prefix, count in [("IOT", IOT_APPS, "IOT", 60), ("ROB", ROB_APPS, "ROB", 80),
                                           ("ML", ML_APPS, "ML", 80), ("SIM", SIM_APPS, "SIM", 30)]:
        if [x.split()[0] for x in coll] != [f"{prefix}-{i:03d}" for i in range(1, count + 1)]:
            problems.append(f"{listname} IDs out of order")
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
    return {"sections": len(SECTIONS), "arch_layers": len(ARCH_LAYERS), "iot_os": len(IOT_EMBEDDED_OS),
            "robotics_platforms": len(ROBOTICS_PLATFORMS), "ml_ecosystems": len(ML_ECOSYSTEMS),
            "kernel_mechanisms": len(KERNEL_MECHANISMS), "hardware_categories": len(HARDWARE_CATEGORIES),
            "iot_apps": len(IOT_APPS), "protocols": len(PROTOCOLS), "network_mechanisms": len(NETWORK_MECHANISMS),
            "rob_apps": len(ROB_APPS), "robotics_modules": len(ROBOTICS_MODULES), "ml_apps": len(ML_APPS),
            "ml_algorithms": len(ML_ALGORITHMS), "ai_perception": len(AI_PERCEPTION),
            "sim_engines": len(SIM_ENGINES), "sim_apps": len(SIM_APPS),
            "sensors_actuators": len(SENSORS_ACTUATORS), "embedded_dev": len(EMBEDDED_DEV),
            "industrial_apps": len(INDUSTRIAL_APPS), "edge_cloud": len(EDGE_CLOUD),
            "storage_types": len(STORAGE_TYPES), "security_safety": len(SECURITY_SAFETY),
            "settings_categories": len(SETTINGS_CATEGORIES), "device_matrix": len(DEVICE_MATRIX),
            "advanced_tech": len(ADVANCED_TECH), "missed_mechanisms": len(MISSED_MECHANISMS),
            "integration_arch": len(INTEGRATION_ARCH), "app_families": len(APP_FAMILIES),
            "tech_stack": len(TECH_STACK), "execution_loop": len(EXECUTION_LOOP),
            "resources": len(RESOURCES), "summary": len(SUMMARY), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an IoT/robotics/ML deployment, safety certification or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# IoT, Robotics and Machine Learning OS reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied cyber-physical/IoT/robotics/ML OS inventory mapped to Aetherius architecture. **No deployment, hardware compatibility, safety certification or implementation completion claim is made.**", "",
          f"Sections: {v['sections']} · Architecture layers: {v['arch_layers']} · Numbered apps: {v['iot_apps'] + v['rob_apps'] + v['ml_apps'] + v['sim_apps']} (IOT {v['iot_apps']}, ROB {v['rob_apps']}, ML {v['ml_apps']}, SIM {v['sim_apps']}) · Settings categories: {v['settings_categories']} · App families: {v['app_families']}", "",
          "## Section crosswalk", "", "| Ref ID | Inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Architecture layers: {len(ARCH_LAYERS)}; IoT/embedded OS refs: {len(IOT_EMBEDDED_OS)}; robotics platforms: {len(ROBOTICS_PLATFORMS)}; ML ecosystems: {len(ML_ECOSYSTEMS)}",
           f"- Kernel mechanisms: {len(KERNEL_MECHANISMS)}; hardware categories: {len(HARDWARE_CATEGORIES)}; IoT apps: {len(IOT_APPS)}; protocols: {len(PROTOCOLS)}; network mechanisms: {len(NETWORK_MECHANISMS)}",
           f"- Robotics apps: {len(ROB_APPS)}; robotics specialisation modules: {len(ROBOTICS_MODULES)}; ML apps: {len(ML_APPS)}; ML algorithms/mechanisms: {len(ML_ALGORITHMS)}; perception/cognition engines: {len(AI_PERCEPTION)}",
           f"- Simulation engines: {len(SIM_ENGINES)}; SIM apps: {len(SIM_APPS)}; sensor/actuator categories: {len(SENSORS_ACTUATORS)}; embedded/electronics apps: {len(EMBEDDED_DEV)}; industrial apps: {len(INDUSTRIAL_APPS)}",
           f"- Edge/cloud services: {len(EDGE_CLOUD)}; storage types: {len(STORAGE_TYPES)}; security/safety mechanisms: {len(SECURITY_SAFETY)}; settings categories: {len(SETTINGS_CATEGORIES)}; device matrix rows: {len(DEVICE_MATRIX)}",
           f"- Advanced/research technologies: {len(ADVANCED_TECH)}; frequently missed mechanisms: {len(MISSED_MECHANISMS)}; integration entries: {len(INTEGRATION_ARCH)}; app families: {len(APP_FAMILIES)}; tech-stack entries: {len(TECH_STACK)}; execution loop steps: {len(EXECUTION_LOOP)}; resources: {len(RESOURCES)}", "",
           "## Key limitation notes", "",
           f"- Architecture: {ARCH_NOTE}", f"- IoT OS: {IOT_OS_NOTE}", f"- Robotics: {ROBOTICS_NOTE}",
           f"- ML ecosystem: {ML_ECOSYSTEM_NOTE}", f"- Hardware: {HARDWARE_NOTE}", f"- IoT: {IOT_NOTE}",
           f"- Cognition: {COGNITION_NOTE}", f"- Simulation: {SIM_NOTE}", f"- Sensors/actuators: {SENSOR_NOTE}",
           f"- Edge/cloud: {EDGE_NOTE}", f"- Safety: {SAFETY_NOTE}", f"- Devices: {DEVICE_NOTE}",
           f"- Advanced: {ADVANCED_NOTE}", f"- App families: {APP_FAMILIES_NOTE}", f"- Stack: {STACK_NOTE}",
           f"- Loop: {LOOP_NOTE}", "",
           "## Architecture layers", "", *[f"- {x}" for x in ARCH_LAYERS], "",
           "## IOT-001–060 applications", "", *[f"- {x}" for x in IOT_APPS], "",
           "## ROB-001–080 applications", "", *[f"- {x}" for x in ROB_APPS], "",
           "## ML-001–080 applications", "", *[f"- {x}" for x in ML_APPS], "",
           "## SIM-001–030 applications", "", *[f"- {x}" for x in SIM_APPS], "",
           "## Universal physical and digital execution loop", "", *[f"- {x}" for x in EXECUTION_LOOP], "",
           "## Proposed Aetherius application families", "", ", ".join(APP_FAMILIES), "",
           "## Explicit limitations", "",
           "- No single established OS contains every IoT/robotics/ML capability; this is a consolidated proposed reference architecture, not a commercial product claim.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL sim, network/communication sim, governance/security tooling) — not real-time, robotics, IoT or ML parity.",
           "- IOT/ROB/ML/SIM IDs are provisional inventory identifiers, not existing canonical requirements or 250 implemented apps.",
           "- Hardware compatibility, licensing, real-time performance and safety certification require individual verification.",
           "- Safety-critical physical control must not depend solely on a language model, cloud connection or general-purpose AI agent; independent safety controls, interlocks, emergency stop and dead-man control remain authoritative.",
           "- Cognition modules are functional engineering modules; no machine consciousness, human-equivalent cognition or AGI is claimed.",
           "- Experimental quantum/ternary/neuromorphic/biohybrid/organoid/photonic technologies are research; no performance claims.",
           "- All 27 sections remain L0 reference items until implemented/tested/independently verified; L0 seeding blocks release; 620/620 registry unchanged."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

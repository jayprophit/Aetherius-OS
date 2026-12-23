"""IBM operating-system and technology ecosystem reference baseline.

Owner-supplied IBM enterprise/mainframe/cloud/AI/quantum/research inventory.
Mapped as reference only; no IBM parity or implementation claim.
"""
from __future__ import annotations

from collections import Counter
from typing import Any

from tools.architecture_registry import NAMESPACE_LAYERS, LAYERS

def _lines(text: str) -> list[str]:
    return [line.strip() for line in text.strip().splitlines() if line.strip()]

ENTERPRISE_OS = _lines("""
IBM z/OS
IBM z/VM
IBM z/TPF
IBM i
IBM AIX
Linux on IBM Z
LinuxONE
Linux on IBM Power
Red Hat Enterprise Linux
Red Hat Enterprise Linux CoreOS
Fedora Workstation
Fedora Server
Fedora CoreOS
CentOS Stream
Red Hat OpenShift
Red Hat OpenShift Virtualization
""")

HISTORICAL_OS = _lines("""
IBM OS/2
OS/2 Warp
OS/2 Workplace Shell
IBM PC DOS
IBM TopView
IBM OS/360
IBM OS/370
IBM OS/390
IBM MVS
IBM MVT
IBM MFT
IBM SVS
IBM VM/CMS
IBM CP/CMS
IBM VM/370
IBM VSE
IBM z/VSE
IBM DOS/360
IBM DOS/VSE
IBM TSS/360
IBM OS/400
IBM i5/OS
IBM System/38 CPF
IBM System/36 SSP
IBM Workplace OS
IBM Microkernel
IBM K42 research operating system
IBM Blue Gene Compute Node Kernel
IBM SOM — System Object Model
IBM DSOM — Distributed System Object Model
IBM Taligent collaboration technologies
IBM JFS — Journaled File System
""")

KERNEL_MECHANISMS = _lines("""
Process management
Thread management
CPU scheduling
Workload management
Virtual memory
Demand paging
Memory protection
Shared memory
NUMA management
Interrupt handling
System calls
IPC
Device drivers
I/O scheduling
Kernel extensions
Kernel diagnostics
Kernel tracing
Resource accounting
Fault containment
Hardware error recovery
Privilege separation
Transaction processing
System checkpoints
Time synchronisation
""")

IBM_ARCH_MECHANISMS = _lines("""
PR/SM
LPAR
PowerVM
Power Hypervisor
z/Architecture
POWER ISA
Machine Interface
Licensed Internal Code
Single-Level Storage
Parallel Sysplex
Coupling Facility
Workload Manager — WLM
System Management Facilities — SMF
Resource Measurement Facility — RMF
Hardware Management Console — HMC
Dynamic LPAR
Simultaneous multithreading
Live Partition Mobility
Channel subsystem
System Assist Processors
Integrated Facility for Linux
z Integrated Information Processor
Processor Resource/System Manager
""")

ARCHITECTURE_HIERARCHY = _lines("""
User interfaces (Desktop/Tablet/Mobile/Browser/Terminal/APIs)
Enterprise applications (Business/Finance/Engineering/Analytics/Collaboration)
Artificial intelligence and automation (Watsonx/Granite/Agents/Decision engines)
Middleware and integration (Messaging/APIs/Events/Transactions/Databases)
Cloud orchestration (Kubernetes/OpenShift)
Virtualisation (PowerVM/z/VM/KVM)
Operating systems (z/OS/IBM i/AIX/Linux/RHEL)
Kernel, firmware and hardware abstraction
Physical computing infrastructure (Mainframes/POWER/x86/Storage/Accelerators/Quantum services)
""")
ARCHITECTURE_NOTE = "Security, identity, governance, observability and resource management span all layers; quantum is accessed through specialised hybrid workflows rather than a conventional kernel."

APPS_INTERFACES = _lines("""
IBM MaaS360
MaaS360 Secure Mail
MaaS360 Secure Browser
MaaS360 Secure Docs
MaaS360 Secure Editor
MaaS360 App Catalog
MaaS360 Content Suite
MaaS360 Productivity Suite
IBM Maximo Mobile
IBM Cognos Analytics
IBM Planning Analytics Workspace
IBM Verify
IBM Aspera Connect
IBM Aspera Drive
IBM SPSS Statistics
IBM SPSS Modeler
IBM i Access Client Solutions
IBM Personal Communications
IBM Host On-Demand
IBM Explorer for z/OS
IBM Developer for z/OS
IBM Engineering Workflow Management
IBM Engineering Requirements Management DOORS
IBM Engineering Test Management
IBM Quantum Platform
IBM Cloud Console
IBM Storage management consoles
IBM Navigator for i
IBM z/OSMF
IBM Hardware Management Console
IBM Blueworks Live
IBM Envizi
IBM OpenPages
""")

AI_PORTFOLIO = _lines("""
IBM watsonx
watsonx.ai
watsonx.data
watsonx.governance
watsonx Assistant
watsonx Orchestrate
watsonx Code Assistant
watsonx Assistant for Z
IBM Bob
IBM Granite
Granite Code
Granite Vision
Granite Guardian
Granite Speech
IBM BeeAI
BeeAI Framework
IBM AI FactSheets
IBM AI Fairness 360
IBM AI Explainability 360
IBM Adversarial Robustness Toolbox
IBM Deep Search
IBM Watson Discovery
IBM Speech to Text
IBM Text to Speech
IBM Natural Language Understanding
IBM Maximo Visual Inspection
IBM AutoAI
IBM InstructLab
IBM Docling
IBM Data Prep Kit
""")

AI_MECHANISMS = _lines("""
AI agents
Multi-agent systems
Model management
Model routing
Training
Knowledge (RAG/embeddings/semantic retrieval/document ingestion)
AI security
Governance
Explainability
Responsible AI
AI monitoring
Automation
Multimodal AI
Resource optimisation
AI lifecycle
""")

CLOUD_SERVICES = _lines("""
IBM Cloud
IBM Cloud Virtual Servers
IBM Cloud Bare Metal Servers
IBM Cloud Kubernetes Service
Red Hat OpenShift on IBM Cloud
IBM Cloud Code Engine
IBM Power Virtual Server
IBM Cloud VPC
IBM Cloud Object Storage
IBM Cloud Block Storage
IBM Cloud File Storage
IBM Cloud Container Registry
IBM Cloud Internet Services
IBM Cloud Direct Link
IBM Cloud Transit Gateway
IBM Cloud Load Balancer
IBM Cloud DNS Services
IBM Cloud Secrets Manager
IBM Cloud Key Protect
IBM Hyper Protect Crypto Services
IBM Cloud Monitoring
IBM Cloud Logs
IBM Cloud Activity Tracker
IBM Cloud Schematics
IBM Cloud Satellite
IBM Cloud Continuous Delivery
IBM Cloud IAM
""")

RED_HAT = _lines("""
Red Hat Enterprise Linux
Red Hat OpenShift
OpenShift Virtualization
OpenShift AI
OpenShift GitOps
OpenShift Pipelines
OpenShift Service Mesh
OpenShift Data Foundation
Red Hat Advanced Cluster Management
Red Hat Advanced Cluster Security
Red Hat Ansible Automation Platform
Red Hat Satellite
Red Hat Insights
Red Hat Quay
Red Hat Developer Hub
Red Hat Build of Keycloak
Red Hat AMQ
Red Hat Fuse
Red Hat 3scale
Red Hat JBoss EAP
Red Hat Decision Manager
Red Hat Process Automation Manager
Red Hat OpenStack Platform
Red Hat OpenStack Services on OpenShift
Podman
Buildah
Skopeo
CRI-O
KubeVirt
Cockpit
OSTree
rpm-ostree
bootc
""")
RED_HAT_NOTE = "Includes community technologies associated with Red Hat, not exclusively IBM-owned software."

HASHICORP = _lines("""
Terraform
Vault
Consul
Nomad
Packer
Boundary
Vagrant
HCP
Sentinel
""")
INFRA_MECHANISMS = _lines("""
Declarative infrastructure
Automated provisioning
Infrastructure state management
Configuration drift detection
Dynamic secrets
Temporary credentials
Automated credential rotation
Machine identity
Service discovery
Secure service-to-service communication
Workload scheduling
Policy enforcement
Reproducible machine images
Remote execution
Zero-trust access
Infrastructure lifecycle management
""")

VIRTUALISATION = _lines("""
IBM z/VM
IBM PowerVM
IBM PowerVC
IBM PowerVM VIOS
IBM PowerVM NovaLink
IBM PowerHA
IBM PowerSC
KVM
QEMU
Kubernetes
OpenShift
Podman
LPAR
""")
VIRT_MECHANISMS = _lines("""
Hardware-assisted virtualisation
Virtual CPU allocation
Virtual memory allocation
Virtual GPU access
Virtual storage
Virtual networking
Nested virtualisation
Container isolation
Resource quotas
Dynamic resource allocation
Virtual machine snapshots
Virtual machine cloning
Live migration
Workload migration
Hardware passthrough
Virtual machine templates
Guest operating system management
Virtual machine monitoring
Multi-tenant isolation
Distributed workload execution
Automatic scaling
High-availability clusters
Disaster recovery
Sandboxed execution
""")

DATABASES = _lines("""
IBM Db2
Db2 for z/OS
Db2 for i
IBM Db2 Warehouse
IBM Informix
IBM IMS Database
IBM Cloudant
IBM Netezza
IBM watsonx.data
IBM Cloud Pak for Data
IBM DataStage
IBM Data Replication
IBM Data Virtualization
IBM Knowledge Catalog
IBM Master Data Management
IBM Product Master
IBM Match 360
IBM Databand
IBM Optim
IBM Storage Scale
IBM Query Management Facility
DataStax technologies
""")
DATA_MECHANISMS = _lines("""
Storage (relational/hierarchical/document/object/distributed)
Search (full-text/semantic/vector/structured)
Integrity (transactions/constraints/validation/consistency)
Replication (real-time/CDC)
Governance (classification/lineage/ownership/retention)
Privacy (masking/anonymisation/encryption)
Processing (ETL/ELT/streaming/batch)
Recovery (backups/PITR/failover)
Integration (federated queries/data virtualisation)
Quality (deduplication/validation/anomaly detection)
Lifecycle (archiving/versioning/retention/deletion)
Optimisation (indexing/caching/compression/query planning)
""")

STORAGE_TECH = _lines("""
IBM Storage Scale
IBM Storage Ceph
IBM Storage Fusion
IBM Storage Protect
IBM Storage Defender
IBM Storage FlashSystem
IBM Storage Virtualize
IBM DS8000
IBM TS4500
IBM Diamondback
IBM JFS/JFS2
IBM i Integrated File System
zFS
VSAM
IBM Copy Services Manager
""")
STORAGE_FUNCTIONS = _lines("""
File and folder management
Distributed file systems
Network storage
Block storage
Object storage
Journaling
Storage encryption
File permissions
Immutable storage
Data compression
Deduplication
Snapshots
Version history
Automatic backups
Incremental backups
Differential backups
Geographic replication
Storage tiering
Cold storage
Archival storage
Tape libraries
Storage pooling
RAID
Erasure coding
Thin provisioning
Data integrity verification
Ransomware recovery
Secure deletion
Storage health monitoring
Automated capacity expansion
""")

MIDDLEWARE = _lines("""
IBM MQ
IBM App Connect
IBM API Connect
IBM DataPower Gateway
IBM Event Streams
IBM Event Automation
IBM Event Endpoint Management
IBM Event Processing
IBM WebSphere Application Server
IBM WebSphere Liberty
Open Liberty
IBM CICS Transaction Server
IBM IMS Transaction Manager
IBM Integration Bus
IBM Cloud Pak for Integration
IBM Sterling B2B Integrator
IBM Sterling File Gateway
IBM Sterling Connect:Direct
IBM Aspera
""")
INTEGRATION_MECHANISMS = _lines("""
Message broker
Event bus
API gateway
Service registry
Protocol adapters
Webhooks
Transaction coordinator
Schema registry
Dead-letter queues
Retry policies
Circuit breakers
Idempotency
Event replay
Rate limiting
Distributed tracing
Message persistence
Workflow orchestration
""")

SECURITY_APPS = _lines("""
IBM Security Verify
IBM Verify Governance
IBM Verify Privilege
IBM Guardium
IBM Guardium Data Protection
IBM Guardium Data Security Center
IBM Guardium Quantum Safe
IBM QRadar SIEM
IBM QRadar SOAR
IBM MaaS360
IBM Trusteer
IBM X-Force
IBM Randori
IBM Security zSecure
IBM RACF
IBM Crypto Express
IBM Hyper Protect
IBM Key Protect
IBM Quantum Safe
HashiCorp Vault
HashiCorp Boundary
""")
SECURITY_NOTE = "Product-line ownership/availability/support status should be verified; some portfolios changed."
SECURITY_MECHANISMS = _lines("""
Authentication
Authorisation
Identity
Cryptography
Network security
Application security
Endpoint security
Data security
Supply chain
Hardware security
Threat intelligence
Incident response
Quantum security
Confidential computing
Governance
Recovery
""")

DEVICE_MGMT = _lines("""
Unified Endpoint Management
Mobile Device Management
Mobile Application Management
Mobile Content Management
Mobile Threat Management
Device enrolment
Automated provisioning
Device inventory
Application inventory
Managed app store
Remote configuration
Remote lock
Remote wipe
Selective wipe
Work profiles
Managed containers
Certificate provisioning
VPN configuration
Per-app VPN
Kiosk mode
Device compliance
Conditional access
OS update management
Patch management
BYOD
Corporate device management
Lost device management
Endpoint analytics
Cross-device policies
""")

DEV_APPS = _lines("""
IBM Bob
IBM Developer for z/OS
IBM Wazi
IBM Z Open Editor
IBM Z Open Automation Utilities
IBM Z Development and Test Environment
IBM Rational Developer for i
IBM Rational Developer for AIX and Linux
IBM Engineering Workflow Management
IBM Engineering Test Management
IBM DOORS
IBM DOORS Next
IBM Rhapsody
IBM Engineering Systems Design
IBM UrbanCode Deploy / DevOps Deploy
IBM DevOps Velocity
IBM DevOps Test
IBM Application Discovery and Delivery Intelligence
IBM Mono2Micro
IBM Transformation Advisor
IBM Enterprise COBOL
IBM Enterprise PL/I
IBM Open XL C/C++
IBM Semeru Runtimes
IBM OpenJ9
Eclipse
Eclipse Theia
Eclipse Che
Zowe
Open Mainframe Project
""")
DEV_NOTE = "Some entries are historical product names or community projects with IBM involvement."
IDE_MECHANISMS = _lines("""
Editing
Workspaces
Execution
Debugging
AI development
Collaboration
Source control
Testing
Deployment
Extensions
Remote development
Architecture
Requirements
Security
Documentation
Observability
""")

AUTOMATION_APPS = _lines("""
IBM watsonx Orchestrate
IBM Robotic Process Automation
IBM Business Automation Workflow
IBM Operational Decision Manager
IBM Cloud Pak for Business Automation
IBM Blueworks Live
IBM Process Mining
IBM Workload Automation
IBM Z Workload Scheduler
IBM Z System Automation
IBM NetView
IBM Ansible Automation Platform
IBM Concert
IBM Turbonomic
IBM Instana
""")
AUTONOMOUS_MECHANISMS = _lines("""
Task discovery
Workflow planning
Event-driven execution
Scheduled execution
Dependency management
Resource-aware scheduling
Policy-based execution
Rules engines
Approval gates
Human-in-the-loop workflows
Automated testing
Continuous monitoring
Automated remediation
Failure detection
Root-cause analysis
Predictive maintenance
Resource optimisation
Automatic scaling
Self-healing infrastructure
Retry and recovery
Rollback
Execution checkpointing
Task delegation
Agent coordination
Audit evidence generation
Continuous compliance
Continuous improvement
""")

MONITORING_APPS = _lines("""
IBM Instana
IBM Turbonomic
IBM Concert
IBM OMEGAMON
IBM OMEGAMON AI for z/OS
IBM OMEGAMON AI for Networks
IBM OMEGAMON AI for JVM
IBM RMF
IBM SMF
IBM z/VM Performance Toolkit
IBM z/VM Performance Data Pump
IBM Tivoli Monitoring
IBM Tivoli Output Manager
IBM Cloud Monitoring
IBM Cloud Logs
IBM SevOne
IBM Cloud Pak for AIOps
""")
MONITORING_DOMAINS = _lines("""
CPU
Memory
GPU
Storage
Network
Applications
AI
Security
Energy
Infrastructure
Business
Recovery
""")

NETWORKING_APPS = _lines("""
IBM Communications Server
IBM VTAM
IBM TCP/IP services
IBM NetView
IBM SevOne
IBM NS1 Connect
IBM Aspera FASP
IBM Cloud Direct Link
IBM Cloud Transit Gateway
IBM Cloud Internet Services
IBM MQ
IBM Event Streams
IBM HiperSockets
IBM Shared Memory Communications
IBM Open Systems Adapter
""")
NETWORKING_MECHANISMS = _lines("""
Ethernet
Wi-Fi
TCP/IP
IPv4 and IPv6
DNS
DHCP
VLANs
VPNs
Virtual networking
Software-defined networking
Network overlays
Service meshes
Load balancing
Network segmentation
Traffic shaping
Quality of service
Network discovery
Peer-to-peer communication
Multicast
Network failover
Secure tunnels
Remote access
Proxy servers
Reverse proxies
Network telemetry
Distributed networking
Network policy enforcement
API networking
High-speed data transfer
Internal hardware networking
""")

BUSINESS_APPS = _lines("""
IBM Sterling Order Management
IBM Sterling Intelligent Promising
IBM Sterling B2B Integration
IBM Sterling Supply Chain Intelligence
IBM Sterling Inventory Visibility
IBM Product Master
IBM MRO Inventory Optimization
IBM Planning Analytics
IBM Cognos Analytics
IBM OpenPages
IBM Apptio
IBM Cloudability
IBM Targetprocess
IBM Envizi
IBM Maximo
IBM TRIRIGA
IBM Blueworks Live
IBM Business Automation Workflow
IBM SPSS
""")
BUSINESS_MECHANISMS = _lines("""
Commerce
Payments
Inventory
Logistics
Suppliers
Finance
Customers
Analytics
Governance
Marketplace
Sustainability
Automation
""")

ENGINEERING_APPS = _lines("""
IBM Maximo Manage
IBM Maximo Monitor
IBM Maximo Health
IBM Maximo Predict
IBM Maximo Assist
IBM Maximo Visual Inspection
IBM Maximo Mobile
IBM Maximo Safety
IBM TRIRIGA
IBM Engineering Rhapsody
IBM DOORS
IBM Engineering Test Management
IBM Environmental Intelligence
IBM Envizi
IBM Edge Application Manager
IBM Watson IoT Platform
""")
ENGINEERING_MECHANISMS = _lines("""
Digital twins
Equipment monitoring
Sensor integration
Predictive maintenance
Preventative maintenance
Asset lifecycle management
Fault prediction
Industrial automation
Edge computing
Remote equipment control
Computer vision inspection
Quality control
Work orders
Maintenance scheduling
Spare parts management
Equipment documentation
Engineering requirements
Systems modelling
Environmental monitoring
Energy optimisation
Safety management
Manufacturing analytics
Building management
Construction asset management
Geospatial data integration
Robotics integration
""")

SCIENTIFIC_TECH = _lines("""
IBM SPSS Statistics
IBM SPSS Modeler
IBM Deep Search
IBM RXN for Chemistry
IBM RoboRXN
IBM RoboChem-related research
IBM Molecular Generation research
IBM Foundation Models for Earth Science
IBM Prithvi
IBM PAIRS Geoscope
IBM Deep Blue
IBM Project Debater
IBM TrueNorth
IBM NorthPole
IBM analog AI research
IBM Telum
IBM POWER processors
IBM Spectrum LSF
IBM Blue Gene
IBM research semiconductor technologies
""")
RESEARCH_DOMAINS = _lines("""
Mathematics
Physics
Chemistry
Biology
Materials
Climate
Energy
Robotics
Electronics
Neuroscience-inspired computing
Artificial intelligence
High-performance computing
Quantum science
""")

QUANTUM_TECH = _lines("""
IBM Quantum Platform
IBM Quantum System One
IBM Quantum System Two
Qiskit
Qiskit Runtime
Qiskit Aer
Qiskit SDK
Qiskit Machine Learning
Qiskit Nature
Qiskit Optimization
IBM Quantum Composer
IBM Quantum Learning
IBM Quantum Safe
IBM Quantum error-correction research
IBM Quantum error-mitigation techniques
""")
QUANTUM_MECHANISMS = _lines("""
Qubit management
Circuit construction
Quantum gates
Transpilation
Quantum simulation
Quantum scheduling
Hybrid algorithms
Error mitigation
Error correction
Quantum measurement
Hardware calibration
Quantum resource estimation
Quantum job queues
Quantum benchmarking
Quantum result verification
Post-quantum cryptography
""")

EDUCATION_PLATFORMS = _lines("""
IBM SkillsBuild
IBM Training
IBM Technology Zone
IBM Developer
IBM Quantum Learning
IBM Z Xplore
IBM Academic Initiative
IBM Digital Badges
IBM Redbooks
IBM Documentation
IBM Community
Red Hat Academy
Red Hat Training
Red Hat Certification
""")
ELEARNING_MECHANISMS = _lines("""
Learning management
Interactive courses
Virtual laboratories
Browser-based development environments
Practical exercises
Skills assessments
Progress tracking
Learning pathways
Digital certificates
Digital badges
Professional qualifications
Technical documentation
Community discussions
Mentorship
Personalised learning
AI-assisted learning
Research collaboration
Simulated infrastructure
""")

HISTORICAL_APPS = _lines("""
IBM Lotus Notes
IBM Lotus Domino
IBM Lotus Sametime
IBM Lotus Connections
IBM Lotus Symphony
Lotus 1-2-3
Lotus Word Pro
Lotus Freelance Graphics
Lotus Organizer
Lotus SmartSuite
IBM Workplace
IBM ViaVoice
IBM WebExplorer
IBM OS/2 System Editor
IBM OS/2 Enhanced Editor
IBM OS/2 Multimedia Presentation Manager
IBM OS/2 File Manager
IBM OS/2 Workplace Shell
IBM OS/2 Help System
IBM OS/2 Command Prompt
""")

SETTINGS_GENERAL = _lines("""
System
Device
Display
Appearance
Audio
Language
Time
Power
Storage
Applications
Notifications
Accessibility
Accounts
Synchronisation
Backup
Recovery
""")
SETTINGS_ENTERPRISE = _lines("""
CPU
Memory
Kernel
Firmware
Boot
Workloads
Virtualisation
Containers
Clusters
Networking
Security
Encryption
Logging
Monitoring
Automation
Licensing
Billing
Availability
Compliance
Data governance
""")
SETTINGS_AI = _lines("""
AI providers
Models
Inference
Agents
Tools
Memory
Knowledge
Training
Evaluation
Governance
Privacy
Costs
Execution
Routing
Safety
Observability
Recovery
Autonomy
""")
SETTINGS_MAINFRAME = _lines("""
PARMLIB
PROCLIB
JCL
JES2
JES3
TSO/E
ISPF
SDSF
HCD
HMC
IPL
IODF
RACF profiles
WLM policies
SMF configuration
SMP/E
z/OSMF workflows
AIX SMIT
AIX ODM
IBM i system values
IBM i CL
IBM i Navigator
""")

DISTRIBUTION_PLATFORMS = _lines("""
IBM Cloud Catalog
Red Hat Ecosystem Catalog
Red Hat OperatorHub
MaaS360 App Catalog
IBM Passport Advantage
IBM Fix Central
IBM Entitled Systems Support
IBM Container Registry
RPM
DNF
Flatpak
Helm
Kubernetes Operators
Terraform Registry
Ansible Galaxy
Eclipse Marketplace
""")
DISTRIBUTION_MECHANISMS = _lines("""
Application discovery
Package installation
Dependency resolution
Signed packages
Package repositories
Extension marketplaces
Plugin manifests
Compatibility validation
Version management
Automatic updates
Staged deployment
Rollback
Licensing
Subscription management
Enterprise entitlements
Private application catalogues
Organisation approval policies
Vulnerability scanning
Package provenance
Developer publishing
Application certification
""")

FINANCIAL_APPS = _lines("""
IBM Apptio
IBM Cloudability
IBM Turbonomic
IBM Planning Analytics
IBM Cognos Analytics
IBM OpenPages
IBM Trusteer
IBM Safer Payments
IBM Financial Transaction Manager
IBM z/TPF
""")
FINANCIAL_MECHANISMS = _lines("""
Resource metering
Usage accounting
Budget management
Cost allocation
Cost forecasting
Spending limits
Cost anomaly detection
Departmental chargeback
Resource reservations
Financial approvals
Transaction reconciliation
Fraud detection
Financial reporting
Automated resource rightsizing
Subscription management
Licensing management
Cost-performance analysis
Financial risk management
Resource optimisation
""")

SUSTAINABILITY = _lines("""
IBM Envizi
IBM Environmental Intelligence
IBM Maximo
IBM TRIRIGA
IBM Turbonomic
IBM Prithvi
Mainframe workload consolidation
Dynamic resource allocation
Storage tiering
Energy-aware scheduling
Predictive maintenance
Carbon accounting
Water monitoring
Hardware lifecycle management
Circular economy analytics
""")

RAS_MECHANISMS = _lines("""
RAS architecture
Redundant hardware
Error-correcting memory
Fault isolation
Automatic failover
Hot-swappable components
Concurrent maintenance
Dynamic resource allocation
Checkpoint and restart
Transaction rollback
Transaction journaling
Disaster recovery
Geographic redundancy
Continuous replication
Health checks
Predictive failure analysis
Watchdog mechanisms
Self-healing operations
Service-level objectives
Fault-tolerant clustering
Rolling upgrades
Resource isolation
Continuous verification
""")

IBM_CONCEPTS = _lines("""
IBM-001 Unified hardware abstraction | IBM i Machine Interface
IBM-002 Unified persistent storage | Single-Level Storage
IBM-003 Object-oriented desktop | OS/2 Workplace Shell
IBM-004 Hardware-level isolation | LPAR and PR/SM
IBM-005 Intelligent workload manager | WLM
IBM-006 Cross-device administration | MaaS360
IBM-007 Autonomous resource optimiser | Turbonomic
IBM-008 Full-stack system observability | Instana
IBM-009 Autonomous recovery engine | IBM RAS
IBM-010 Integrated AI governance | watsonx.governance
IBM-011 Native AI agent orchestration | watsonx Orchestrate
IBM-012 AI model development centre | watsonx.ai
IBM-013 Integrated foundation model registry | Granite ecosystem
IBM-014 AI-powered development environment | IBM Bob
IBM-015 Universal event and messaging bus | IBM MQ
IBM-016 Universal API gateway | API Connect
IBM-017 Integrated secrets vault | HashiCorp Vault
IBM-018 Infrastructure as code | Terraform
IBM-019 Configuration as code | Ansible
IBM-020 Secure remote worker access | Boundary
IBM-021 Distributed workload scheduling | Nomad
IBM-022 Universal service discovery | Consul
IBM-023 Reproducible system images | Packer
IBM-024 Native data governance | Knowledge Catalog
IBM-025 Integrated transactional database | Db2
IBM-026 Universal data lakehouse | watsonx.data
IBM-027 Distributed file system | Storage Scale
IBM-028 Immutable backup infrastructure | Storage Defender
IBM-029 Quantum computing bridge | Qiskit
IBM-030 Quantum-safe security centre | IBM Quantum Safe
IBM-031 Digital twin infrastructure | Maximo
IBM-032 Scientific discovery platform | IBM Research
IBM-033 Engineering requirements registry | DOORS
IBM-034 Model-based engineering environment | Rhapsody
IBM-035 Integrated financial governance | Apptio
IBM-036 Resource metering and cost control | Cloudability
IBM-037 Sustainability management | Envizi
IBM-038 Integrated e-learning platform | SkillsBuild
IBM-039 Enterprise commerce engine | Sterling
IBM-040 Business workflow engine | Business Automation Workflow
IBM-041 Decision and policy engine | Operational Decision Manager
IBM-042 High-speed data transfer | Aspera
IBM-043 Distributed cluster management | Parallel Sysplex
IBM-044 System-wide activity accounting | SMF
IBM-045 Automated operational diagnostics | OMEGAMON
IBM-046 Hardware-backed cryptography | Crypto Express
IBM-047 Confidential computing | Hyper Protect
IBM-048 Container-based OS deployment | bootc
IBM-049 Atomic system updates | OSTree
IBM-050 Unified virtual machine and container platform | OpenShift Virtualization
""")
CONCEPTS_NOTE = "IBM-001–050 are provisional reference identifiers, not replacements for existing canonical IDs."

NATIVE_APPS = _lines("""
System Command Centre
Infrastructure Manager
AI Command Centre
Quantum Computing Studio
Autonomous Operations Centre
Security Operations Centre
Device Fleet Manager
Virtual Machine Manager
Container Manager
Data Management Studio
Universal Integration Studio
API Management Centre
Secrets and Identity Vault
System Recovery Centre
Resource Optimisation Centre
Scientific Research Studio
Digital Twin Studio
Engineering Design Centre
Requirements Manager
Verification Centre
Financial Operations Centre
Sustainability Centre
Enterprise Business Centre
Supply Chain Manager
Learning and Certification Centre
Policy and Governance Centre
Hardware Management Centre
Distributed Compute Manager
Cryptography Centre
System Evidence Centre
Application Lifecycle Manager
Universal Configuration Centre
""")
NATIVE_APPS_NOTE = "Concepts may operate as independent apps, OS services, settings panels, APIs or agent-accessible tools, not necessarily 32 installed apps."

LIMITATIONS = _lines("""
Consumer desktop OS
Smartphone OS
Tablet OS
Consumer social media
Gaming
Entertainment
Consumer app store
Personal communications
Consumer e-commerce
Job search
Smart home
Wearables
Automotive
AR/VR
Native ternary computing
Personal autonomous AI
Decentralised social networking (Nostr-style ecosystem)
Personal digital sovereignty
""")

RESOURCES = _lines("""
IBM complete product catalogue
IBM Developer technology catalogue
IBM Documentation
IBM mainframe operating systems
IBM Research
IBM open-source projects / GitHub
IBM Redbooks
IBM Cloud
IBM Quantum
Qiskit
Red Hat
Red Hat Documentation
HashiCorp
IBM SkillsBuild
IBM Support
IBM unified product inventory
""")

ASSESSMENT = _lines("""
Enterprise computing | Extensive
Mainframe architecture | Extensive
Reliability and recovery | Extensive
Cloud infrastructure | Extensive
Quantum computing | Extensive
Data management | Extensive
Enterprise cybersecurity | Extensive
Automation and orchestration | Extensive
Artificial intelligence | Extensive
Scientific research | Extensive
Software engineering | Extensive
Industrial and IoT systems | Strong
Cross-device management | Strong
Education | Strong
Consumer desktop ecosystem | Partial
Consumer mobile OS | Limited
Consumer entertainment | Limited
Consumer social networking | Limited
Consumer gaming | Limited
Native ternary computing | Not provided
""")

PROJECT_MAPPING = [
    ("Aetherius OS", "Kernel architecture, hardware abstraction, virtualisation, storage, reliability, cross-device management"),
    ("Aetherius ONE", "AI agents, model orchestration, autonomous operations, resource management"),
    ("Genesis Organism", "Cognitive orchestration, decision engines, knowledge systems, continuous learning"),
    ("Genesis Model", "Foundation model development, evaluation, training infrastructure, AI governance"),
    ("Genesis Human", "Human interaction, education, speech, personal assistance"),
    ("Agent Bridge", "Middleware, messaging, APIs, secure execution, remote workers, identity"),
    ("IDE Workspace", "Software engineering, requirements management, debugging, testing, deployment"),
    ("Hive Mind", "Distributed intelligence, cluster coordination, multi-agent orchestration"),
    ("Aetherius Store", "Package distribution, licensing, entitlements, application governance"),
    ("E-commerce", "Order management, inventory, supply chains, financial transactions"),
    ("E-learning", "Skills tracking, virtual laboratories, certification"),
    ("Financial OS", "Financial planning, resource accounting, fraud detection, analytics"),
    ("Scientific research platform", "Quantum computing, simulations, materials discovery, chemistry"),
    ("Engineering platform", "Digital twins, systems modelling, requirements, verification"),
]

# (id, inventory section, architecture layer, namespace, proposed owner, status)
SECTIONS: list[tuple[str, str, str, str, str, str]] = [
    ("IBM-01", "IBM operating systems and platform families", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-02", "Kernel and low-level architecture", "kernel", "KRN", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-03", "Complete IBM architectural hierarchy", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-04", "Desktop, tablet and mobile applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-05", "Artificial intelligence ecosystem", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-06", "Cloud computing ecosystem", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-07", "Red Hat ecosystem", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-08", "HashiCorp infrastructure ecosystem", "networking_and_distributed_computing", "DIST", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-09", "Virtualisation and container systems", "virtualisation_compatibility", "VIRT", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-10", "Databases and data management", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-11", "Files, storage and backup systems", "data_and_storage", "DATA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-12", "Middleware and application integration", "networking_and_distributed_computing", "NET", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-13", "Cybersecurity, identity and privacy", "security_privacy_sovereignty", "SEC", "Agent-Bridge", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-14", "Desktop, tablet and mobile device management", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-15", "Software development and engineering applications", "development_environment", "IDE", "IDE-Workspace", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-16", "Automation and autonomous operations", "aetherius_one_ai_intelligence", "AI", "Aetherius-One", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-17", "System monitoring and diagnostics", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-18", "Networking and communications", "networking_and_distributed_computing", "NET", "Aetherius-OS", "PARTIAL_LOCAL_ANALOGUE"),
    ("IBM-19", "Business, commerce and enterprise applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-20", "Engineering, manufacturing, construction and IoT", "physical_and_virtual_hardware", "HW", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-21", "Scientific research and advanced computing", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-22", "Quantum computing ecosystem", "kernel", "KRN", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IBM-23", "Education and professional development", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-24", "Historical productivity, collaboration and consumer applications", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-25", "Settings and configuration architecture", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-26", "Application distribution, marketplaces and extensions", "store_and_application_ecosystem", "APP", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-27", "Financial operations and resource governance", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-28", "Sustainability and environmental management", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-29", "Reliability, availability and serviceability architecture", "kernel", "KRN", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-30", "IBM concepts that could distinguish Aetherius OS (IBM-001–050)", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IBM-31", "Recommended additional native Aetherius applications", "store_and_application_ecosystem", "APP", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IBM-32", "What IBM does not comprehensively provide", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
    ("IBM-33", "Official research and documentation sources", "development_environment", "QA", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-34", "Overall architectural comparison", "system_services", "SYS", "Aetherius-OS", "REFERENCE_BASELINE_ONLY"),
    ("IBM-35", "Strategic relevance to Aetherius projects", "system_services", "INF", "Aetherius-OS", "PROPOSED_EXTENSION"),
]

VALID_STATUS = {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"}


def validate() -> dict[str, Any]:
    problems: list[str] = []
    layers = {lid for lid, _ in LAYERS}
    ids = [s[0] for s in SECTIONS]
    if len(SECTIONS) != 35 or len(set(ids)) != 35:
        problems.append("expected 35 unique IBM sections")
    if len(IBM_CONCEPTS) != 50 or not IBM_CONCEPTS[0].startswith("IBM-001 ") or not IBM_CONCEPTS[-1].startswith("IBM-050 "):
        problems.append("expected IBM-001–050 concepts")
    if len(NATIVE_APPS) != 32:
        problems.append(f"expected 32 native app concepts, got {len(NATIVE_APPS)}")
    if len(ENTERPRISE_OS) != 16:
        problems.append(f"expected 16 enterprise OS entries, got {len(ENTERPRISE_OS)}")
    if len(PROJECT_MAPPING) != 14:
        problems.append(f"expected 14 project mappings, got {len(PROJECT_MAPPING)}")
    if len(RESOURCES) != 16:
        problems.append(f"expected 16 resources, got {len(RESOURCES)}")
    for name, coll in [("enterprise OS", ENTERPRISE_OS), ("historical OS", HISTORICAL_OS),
                       ("kernel mechanisms", KERNEL_MECHANISMS), ("IBM arch mechanisms", IBM_ARCH_MECHANISMS),
                       ("architecture hierarchy", ARCHITECTURE_HIERARCHY), ("apps/interfaces", APPS_INTERFACES),
                       ("AI portfolio", AI_PORTFOLIO), ("AI mechanisms", AI_MECHANISMS), ("cloud services", CLOUD_SERVICES),
                       ("Red Hat", RED_HAT), ("HashiCorp", HASHICORP), ("infra mechanisms", INFRA_MECHANISMS),
                       ("virtualisation", VIRTUALISATION), ("virt mechanisms", VIRT_MECHANISMS), ("databases", DATABASES),
                       ("data mechanisms", DATA_MECHANISMS), ("storage tech", STORAGE_TECH),
                       ("storage functions", STORAGE_FUNCTIONS), ("middleware", MIDDLEWARE),
                       ("integration mechanisms", INTEGRATION_MECHANISMS), ("security apps", SECURITY_APPS),
                       ("security mechanisms", SECURITY_MECHANISMS), ("device management", DEVICE_MGMT),
                       ("dev apps", DEV_APPS), ("IDE mechanisms", IDE_MECHANISMS), ("automation apps", AUTOMATION_APPS),
                       ("autonomous mechanisms", AUTONOMOUS_MECHANISMS), ("monitoring apps", MONITORING_APPS),
                       ("monitoring domains", MONITORING_DOMAINS), ("networking apps", NETWORKING_APPS),
                       ("networking mechanisms", NETWORKING_MECHANISMS), ("business apps", BUSINESS_APPS),
                       ("business mechanisms", BUSINESS_MECHANISMS), ("engineering apps", ENGINEERING_APPS),
                       ("engineering mechanisms", ENGINEERING_MECHANISMS), ("scientific tech", SCIENTIFIC_TECH),
                       ("research domains", RESEARCH_DOMAINS), ("quantum tech", QUANTUM_TECH),
                       ("quantum mechanisms", QUANTUM_MECHANISMS), ("education platforms", EDUCATION_PLATFORMS),
                       ("e-learning mechanisms", ELEARNING_MECHANISMS), ("historical apps", HISTORICAL_APPS),
                       ("settings general", SETTINGS_GENERAL), ("settings enterprise", SETTINGS_ENTERPRISE),
                       ("settings AI", SETTINGS_AI), ("settings mainframe", SETTINGS_MAINFRAME),
                       ("distribution platforms", DISTRIBUTION_PLATFORMS),
                       ("distribution mechanisms", DISTRIBUTION_MECHANISMS), ("financial apps", FINANCIAL_APPS),
                       ("financial mechanisms", FINANCIAL_MECHANISMS), ("sustainability", SUSTAINABILITY),
                       ("RAS mechanisms", RAS_MECHANISMS), ("IBM concepts", IBM_CONCEPTS),
                       ("native apps", NATIVE_APPS), ("limitations", LIMITATIONS), ("resources", RESOURCES),
                       ("assessment", ASSESSMENT), ("project mapping", PROJECT_MAPPING)]:
        if not coll:
            problems.append(f"empty {name}")
    for idx, line in enumerate(IBM_CONCEPTS, 1):
        if not line.startswith(f"IBM-{idx:03d} "):
            problems.append(f"bad IBM concept ordering at {idx}")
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
    return {"sections": len(SECTIONS), "enterprise_os": len(ENTERPRISE_OS), "historical_os": len(HISTORICAL_OS),
            "kernel_mechanisms": len(KERNEL_MECHANISMS), "ibm_arch_mechanisms": len(IBM_ARCH_MECHANISMS),
            "architecture_hierarchy": len(ARCHITECTURE_HIERARCHY), "apps_interfaces": len(APPS_INTERFACES),
            "ai_portfolio": len(AI_PORTFOLIO), "ai_mechanisms": len(AI_MECHANISMS), "cloud_services": len(CLOUD_SERVICES),
            "red_hat": len(RED_HAT), "hashicorp": len(HASHICORP), "infra_mechanisms": len(INFRA_MECHANISMS),
            "virtualisation": len(VIRTUALISATION), "virt_mechanisms": len(VIRT_MECHANISMS),
            "databases": len(DATABASES), "data_mechanisms": len(DATA_MECHANISMS), "storage_tech": len(STORAGE_TECH),
            "storage_functions": len(STORAGE_FUNCTIONS), "middleware": len(MIDDLEWARE),
            "integration_mechanisms": len(INTEGRATION_MECHANISMS), "security_apps": len(SECURITY_APPS),
            "security_mechanisms": len(SECURITY_MECHANISMS), "device_management": len(DEVICE_MGMT),
            "dev_apps": len(DEV_APPS), "ide_mechanisms": len(IDE_MECHANISMS), "automation_apps": len(AUTOMATION_APPS),
            "autonomous_mechanisms": len(AUTONOMOUS_MECHANISMS), "monitoring_apps": len(MONITORING_APPS),
            "monitoring_domains": len(MONITORING_DOMAINS), "networking_apps": len(NETWORKING_APPS),
            "networking_mechanisms": len(NETWORKING_MECHANISMS), "business_apps": len(BUSINESS_APPS),
            "business_mechanisms": len(BUSINESS_MECHANISMS), "engineering_apps": len(ENGINEERING_APPS),
            "engineering_mechanisms": len(ENGINEERING_MECHANISMS), "scientific_tech": len(SCIENTIFIC_TECH),
            "research_domains": len(RESEARCH_DOMAINS), "quantum_tech": len(QUANTUM_TECH),
            "quantum_mechanisms": len(QUANTUM_MECHANISMS), "education_platforms": len(EDUCATION_PLATFORMS),
            "elearning_mechanisms": len(ELEARNING_MECHANISMS), "historical_apps": len(HISTORICAL_APPS),
            "settings_general": len(SETTINGS_GENERAL), "settings_enterprise": len(SETTINGS_ENTERPRISE),
            "settings_ai": len(SETTINGS_AI), "settings_mainframe": len(SETTINGS_MAINFRAME),
            "distribution_platforms": len(DISTRIBUTION_PLATFORMS),
            "distribution_mechanisms": len(DISTRIBUTION_MECHANISMS), "financial_apps": len(FINANCIAL_APPS),
            "financial_mechanisms": len(FINANCIAL_MECHANISMS), "sustainability": len(SUSTAINABILITY),
            "ras_mechanisms": len(RAS_MECHANISMS), "ibm_concepts": len(IBM_CONCEPTS),
            "native_apps": len(NATIVE_APPS), "limitations": len(LIMITATIONS), "resources": len(RESOURCES),
            "assessment": len(ASSESSMENT), "project_mapping": len(PROJECT_MAPPING), "problems": []}


def catalog() -> list[dict[str, Any]]:
    return [{"id": sid, "section": title, "architecture_layer": layer, "namespace": ns, "proposed_owner": owner, "status": status, "implementation_claim": False}
            for sid, title, layer, ns, owner, status in SECTIONS]


def gap_summary() -> dict[str, Any]:
    return {
        "by_status": dict(sorted(Counter(s[5] for s in SECTIONS).items())),
        "reference_only": [s[0] for s in SECTIONS if s[5] == "REFERENCE_BASELINE_ONLY"],
        "partial_local_analogue": [s[0] for s in SECTIONS if s[5] == "PARTIAL_LOCAL_ANALOGUE"],
        "proposed_extension": [s[0] for s in SECTIONS if s[5] == "PROPOSED_EXTENSION"],
        "note": "Reference inventory crosswalk only; not an IBM parity or implementation claim.",
    }


def render_markdown() -> str:
    v = validate()
    md = ["# IBM operating system and technology ecosystem reference baseline — Aetherius OS crosswalk", "",
          "**Status:** owner-supplied IBM enterprise/mainframe/cloud/AI/quantum inventory mapped to Aetherius architecture. **No IBM parity, product SKU audit or implementation completion is claimed.**", "",
          f"Sections: {v['sections']} · Enterprise OS entries: {v['enterprise_os']} · Historical OS entries: {v['historical_os']} · AI portfolio: {v['ai_portfolio']} · IBM concepts: {v['ibm_concepts']} · Native app concepts: {v['native_apps']} · Project mappings: {v['project_mapping']}", "",
          "## Section crosswalk", "", "| Ref ID | IBM inventory section | Architecture layer | Namespace | Proposed owner | Status |", "|---|---|---|---|---|---|"]
    for row in catalog():
        md.append(f"| {row['id']} | {row['section']} | `{row['architecture_layer']}` | `{row['namespace']}` | {row['proposed_owner']} | {row['status']} |")
    md += ["", "## Reference inventory families", "",
           f"- Enterprise OS: {len(ENTERPRISE_OS)}; historical OS: {len(HISTORICAL_OS)}; kernel mechanisms: {len(KERNEL_MECHANISMS)}; IBM-specific architectural mechanisms: {len(IBM_ARCH_MECHANISMS)}",
           f"- Architecture hierarchy entries: {len(ARCHITECTURE_HIERARCHY)}; apps/interfaces: {len(APPS_INTERFACES)}; AI portfolio: {len(AI_PORTFOLIO)}; AI mechanism domains: {len(AI_MECHANISMS)}",
           f"- Cloud services: {len(CLOUD_SERVICES)}; Red Hat entries: {len(RED_HAT)}; HashiCorp products: {len(HASHICORP)}; infrastructure mechanisms: {len(INFRA_MECHANISMS)}",
           f"- Virtualisation technologies: {len(VIRTUALISATION)}; virtualisation mechanisms: {len(VIRT_MECHANISMS)}; databases: {len(DATABASES)}; data mechanisms: {len(DATA_MECHANISMS)}",
           f"- Storage technologies: {len(STORAGE_TECH)}; storage functions: {len(STORAGE_FUNCTIONS)}; middleware: {len(MIDDLEWARE)}; integration mechanisms: {len(INTEGRATION_MECHANISMS)}",
           f"- Security products: {len(SECURITY_APPS)}; security mechanisms: {len(SECURITY_MECHANISMS)}; device-management mechanisms: {len(DEVICE_MGMT)}",
           f"- Development apps: {len(DEV_APPS)}; IDE mechanisms: {len(IDE_MECHANISMS)}; automation apps: {len(AUTOMATION_APPS)}; autonomous mechanisms: {len(AUTONOMOUS_MECHANISMS)}",
           f"- Monitoring apps: {len(MONITORING_APPS)}; monitoring domains: {len(MONITORING_DOMAINS)}; networking apps: {len(NETWORKING_APPS)}; networking mechanisms: {len(NETWORKING_MECHANISMS)}",
           f"- Business apps: {len(BUSINESS_APPS)}; business mechanisms: {len(BUSINESS_MECHANISMS)}; engineering apps: {len(ENGINEERING_APPS)}; engineering mechanisms: {len(ENGINEERING_MECHANISMS)}",
           f"- Scientific tech: {len(SCIENTIFIC_TECH)}; research domains: {len(RESEARCH_DOMAINS)}; quantum tech: {len(QUANTUM_TECH)}; quantum mechanisms: {len(QUANTUM_MECHANISMS)}",
           f"- Education platforms: {len(EDUCATION_PLATFORMS)}; e-learning mechanisms: {len(ELEARNING_MECHANISMS)}; historical apps: {len(HISTORICAL_APPS)}",
           f"- Settings groups: general {len(SETTINGS_GENERAL)}, enterprise {len(SETTINGS_ENTERPRISE)}, AI {len(SETTINGS_AI)}, mainframe {len(SETTINGS_MAINFRAME)}",
           f"- Distribution platforms: {len(DISTRIBUTION_PLATFORMS)}; distribution mechanisms: {len(DISTRIBUTION_MECHANISMS)}; financial apps: {len(FINANCIAL_APPS)}; financial mechanisms: {len(FINANCIAL_MECHANISMS)}",
           f"- Sustainability entries: {len(SUSTAINABILITY)}; RAS mechanisms: {len(RAS_MECHANISMS)}; IBM concept proposals: {len(IBM_CONCEPTS)}; native app concepts: {len(NATIVE_APPS)}; limitations: {len(LIMITATIONS)}; resources: {len(RESOURCES)}; assessment rows: {len(ASSESSMENT)}; project mappings: {len(PROJECT_MAPPING)}", "",
           "## Key limitation notes", "",
           f"- Architecture: {ARCHITECTURE_NOTE}", f"- Red Hat: {RED_HAT_NOTE}", f"- Historical/dev: {DEV_NOTE}",
           f"- Security: {SECURITY_NOTE}", f"- Concepts: {CONCEPTS_NOTE}", f"- Native apps: {NATIVE_APPS_NOTE}", "",
           "## Enterprise operating-system families", "", ", ".join(ENTERPRISE_OS), "",
           "## IBM-001–050 proposed distinguishing concepts", "", "| Concept |", "|---|"] + [f"| {x} |" for x in IBM_CONCEPTS] + ["", "## Recommended native Aetherius application concepts", "", *[f"- {x}" for x in NATIVE_APPS], "",
           "## What IBM does not comprehensively provide", "", ", ".join(LIMITATIONS), "",
           "## Strategic project mapping (proposed)", "", "| Project | IBM capabilities to investigate |", "|---|---|"] + [f"| {a} | {b} |" for a, b in PROJECT_MAPPING] + ["", "## Explicit limitations", "",
           "- IBM is an enterprise infrastructure/software/research ecosystem, not a mainstream unified consumer OS; no consumer desktop/mobile parity is claimed.",
           "- Inventory includes historical, research, subsidiary and associated open-source technologies; lifecycle, licensing and support status require verification.",
           "- `PARTIAL_LOCAL_ANALOGUE` marks only rough local modules (kernel/HAL sim, AI registry/protocols, communication/mesh sim, governance/security tooling, dev workspace) — not parity.",
           "- Quantum is a specialised hybrid workload ecosystem, not a conventional kernel or ternary OS; quantum/ternary capabilities are proposed/research.",
           "- IBM-001–050 and native app concepts are provisional proposals, not replacements for canonical IDs; 620/620 registry unchanged.",
           "- Strategic mapping is research priority, not evidence of implemented repository capability; all sections remain L0 until implemented/tested/independently verified; L0 blocks release."]
    return "\n".join(md) + "\n"


__all__ = [name for name in globals() if name.isupper()] + ["validate", "catalog", "gap_summary", "render_markdown"]

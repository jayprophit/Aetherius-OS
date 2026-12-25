# AI Productivity Platform - Comprehensive Documentation v2.0

> **AI assistance disclosure:** This project was built with the assistance of AI coding assistants under the direction and review of Jonathan Powell. AI tools are not authors or copyright holders. See [AI_ASSISTANCE.md](AI_ASSISTANCE.md) and [LICENSE](LICENSE) and [LICENSING.md](LICENSING.md) for details.


> **Status: historical design document, not a build claim.**
>
> This README describes an early, aspirational vision. It is retained for
> history. It is **not** the current status of Aetherius OS, and the claims in
> it (120+ tools, quantum computing, blockchain, a production platform) are not
> supported by the current build evidence.
>
> The current status is recorded in:
>
> - `docs/PROMPT-AND-GAP-AUDIT-2026-10-29.md` — what was asked, what exists,
>   what does not, and the new gaps.
> - `docs/BUILD-MANIFEST-REGISTRY.yaml` — the build manifest of every project.
> - `docs/PROJECT-TODOS.yaml` — the curated TODO list.
>
> The tested core is 108 app entry points, 15 passing app suites, a host-neutral
> cross-platform runtime, a policy/orchestration bridge, domain libraries, a
> compute kernel (binary native; ternary and quantum simulated), and a
> 14-service self-host template. The native Rust UEFI boot kernel
> (`native/aether-boot`) builds a bootable EFI file and FAT16 ESP image and
> passes QEMU/OVMF serial boot qualification (see `native/README.md` and
> `.github/workflows/native-kernel-boot.yml`); it proves early boot, memory map,
> frame allocator, interrupts, timer and scheduler demonstrations only. There is
> still no complete native userspace, graphical desktop shell, signed installer,
> live exchange adapter or live browser driver. The public-release gate is
> `NOT_RELEASABLE`. Do not quote this historical README as proof of completion.

See `docs/EXECUTION_STATUS.md`, `docs/GAP_ANALYSIS_COMPLETE.md`,
`docs/RELEASE-SCOPE-RECOMMENDATION.md`, and `release/README.md` for the current
status and the exact blockers.

## Project Overview

### Purpose
A unified AI productivity platform that integrates and reimplements multiple AI tools and services into a single, comprehensive ecosystem with **quantum computing capabilities, advanced cybersecurity, blockchain integration, and cutting-edge virtualization technologies**.

### Core Vision
- **All-in-One Solution**: Consolidate 120+ AI tools into a unified platform
- **Quantum-Enhanced AI**: Leverage quantum computing for optimization and encryption
- **Next-Gen Security**: Implement quantum-resistant encryption and cybersecurity
- **Virtual Infrastructure**: Complete virtualized hardware and quantum computing environments
- **Blockchain Integration**: Decentralized data storage, smart contracts, and tokenization
- **Open & Closed Source Hybrid**: Leverage both open-source models and proprietary innovations
- **Custom Implementation**: Build from scratch rather than API aggregation
- **Enhanced UI/UX**: Modern, intuitive interface inspired by leading design systems
- **Extensible Architecture**: Modular design for continuous feature expansion

---

## Technology Stack

### Core Technologies
- **Frontend**: React 18+ with TypeScript, Next.js 14+, TailwindCSS, Three.js (quantum visualizations)
- **Backend**: Python 3.11+ (FastAPI), Node.js 20+ (Express), Rust (performance-critical modules)
- **AI/ML Framework**: PyTorch 2.0+, TensorFlow 2.x, Hugging Face Transformers, Qiskit (quantum ML)
- **Database**: PostgreSQL 15+, Redis 7+, Vector DB (Pinecone/Weaviate), Neo4j (graph)
- **Container Orchestration**: Docker, Kubernetes, Podman
- **API Gateway**: Kong/Nginx, Istio Service Mesh
- **Message Queue**: RabbitMQ/Apache Kafka
- **Storage**: MinIO (S3-compatible), MongoDB (unstructured data), IPFS (distributed)

### Quantum Computing Stack
- **Quantum Frameworks**: Qiskit, Cirq, PennyLane, ProjectQ
- **Quantum Simulators**: QuEST, qsim, Quantum++
- **Quantum Hardware Access**: IBM Quantum, AWS Braket, Azure Quantum
- **Quantum Algorithms**: VQE, QAOA, Grover's, Shor's, Quantum Annealing
- **Quantum ML**: TensorFlow Quantum, PennyLane, Quantum Neural Networks

### Cybersecurity & Encryption
- **Post-Quantum Cryptography**: CRYSTALS-Kyber, CRYSTALS-Dilithium, SPHINCS+
- **Zero-Knowledge Proofs**: zk-SNARKs, zk-STARKs, Bulletproofs
- **Homomorphic Encryption**: Microsoft SEAL, HElib, TFHE
- **Secure Enclaves**: Intel SGX, AMD SEV, ARM TrustZone
- **Threat Detection**: Snort, Suricata, OSSEC, Wazuh
- **SIEM**: ELK Stack, Splunk, Graylog
- **Penetration Testing**: Metasploit, Burp Suite, OWASP ZAP

### Blockchain & Web3
- **Smart Contract Platforms**: Ethereum, Solana, Polygon, Avalanche
- **Blockchain Frameworks**: Hyperledger Fabric, Cosmos SDK, Substrate
- **Smart Contracts**: Solidity, Rust (Solana), Move (Aptos)
- **Consensus Mechanisms**: PoS, PoW, BFT, DAG
- **Layer 2 Solutions**: Optimism, Arbitrum, zkSync, StarkNet
- **Runes Protocol**: Bitcoin Ordinals, BRC-20, Runes tokens
- **IPFS/Filecoin**: Distributed storage
- **Oracles**: Chainlink, Band Protocol

### Virtualization & Infrastructure
- **Virtual Machines**: QEMU/KVM, VMware, VirtualBox, Hyper-V
- **Container Runtimes**: Docker, containerd, CRI-O, Podman
- **Orchestration**: Kubernetes, Docker Swarm, Nomad
- **Service Mesh**: Istio, Linkerd, Consul
- **Virtual Networks**: OVS (Open vSwitch), Calico, Flannel
- **Software-Defined Storage**: Ceph, GlusterFS, OpenEBS
- **Virtual GPUs**: NVIDIA vGPU, AMD MxGPU, Intel GVT-g

### Advanced Technologies
- **Superfluid Light Computing**: Optical neural networks, photonic processors
- **Nanobrain Technology**: Neuromorphic computing, memristors, spintronic devices
- **Whole Brain Emulation**: Neural simulation, connectomics, brain-computer interfaces
- **Time Crystals**: Non-equilibrium phase matter for quantum computing
- **Smart Meshing**: Adaptive network topologies, self-healing networks
- **Nested Virtualization**: Containers in VMs, VMs in containers, nested hypervisors

### Operations & DevOps
- **CI/CD**: Jenkins, GitLab CI, GitHub Actions, ArgoCD
- **Infrastructure as Code**: Terraform, Ansible, Pulumi, CloudFormation
- **Monitoring**: Prometheus, Grafana, Jaeger, Zipkin
- **Logging**: ELK Stack, Loki, Fluentd
- **AIOps**: Moogsoft, BigPanda, Dynatrace
- **MLOps**: MLflow, Kubeflow, DVC, Weights & Biases
- **DevSecOps**: SonarQube, Snyk, Aqua Security, Falco

---

## System Architecture

### High-Level Quantum-Enhanced Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                     Frontend Layer (Quantum UI)                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌───────────┐          │
│  │   Web    │  │  Mobile  │  │ Desktop  │  │  Quantum  │          │
│  │   App    │  │   App    │  │   App    │  │ Dashboard │          │
│  │(React)   │  │(React N.)│  │(Electron)│  │ (3D Viz)  │          │
│  └──────────┘  └──────────┘  └──────────┘  └───────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕ (WebSocket/gRPC)
┌─────────────────────────────────────────────────────────────────────┐
│              API Gateway & Service Mesh (Istio/Kong)                │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────┐    │
│  │   mTLS     │  │Rate Limit  │  │   WAF      │  │  DDoS    │    │
│  │ Authentication│ │  & QoS    │  │Protection  │  │Protection│    │
│  └────────────┘  └────────────┘  └────────────┘  └──────────┘    │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│                  Quantum Security Layer                             │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌──────────┐    │
│  │  Post-Q    │  │    QKD     │  │Homomorphic │  │Zero-Know │    │
│  │   Crypto   │  │   System   │  │ Encryption │  │  Proofs  │    │
│  └────────────┘  └────────────┘  └────────────┘  └──────────┘    │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│                Service Orchestration (Kubernetes)                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │  Auth    │  │  Router  │  │  Queue   │  │  Cache   │          │
│  │ Service  │  │ Service  │  │ Manager  │  │ Manager  │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│                   AI Services Layer                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │ Quantum  │  │Classical │  │  Hybrid  │  │  Neural  │          │
│  │   AI     │  │   LLM    │  │   QML    │  │ Networks │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │  Image   │  │  Video   │  │  Voice   │  │   Code   │          │
│  │ Service  │  │ Service  │  │ Service  │  │ Service  │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│              Quantum Computing Layer                                │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │ Virtual  │  │  Quantum │  │   Time   │  │ Quantum  │          │
│  │ Quantum  │  │Simulator │  │ Crystals │  │Annealing │          │
│  │Computer  │  │ (Qiskit) │  │ Engine   │  │          │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│              Blockchain & Distributed Ledger                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │  Smart   │  │  Runes   │  │   IPFS   │  │ Consensus│          │
│  │Contracts │  │ Protocol │  │ Storage  │  │  Layer   │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│              Virtualization & Infrastructure Layer                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │ Virtual  │  │ Virtual  │  │ Virtual  │  │  Nested  │          │
│  │Hardware  │  │   GPU    │  │ Network  │  │   VMs    │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │Container │  │   VM     │  │  Smart   │  │Superfluid│          │
│  │  Pods    │  │Cluster   │  │  Mesh    │  │  Light   │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│              Advanced Computing Technologies                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │Nanobrain │  │  Whole   │  │Neuromorph│  │ Photonic │          │
│  │ Systems  │  │  Brain   │  │   Chips  │  │Processor │          │
│  │          │  │Emulation │  │          │  │          │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│                     Data Layer                                      │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │PostgreSQL│  │  Redis   │  │ Vector   │  │  Graph   │          │
│  │ (ACID)   │  │ (Cache)  │  │   DB     │  │DB (Neo4j)│          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │  Object  │  │   IPFS   │  │  Ceph    │  │Blockchain│          │
│  │ Storage  │  │(Distrib.)│  │(Software │  │  Nodes   │          │
│  │ (MinIO)  │  │          │  │ Defined) │  │          │          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────────────┐
│              Operations & Monitoring Layer                          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐          │
│  │  AIOps   │  │  MLOps   │  │ DevSecOps│  │  CodeOps │          │
│  │Platform  │  │Pipeline  │  │ Security │  │Automation│          │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘          │
└─────────────────────────────────────────────────────────────────────┘
```

---

## Advanced Feature Categories

### 11. Quantum AI & Computing

**Purpose**: Leverage quantum computing for optimization, machine learning, and cryptography

**Implementation Plan**:
- Virtual quantum computer simulation (up to 50 qubits)
- Quantum circuit design and visualization
- Quantum machine learning algorithms
- Quantum optimization for scheduling and routing
- Quantum random number generation
- Hybrid classical-quantum algorithms

**Key Features**:
- **Quantum Simulators**: Qiskit Aer, Cirq, QuEST integration
- **Quantum Algorithms**: VQE, QAOA, Grover's, Shor's
- **Quantum Neural Networks**: Variational quantum classifiers
- **Quantum Annealing**: D-Wave style optimization
- **Quantum Chemistry**: Molecular simulation
- **Quantum Cryptography**: QKD implementation

**Technologies**:
- Qiskit, Cirq, PennyLane, ProjectQ
- TensorFlow Quantum, Quantum++
- IBM Quantum, AWS Braket APIs
- Custom quantum gate simulators

### 12. Cybersecurity & Quantum Encryption

**Purpose**: Implement military-grade security with quantum-resistant encryption

**Implementation Plan**:
- Post-quantum cryptography (NIST standards)
- Quantum key distribution (QKD) simulation
- Homomorphic encryption for private AI
- Zero-knowledge proof systems
- Multi-factor authentication with biometrics
- Threat intelligence and intrusion detection
- Security information and event management (SIEM)

**Key Features**:
- **Post-Quantum Crypto**: CRYSTALS-Kyber, Dilithium, SPHINCS+
- **Quantum Key Distribution**: BB84, E91 protocols
- **Homomorphic Encryption**: Compute on encrypted data
- **Zero-Knowledge Proofs**: zk-SNARKs for privacy
- **Secure Enclaves**: Intel SGX, AMD SEV
- **Threat Detection**: AI-powered anomaly detection
- **Penetration Testing**: Automated security audits
- **Compliance**: GDPR, HIPAA, SOC 2, ISO 27001

**Technologies**:
- liboqs (Open Quantum Safe)
- Microsoft SEAL, HElib, TFHE
- Circom, snarkjs (zk-SNARKs)
- Snort, Suricata, OSSEC
- ELK Stack, Splunk

### 13. Blockchain & Smart Contracts

**Purpose**: Decentralized data storage, tokenization, and smart contract execution

**Implementation Plan**:
- Multi-chain blockchain integration
- Smart contract deployment and management
- Runes protocol for Bitcoin tokens
- NFT creation and marketplace
- Decentralized identity (DID)
- DAO governance mechanisms
- IPFS/Filecoin distributed storage

**Key Features**:
- **Smart Contracts**: Solidity, Rust, Move
- **Token Standards**: ERC-20, ERC-721, ERC-1155, BRC-20, Runes
- **DeFi Integration**: Swaps, lending, staking
- **NFT Marketplace**: Minting, trading, royalties
- **Oracles**: Chainlink integration for external data
- **Layer 2**: Optimism, Arbitrum, zkSync
- **Cross-Chain Bridges**: Asset transfers between chains
- **IPFS Storage**: Distributed file system

**Technologies**:
- Ethereum, Solana, Polygon, Avalanche
- Hardhat, Truffle, Foundry
- Web3.js, ethers.js
- IPFS, Filecoin, Arweave
- Chainlink, The Graph

### 14. Virtual Infrastructure & Nested Virtualization

**Purpose**: Complete virtualized computing environment with nested capabilities

**Implementation Plan**:
- Virtual machine orchestration
- Container orchestration with Kubernetes
- Virtual GPU allocation
- Virtual quantum computers
- Nested hypervisors (VMs in containers, containers in VMs)
- Software-defined networking
- Virtual hardware emulation

**Key Features**:
- **Virtual Machines**: QEMU/KVM, VMware, Hyper-V
- **Containers**: Docker, Podman, containerd
- **Virtual GPUs**: NVIDIA vGPU, GPU passthrough
- **Virtual Quantum Computers**: Quantum circuit simulation
- **Virtual Networks**: SDN with Open vSwitch
- **Virtual Storage**: Ceph, GlusterFS
- **Nested Virtualization**: Multi-level isolation
- **Resource Management**: CPU/Memory/GPU allocation

**Technologies**:
- QEMU/KVM, libvirt
- Docker, Kubernetes
- NVIDIA vGPU, SR-IOV
- Open vSwitch, Calico
- Ceph, OpenEBS

### 15. Smart Meshing & Networking

**Purpose**: Self-organizing, adaptive network topologies

**Implementation Plan**:
- Mesh network routing algorithms
- Self-healing network capabilities
- Dynamic topology optimization
- Edge computing integration
- 5G/6G network simulation
- Software-defined WAN (SD-WAN)
- Network function virtualization (NFV)

**Key Features**:
- **Mesh Protocols**: BATMAN, OLSR, Babel
- **Self-Healing**: Automatic failover and rerouting
- **Load Balancing**: Intelligent traffic distribution
- **Edge Computing**: Distributed processing
- **QoS Management**: Traffic prioritization
- **Network Slicing**: Virtual network isolation
- **P2P Networking**: Decentralized communication

**Technologies**:
- Open vSwitch, FRRouting
- Istio, Linkerd (Service Mesh)
- ONOS, OpenDaylight (SDN controllers)
- Calico, Cilium (CNI)

### 16. Superfluid Light Computing

**Purpose**: Optical neural networks and photonic processing

**Implementation Plan**:
- Photonic circuit simulation
- Optical neural network models
- Light-based matrix operations
- Quantum optics integration
- Ultrafast signal processing
- Energy-efficient computation

**Key Features**:
- **Photonic Circuits**: Mach-Zehnder interferometers
- **Optical Neural Networks**: Light-based AI inference
- **Coherent Processing**: Phase-based computation
- **Quantum Optics**: Squeezed light, entangled photons
- **High Bandwidth**: Terahertz-scale processing
- **Low Latency**: Speed-of-light computation

**Technologies**:
- Lumerical, MEEP (photonic simulation)
- Custom optical circuit simulators
- Quantum optics libraries

### 17. Nanobrain & Neuromorphic Computing

**Purpose**: Brain-inspired computing with nanoscale components

**Implementation Plan**:
- Memristor-based neural networks
- Spiking neural networks (SNNs)
- Neuromorphic chip emulation
- Brain-computer interface integration
- Synaptic plasticity simulation
- Energy-efficient AI inference

**Key Features**:
- **Memristors**: Analog memory and computation
- **Spiking Neural Networks**: Event-driven processing
- **STDP**: Spike-timing-dependent plasticity
- **Neuromorphic Chips**: Intel Loihi, IBM TrueNorth emulation
- **Low Power**: 1000x energy efficiency vs GPUs
- **Real-time Processing**: Sensory data processing

**Technologies**:
- BindsNET, Norse, snnTorch (SNN frameworks)
- Brian2, NEST (neural simulation)
- Custom memristor simulators

### 18. Whole Brain Emulation

**Purpose**: Simulate entire brain structures and connectomes

**Implementation Plan**:
- Neuronal network simulation
- Connectome mapping
- Synaptic modeling
- Brain-computer interface
- Cognitive architecture implementation
- Memory and learning systems

**Key Features**:
- **Neuronal Models**: Hodgkin-Huxley, Izhikevich
- **Connectome Data**: C. elegans, mouse cortex, human brain atlas
- **Synaptic Plasticity**: LTP, LTD, STDP
- **Brain Regions**: Hippocampus, cortex, cerebellum
- **Cognitive Functions**: Memory, attention, decision-making
- **BCI Integration**: Neural signal processing

**Technologies**:
- NEURON, GENESIS (neural simulators)
- Blue Brain Project, Human Brain Project data
- NeuroML, PyNN
- OpenBCI hardware integration

### 19. Time Crystals & Quantum States

**Purpose**: Exploit time-crystalline states for quantum computing

**Implementation Plan**:
- Time crystal simulation
- Non-equilibrium phase transitions
- Quantum state preservation
- Topological quantum computing
- Quantum error correction with time crystals

**Key Features**:
- **Discrete Time Crystals**: Periodic quantum states
- **Floquet Systems**: Time-periodic Hamiltonians
- **Topological Protection**: Robust quantum states
- **Quantum Memory**: Long-lived coherence
- **Many-Body Localization**: Disorder-induced preservation

**Technologies**:
- QuTiP (Quantum Toolbox in Python)
- Custom time crystal simulators
- Quantum circuit libraries

### 20. Operations Excellence

**Purpose**: Comprehensive DevOps, MLOps, AIOps, and CodeOps

**Implementation Plan**:
- **DevOps**: CI/CD pipelines, infrastructure as code
- **MLOps**: Model versioning, training pipelines, deployment
- **AIOps**: Automated incident detection and resolution
- **CodeOps**: Code quality, automated refactoring
- **DevSecOps**: Security scanning, compliance checking

**Key Features**:
- **CI/CD**: Jenkins, GitLab CI, GitHub Actions, ArgoCD
- **IaC**: Terraform, Ansible, Pulumi
- **Monitoring**: Prometheus, Grafana, Jaeger
- **Logging**: ELK Stack, Loki, Fluentd
- **Model Registry**: MLflow, DVC
- **Feature Store**: Feast, Tecton
- **A/B Testing**: Experimentation platform
- **Canary Deployments**: Gradual rollouts
- **Chaos Engineering**: Resilience testing

**Technologies**:
- Jenkins, GitLab CI, GitHub Actions
- Terraform, Ansible, Pulumi
- Prometheus, Grafana, Jaeger
- MLflow, Kubeflow, Weights & Biases
- SonarQube, Snyk, Aqua Security

---

## Comprehensive AI Tool Inventory

[... Tool Inventory content from provided text ...]

---

## Expanded Docker & DevContainer Configuration

[... Docker & DevContainer content from provided text ...]

---

## Advanced Implementation Details

[... Python/Solidity code blocks from provided text ...]

---

## Self-Healing and Autonomous Systems

[... Autonomous System code block from provided text ...]

---

## IoT Integration System

[... IoT Manager code block from provided text ...]

---

## Complete Environment Variables Configuration

[... Environment Variable blocks from provided text ...]

---

## Updated Change History

### Version 2.0.0 - Advanced Systems Integration (December 2, 2025)

**Major Additions**:

#### Quantum Computing (50+ implementations)
- Virtual quantum computer simulator (50 qubits)
- Quantum algorithms: VQE, QAOA, Grover's, Shor's
- Quantum machine learning with PennyLane
- Quantum chemistry simulation
- Time crystal simulation
- Quantum key distribution (BB84 protocol)
- Hybrid quantum-classical algorithms

#### Advanced Cryptography (25+ implementations)
- Post-quantum cryptography (Kyber, Dilithium, SPHINCS+)
- Quantum key distribution simulation
- Homomorphic encryption (computing on encrypted data)
- Zero-knowledge proofs (zk-SNARKs)
- Secure enclaves (SGX, SEV simulation)

#### Blockchain & Web3 (30+ tools)
- Multi-chain support (Ethereum, Solana, Polygon, Bitcoin)
- Smart contract templates (ERC-20, ERC-721, Runes)
- IPFS/Filecoin integration
- DeFi protocols integration
- NFT marketplace functionality
- Runes protocol for Bitcoin tokens
- Chainlink oracle integration

#### Virtualization & Infrastructure (25+ tools)
- Complete virtual infrastructure stack
- Nested virtualization support
- Virtual GPU allocation
- Virtual quantum computers
- Software-defined networking
- Container orchestration with Kubernetes
- Service mesh (Istio, Linkerd)

#### Smart Networking (20+ tools)
- Mesh network protocols
- Self-healing network capabilities
- Software-defined WAN
- Network function virtualization
- Edge computing integration
- Dynamic topology optimization

#### Advanced Computing Technologies
- **Superfluid Light Computing**: Optical neural networks, photonic processors
- **Nanobrain Technology**: Memristor-based networks, neuromorphic chips
- **Whole Brain Emulation**: Neural simulation, connectome mapping
- **Time Crystals**: Non-equilibrium quantum states

#### Operations Excellence (55+ tools)
- **DevOps**: CI/CD (Jenkins, GitLab, GitHub Actions, ArgoCD)
- **MLOps**: Model management (MLflow, Kubeflow, DVC, W&B)
- **AIOps**: Automated incident detection and resolution
- **CodeOps**: Automated code quality and refactoring
- **DevSecOps**: Security scanning and compliance

#### Autonomous & Self-Healing Systems
- MAPE-K architecture (Monitor, Analyze, Plan, Execute, Knowledge)
- Self-healing policies for 7 failure types
- Automated anomaly detection
- Predictive failure analysis
- Root cause analysis engine
- Automatic remediation actions
- Rollback capabilities
- Feedback loop system
- Continuous adaptation and learning
- Knowledge base management

#### IoT Integration
- Comprehensive IoT device management
- Support for multiple device types (sensors, actuators, gateways, cameras, robots)
- MQTT protocol support
- Edge AI processing
- Automation rules engine
- Predictive maintenance
- Energy optimization
- Device group management
- Real-time data streaming
- IoT security management

**Docker & Kubernetes Configurations**:
- Quantum computing service containers
- Blockchain node containers (Ethereum, IPFS)
- Security service containers (IDS, SIEM, Vault)
- Comprehensive Kubernetes deployments
- Horizontal pod autoscaling
- StatefulSets for blockchain nodes
- Persistent volume management

**Infrastructure as Code**:
- Terraform modules for all components
- Ansible playbooks for configuration
- Multi-environment support (dev, staging, production)

**Environment Variables**:
- Quantum computing configuration
- Blockchain network settings
- Security and encryption parameters
- Virtualization settings
- IoT device management
- Automation and autonomy configuration

**Tool Inventory Expansion**:
- Quantum & Advanced Computing: 20 tools
- Cybersecurity & Encryption: 25 tools
- Blockchain & Web3: 30 tools
- Virtualization & Infrastructure: 25 tools
- Networking & Mesh: 20 tools
- DevOps & Operations: 35 tools
- MLOps & Model Management: 20 tools

**Total Tools Tracked**: 295+ AI and infrastructure tools across 17 categories

**Architecture Enhancements**:
- 12-layer architecture (from 8 layers)
- Quantum security layer
- Blockchain and distributed ledger layer
- Advanced computing technologies layer
- Operations and monitoring layer with AIOps

**Key Features**:
- Full autonomy and self-healing capabilities
- Quantum-resistant security
- Decentralized data storage
- Edge AI processing
- Real-time adaptation through feedback loops
- Predictive analytics and failure prevention
- Cross-system coordination
- IoT ecosystem integration

---

## Next Phase: Implementation Priorities

### Phase 1: Foundation (Current → Month 3)
1. ✅ Complete documentation structure
2. ⏳ Set up development environment with all DevContainers
3. ⏳ Initialize Terraform infrastructure
4. ⏳ Deploy basic Kubernetes cluster
5. ⏳ Set up CI/CD pipelines
6. ⏳ Implement core authentication and API gateway

### Phase 2: Quantum & Security (Months 4-6)
1. Implement quantum simulator with Qiskit
2. Deploy post-quantum cryptography
3. Set up homomorphic encryption services
4. Implement zero-knowledge proof systems
5. Deploy quantum key distribution
6. Set up security monitoring (IDS/SIEM)

### Phase 3: Blockchain & Web3 (Months 7-9)
1. Deploy Ethereum nodes
2. Create smart contract templates
3. Integrate IPFS storage
4. Implement wallet service
5. Deploy Runes protocol support
6. Create NFT marketplace

### Phase 4: AI Services & IoT (Months 10-12)
1. Deploy LLM services
2. Implement image/video generation
3. Set up IoT device management
4. Deploy edge AI processing
5. Create automation rules engine
6. Implement predictive maintenance

### Phase 5: Autonomy & Operations (Months 13-15)
1. Implement MAPE-K architecture
2. Deploy self-healing systems
3. Set up AIOps platform
4. Implement MLOps pipelines
5. Create feedback loop systems
6. Deploy autonomous orchestration

### Phase 6: Advanced Technologies (Months 16-18)
1. Implement neuromorphic computing simulation
2. Deploy brain emulation components
3. Set up optical computing simulations
4. Implement time crystal simulations
5. Advanced quantum algorithms
6. Multi-system coordination

---

## Documentation Status

**Completion**: 95%
**Last Updated**: December 2, 2025
**Next Review**: December 9, 2025
**Version**: 2.0.0

**Outstanding Items**:
- Detailed API documentation
- User interface mockups
- Performance benchmarking results
- Security audit reports
- Compliance certifications
- User guides and tutorials

This documentation will continue to evolve as the project develops, with all changes tracked in the Change History section.

## Licence

This repository follows the Aetherius OS open-core multi-licence model:
AGPL-3.0-or-later by default, Apache-2.0 for designated foundation paths, and
commercial terms for designated modules. See [LICENSE](LICENSE) and
[LICENSING.md](LICENSING.md).

## Estate maps and inspiration

- [Absorption deletion record](docs/ABSORPTION-DELETION-RECORD-2026-12-23.md) — 12 old repos absorbed, de-duplicated, and deleted after snapshots; LedgerLands + football-card-game tracked in `apps/`; Architecture of Shadows PDF book in `books/`.
- [Aetherius Athena Athletics app](docs/audit/ATHENA-APP-INGEST-2026-12-23.md) — 20 coaching drills absorbed from Athena Project Requirements Batches 24–25 (throws/hurdles/steeplechase), safety/tracking data and practice logging; 4 tests passed in workflow `51306170029`.
- `tools/estate_architecture_mapper.py` — structural map of apps/tools/tests/imports to 17 layers with explicit uncovered layers (3 tests)
- `tools/architecture_registry.py` — validates 17 layers / 9 profiles / 29 namespaces, requirement-to-layer crosswalk and explicit uncovered namespace report (5 tests)
- [Autonomous Systems OS reference baseline](docs/reference/AUTONOMOUS-SYSTEMS-OS-BASELINE.md) — 30-section autonomous OS inventory mapped as reference only; 16 layers, AS-001–400 capability concepts, A0–A9 autonomy levels, 52 ecosystems, 23 requirement fields; no autonomy/safety-certification/parity claim (5 tests).
- [Sound Engine OS reference baseline](docs/reference/SOUND-ENGINE-OS-BASELINE.md) — 37-section audio/DAW/DSP/spatial/AI/hardware inventory mapped as reference only; 31 benchmarks, ASE-001–048 module proposals, 7 settings groups, 16 phases; no engine/latency/parity claim (5 tests).
- [ChatGPT / OpenAI ecosystem reference baseline](docs/reference/OPENAI-ECOSYSTEM-BASELINE.md) — 31-section OpenAI/ChatGPT AI-native inventory mapped as reference only; 37 apps/platforms, 29 OS gaps, 43 recommended apps, 6 settings groups, 3 modes; no OS/parity claim (5 tests).
- [IoT, Robotics and Machine Learning OS reference baseline](docs/reference/IOT-ROBOTICS-ML-OS-BASELINE.md) — 27-section cyber-physical OS inventory mapped as reference only; 16 layers, 250 numbered app/engine concepts (IOT 60/ROB 80/ML 80/SIM 30), 58 settings categories; no deployment/safety certification/parity claim (5 tests).
- [Game Engine OS reference baseline](docs/reference/GAME-ENGINE-OS-BASELINE.md) — 32-section game engine/runtime/simulation inventory mapped as reference only; 35 benchmark ecosystems, 18 layers, GE-APP-001–100, 20 phases; no engine/runtime/parity claim (5 tests).
- [Graphics Engine OS reference baseline](docs/reference/GRAPHICS-ENGINE-OS-BASELINE.md) — 22-section graphics kernel/rendering/compositor/application inventory mapped as reference only; GFX-001–200 app concepts, 20 core services, 7 settings groups, 12 phases; no GPU/engine/parity claim (5 tests).
- [Video Engine OS reference baseline](docs/reference/VIDEO-ENGINE-OS-BASELINE.md) — 38-section video/film/broadcast/VFX/AI/streaming inventory mapped as reference only; 31 enumerated engines (source summary says 30), 27 system apps, 48 settings groups, 18 phases; no codec/engine/parity claim (5 tests).
- [Nostr OS reference baseline](docs/reference/NOSTR-OS-BASELINE.md) — 35-section Nostr ecosystem/OS architecture inventory mapped as reference only; 15 layers, 84 current + 13 legacy NIPs, 61 subsystem concepts, 20 phases; no universal Nostr OS/parity claim (5 tests).
- [Blockchain OS reference baseline](docs/reference/BLOCKCHAIN-OS-BASELINE.md) — 32-section decentralised ledger/wallet/DeFi/identity/storage/AI/industry inventory mapped as reference only; BOS-001–450 provisional capabilities, 42 platforms, 13-layer stack; no deployment/financial/parity claim (5 tests).
- [Ternary computer OS reference baseline](docs/reference/TERNARY-OS-BASELINE.md) — 32-section balanced/unbalanced ternary architecture inventory mapped as reference only; HW-001–030, TRI-001–045 app concepts, 9-layer stack, 18 roadmap phases; no native hardware/parity claim (5 tests).
- [Quantum computing OS reference baseline](docs/reference/QUANTUM-OS-BASELINE.md) — 30-section hybrid classical–quantum architecture inventory mapped as reference only; 38 platforms, 16 layers, 15 unified engine proposals, 18 roadmap phases; no quantum advantage/parity claim (5 tests).
- [Cybersecurity OS reference baseline](docs/reference/CYBERSECURITY-OS-BASELINE.md) — 41-section defensive/offensive/forensics/SOC/AI-security inventory mapped as reference only; HW-001–030, AISEC-001–050, 15-layer stack, 37 proposed apps; no certification/parity claim (5 tests).
- [Microsoft 365 / Office ecosystem reference baseline](docs/reference/MICROSOFT365-ECOSYSTEM-BASELINE.md) — 41-section Microsoft 365 inventory mapped as reference only; 120 app/service entries, 8 architecture layers, 40 EXT proposals, 22 registry fields; no OS/parity claim (5 tests).
- [Adobe ecosystem reference baseline](docs/reference/ADOBE-ECOSYSTEM-BASELINE.md) — 32-section Adobe creative/document/enterprise inventory mapped as reference only; 24 Creative Cloud apps, 16 proposed studios, 50 ADB domains, 58 open-source foundations; no OS/parity claim (5 tests).
- [Autodesk ecosystem reference baseline](docs/reference/AUTODESK-ECOSYSTEM-BASELINE.md) — 52-section Autodesk CAD/BIM/CAM/CAE/VFX/APS inventory mapped as reference only; 28 shared-engine proposals, 9 phases, 16 cross-device targets, 67 open-source foundations; no OS/parity claim (5 tests).
- [Universal OS master architecture reference baseline](docs/reference/UNIVERSAL-OS-MASTER-BASELINE.md) — Omarchy-adjacent project survey + 60-section master OS architecture/feature inventory mapped as reference only; 20-layer target, 20 deployment modes, 25 management app concepts, 25 registries, 12 completion criteria; no implementation/verification claim (5 tests).
- [Amazon ecosystem reference baseline](docs/reference/AMAZON-ECOSYSTEM-BASELINE.md) — 22-section Amazon Fire OS/Vega/AWS/Alexa/commerce/robotics/satellite inventory mapped as reference only; 40 missing-capability proposals, 19 project mappings, 39 namespace proposals; no single-OS or parity claim (5 tests).
- [IBM ecosystem reference baseline](docs/reference/IBM-ECOSYSTEM-BASELINE.md) — 35-section IBM enterprise/mainframe/cloud/AI/quantum inventory mapped as reference only; IBM-001–050 concepts, 32 native app concepts, 14 project mappings; no consumer OS or parity claim (5 tests).
- [Manus AI reference baseline](docs/reference/MANUS-AI-BASELINE.md) — 44-section Manus autonomous-agent/cloud-computer inventory mapped as reference only; EXT-001–050 proposals, 28 mappings, execution/connectors/settings/security; not an OS or parity claim (5 tests).
- [OpenCode AI development environment reference baseline](docs/reference/OPENCODE-ECOSYSTEM-BASELINE.md) — 22-section OpenCode apps/agents/models/tools/MCP/plugins/skills/settings/security/integration inventory mapped as reference only; not an OS or parity claim (5 tests).
- [Grok / xAI ecosystem reference baseline](docs/reference/GROK-ECOSYSTEM-BASELINE.md) — 20-section Grok/Grok Bot/Grok Build inventory mapped as reference only; GB-EXT-001–130 proposed capabilities, agents, cloud computer, settings, enterprise/security; no OS/parity claim (5 tests).
- [Claude AI ecosystem reference baseline](docs/reference/CLAUDE-ECOSYSTEM-BASELINE.md) — 28-section Claude/Anthropic architecture inventory mapped as reference only; apps, intelligence, agents, MCP, memory/Dreams, skills, hooks, settings, security, API and extensions; not a bootable OS or parity claim (5 tests).
- [Alternative operating systems reference baseline](docs/reference/ALTERNATIVE-OS-BASELINE.md) — 15-section independent/experimental/security/real-time/distributed OS inventory mapped as reference only; 152 registry entries, ARC-001–040, CFG-001–100, ADV-001–060, 24-layer proposal, 34 modes; no parity/verification claim (5 tests).
- [Samsung ecosystem reference baseline](docs/reference/SAMSUNG-ECOSYSTEM-BASELINE.md) — 50-section One UI/Galaxy/Knox/SmartThings/Tizen inventory mapped as reference only; 18 platforms, 60 SAM-EXT proposals, 12 domains; no firmware/parity claim (5 tests).
- [BSD family reference baseline](docs/reference/BSD-ECOSYSTEM-BASELINE.md) — 38-section FreeBSD/OpenBSD/NetBSD/DragonFly and derivatives inventory mapped as reference only; 22 family entries, 22 unique BSD technologies, 24 adoption priorities; Apple/XNU distinction and not parity/porting (5 tests).
- [Omarchy OS reference baseline](docs/reference/OMARCHY-ECOSYSTEM-BASELINE.md) — 25-section Arch Linux/Hyprland desktop inventory mapped as reference only; 40 OMA proposed mechanisms, app/settings/tablet/mobile/cross-platform crosswalk; not parity or installed package manifest (5 tests).
- [Hermes OS / Hermes Agent reference baseline](docs/reference/HERMES-ECOSYSTEM-BASELINE.md) — 20-section Hermes/Nous Research inventory mapped as reference only; 74 temporary HM IDs, 23 tool categories, 32 settings categories, 52 advanced AI-native proposals; not a complete OS or parity claim (5 tests).
- [HarmonyOS ecosystem reference baseline](docs/reference/HARMONYOS-ECOSYSTEM-BASELINE.md) — 25-section HarmonyOS/OpenHarmony/EMUI/HMS inventory mapped to architecture, 13 platform entries, 10 patterns, 35 beyond-Harmony proposals, 19 registry fields (5 tests; baseline only, not parity).
- [Google ecosystem reference baseline](docs/reference/GOOGLE-ECOSYSTEM-BASELINE.md) — 47-section ChromeOS/Android/Google inventory mapped to architecture, 22 platforms, 21 research sources, AOS-G-001–100 (5 tests; baseline only, not parity).
- [Linux ecosystem reference baseline](docs/reference/LINUX-ECOSYSTEM-BASELINE.md) — 50-section Linux inventory mapped to Aetherius layers/owners/namespaces, 19 distribution categories, 12 domains, 22 research registries, EXT-001–070 (5 tests; baseline only, not parity).
- [Microsoft ecosystem reference baseline](docs/reference/MICROSOFT-ECOSYSTEM-BASELINE.md) — 40-section Microsoft inventory mapped to Aetherius layers/owners/namespaces, 29 platforms, EXT-001–050 and 58 proposed prefixes (5 tests; baseline only, not parity).
- [Apple ecosystem reference baseline](docs/reference/APPLE-ECOSYSTEM-BASELINE.md) — 29-section Apple inventory mapped to Aetherius layers/owners/namespaces with explicit gap statuses (5 tests; baseline only, not parity).
- [Estate → Architecture Map](docs/architecture-map/ESTATE-ARCHITECTURE-MAP.md) — structural map of 145 apps, 63 tools, 12 legacy imports, 6 registries, 17 Python test files (90 cases) and kernel tests across the 17 layers; 9 unpopulated layers explicitly listed (workflow `51311191087`).
- [Ecosystem governance gates](docs/ECOSYSTEM-GOVERNANCE-GATES.md) — requirement evidence registry, canonical authority enforcement, separated completion metrics and fail-closed release gate (7 tests).
- [Master Aetherius Architecture Registry](docs/MASTER-AETHERIUS-ARCHITECTURE-REGISTRY.md) — owner-supplied layered OS/ecosystem architecture baseline, proposed namespaces and ownership; targets only, reconciliation pending.
- [LedgerLands + Football Card Game app slices](docs/APP-SLICES-LEDGERLANDS-FOOTBALL.md) — tracked product sources in `apps/` plus `@aetherius` integration slices; catalogue 150 dirs / 142 slices; workflow 51297297893 passed.
- [Absorbed legacy repositories](docs/absorbed/INDEX.md) — 12 old repositories safely imported into `legacy-imports/` (6,767 files; secret/cache/log exclusions recorded) with per-repo absorption reports, dedupe report and licence notices.
- [Legacy import licence notices](legacy-imports/LICENSE-NOTICES.md) — source licences retained; QVA-merged marked reference-only (no licence supplied).
- [Fork Provenance Index](docs/FORK-PROVENANCE-INDEX.md) — live GitHub API provenance ingestion for all 353 forks (353 other-user upstreams): parent URL/owner, licence, head SHA, sizes; per-project `UPSTREAM-PROVENANCE.json`. Workflow: `.github/workflows/fork-provenance-ingest.yml` + `tools/fork_provenance_ingest.py`. **Provenance ingested; source code not vendored.**
- [Fork Absorption Map](docs/FORK-ABSORPTION-MAP.md) — every forked repository routed to one project and one layer.
- [Fork Intake Index](docs/FORK-INTAKE-INDEX.md) — per-project intake manifests (`docs/FORK-INTAKE.md` / `.json`) now live in each of the 11 target project repositories; verified by `tools/verify_fork_intake.py`. See [sync status](docs/FORK-INTAKE-SYNC-STATUS.md): 11/11 direct-pushed (Poietek and Universal-Bridge retried successfully after token scope refresh).
- [Platform Layers](docs/PLATFORM-LAYERS.md) — containers, Docker containers, front end, back end, full stack, database, network, blockchain, Nostr/onion router.
- [Inspiration Register](docs/INSPIRATION-REGISTER.md) — science, technology, inventions/patents, theories, fiction, film, anime, games, books, history and art (clearly labelled; inspiration only).
- [Live Research Feed](docs/LIVE-RESEARCH-FEED-2026-12-22.md) — public web/HN/arXiv/Wikipedia/YouTube-RSS scan and live URL checks.
- [Verification Snapshot](docs/VERIFICATION-SNAPSHOT-2026-12-22.md) — what was tested locally/CI, failures fixed and limits.
- [Estate Structure](docs/ESTATE-STRUCTURE.md) — main projects, apps, book; Pi-Agent foundation → Aetherius One; IDE → Aetherius OS + Aetherius One + standalone IDE; hive-mind → Genesis + Aetherius OS + Aetherius One.
- [Starred Repo Absorption Map](docs/STARRED-REPO-ABSORPTION-MAP.md) — the 28 starred repos + Athena app alias, destinations, actions, analysis and deletion gate.
- [Agent Communication Bridge](docs/AGENT-COMMUNICATION-BRIDGE.md) — Genesis/hive-mind agent language bridge (ATSM, MCP, A2A, FIPA-ACL/KQML, AgentSpeak/Jason, Gobble spec-gated).

## Activation and security

- [Service Activation & Ports](docs/SERVICE-ACTIVATION-AND-PORTS.md) — 24 services/ports, 5 plugin groups, simulation + live probes.
- [Nostr, Blockchain & Onion Router](docs/NOSTR-BLOCKCHAIN-ONION-ROUTER.md) — BIP340/NIP-01, evidence ledger, read-only chain/relay probes, onion SIM_ONLY.
- [Security Activation Audit](docs/SECURITY-ACTIVATION-AUDIT.md) — secret scan, loopback validation, cyber gates and honest limits.

## Audit

- [Master Conversation-to-Repository Audit](docs/audit/README.md) — recovered continuity gaps, BitNet/halving, Quantum OS, 405 GEN inventory summary, 200 EXT candidates, export blocker.

## TODO

- [AI Handoff TODO](TODO_AI_HANDOFF.md) — remaining app/OS/platform build items and known gaps.

## Blockchain end goal

- [Cross-Chain Consensus End Goal](docs/CROSS_CHAIN_CONSENSUS_GOAL.md) — owner ordos.io-inspired end goal; simulation built, live chains remain owner-gated.

## Data policy

- [Decentralised Data Policy](docs/DECENTRALISED_DATA_POLICY.md) — all persistent data is on-chain or on Nostr (encrypted for private); no central app DB.

## Governance

- [Governance, Compliance, KYC & Modes](docs/GOVERNANCE_AND_COMPLIANCE.md) — restricted/standard/unrestricted + KYC/no-KYC, consensus, hard invariants.

## Onboarding

- [Onboarding & Network ID](docs/ONBOARDING_AND_NETWORK_ID.md) — unique AI permit at username, OS + government-ID commitment, payment-only Network ID; browser/everyday no Network ID.

## Implemented tools

- `tools/ai_model_registry.py` — 57 AI model types and 43 learning paradigms with status/validation and SPEC_REQUIRED ambiguous owner terms (5 tests; catalogue, not trained models)
- `tools/generative_protocols.py` — 25 AI protocol contracts; 11 deterministic local baselines emit valid text/email/PNG/WAV/GIF/DXF/STL/code/plan/summary/classify outputs; 14 contract-only return MODEL_REQUIRED (6 tests)
- `tools/mesh_network.py` — multi-hop mesh simulation: fragmentation/reassembly, quality/balanced routing, dedupe, TTL, store-and-forward; opaque ciphertext relays (6 tests)
- `tools/smart_network.py` — smart network selection: profiles (realtime/bulk/emergency/low_power/private), metric scoring, eligibility, circuit breaker/failover/offline flush (6 tests)
- `tools/communication_service.py` — E2E-encrypted messaging, attachments, groups, call signalling and media frames over simulated WiFi/Bluetooth/cellular/satellite/internet-relay/mesh transports with offline queue/fallback (8 tests; transports simulated, crypto local not audited, not certified NIP-44)
- `tools/estate_protocols.py` — BIP340/NIP-01, evidence ledger, simulated onion (4 tests)
- `tools/private_nostr_envelope.py` — secp256k1 ECDH + ChaCha20 + HMAC envelope, not certified NIP-44 (4 tests)
- `tools/private_message_service.py` — E2E callback-encrypted DM envelopes, simulated relay queue, inbox/read/thread/delete, no plaintext stored (5 tests)
- `tools/cross_chain_consensus_sim.py` — quorum bridge simulation (4 tests)
- `tools/resource_fabric.py` — unified resource allocator/accounting (5 tests)
- `tools/os_kernel_sim.py` — microkernel simulation (5 tests)
- `tools/governance_policy.py` — modes/KYC/consensus (6 tests)
- `tools/onboarding_network_id.py` — payment-only Network ID (5 tests)
- `tools/app_chain_nostr_integration.py` — chain/Nostr routing (6 tests)

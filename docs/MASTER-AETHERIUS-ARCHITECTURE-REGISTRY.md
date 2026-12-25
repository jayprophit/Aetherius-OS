# Master Aetherius Architecture & Requirements Registry (owner-supplied baseline)

**Date:** 2026-12-23
**Status:** `OWNER_SUPPLIED_PROPOSED_ARCHITECTURE_BASELINE` — not an independent completion audit and not yet a reconciled per-requirement crosswalk.
**Source:** Owner-pasted **Aetherius OS — Advanced Universal Operating System Architecture** document.

> This baseline records the target architecture and requirement domains. It does not claim that every listed technology is installed, tested or production ready. Every new requirement must be reconciled against existing permanent IDs before adoption.

## 1. Master layered architecture

| Layer | Scope |
|---|---|
| Physical & virtual hardware | CPU/GPU/NPU/FPGA/QPU, memory, storage, networking, sensors, embedded devices, VMs |
| Firmware, boot & installation | UEFI/BIOS/ARM boot, bootloader, secure/measured boot, TPM, installer, partitioning, atomic updates, recovery, ISO/VM/OEM images, network boot |
| Kernel | Process/scheduling, virtual memory, interrupts, syscalls, IPC, drivers, VFS, networking, isolation, virtualisation, power, resource governance, reliability, observability, real-time |
| Hardware abstraction | CPU/GPU/accelerator discovery, capability negotiation, graphics/compute APIs, device and driver isolation, sensors, power profiles, remote hardware |
| Virtualisation & compatibility | KVM, QEMU, Xen/Apple virtualisation, Firecracker, Wine/Proton, Box64/FEX, Waydroid, WebAssembly/WASI/Wasmtime, OCI/Podman/containerd, Kubernetes/K3s, gVisor/Kata |
| Universal runtime | Native, managed and portable language runtimes, SDKs, package/dependency resolution, lifecycle, permissions, cross-compilation |
| System services | Service/process/user/identity/session/settings/notification/event/task/package/application/permission/device/clipboard/search/accessibility/localisation/time/printing/media/diagnostics/backup/recovery/licence/automation/resource/policy engines |
| Data & storage | ext4/Btrfs/ZFS/F2FS/NTFS/exFAT, FUSE, SQLite/PostgreSQL/DuckDB/Arrow/Parquet/RocksDB, vector/semantic stores, RDF/SPARQL, S3-compatible, IPFS, CRDT/Syncthing; provenance, lineage, encryption, retention, portability |
| Networking & distributed computing | TCP/IPv6, HTTP/2/3/QUIC, WebRTC, gRPC/GraphQL, NATS/MQTT/Kafka, WireGuard/TLS/mTLS, libp2p, mDNS, Matter/Thread, Kubernetes/Ray, Raft, OPC UA/Modbus, RTP/VoIP/RDP/VNC |
| Security, privacy & sovereignty | TPM/secure elements, secure/measured boot, kernel isolation, sandboxing, passkeys/MFA, firewall/VPN, encryption, secrets vault, AI prompt-injection/tool gates, supply-chain signing/SBOM, RBAC/ABAC/OIDC/SAML, PQC migration, audit, child/financial protections |
| AI-native OS intelligence (Aetherius ONE) | Model registry/routing, local/remote inference, multimodal agents, memory, knowledge/RAG, planning, reasoning, research, coding, personalisation, simulation, evaluation, safety, budgets, voice/gesture interfaces |
| Persistent intelligence (Genesis) | Organism, Model and Human cooperating via shared identity/memory/governance/evidence, with Agent Bridge as external action boundary |
| Agent Bridge | Controlled adapters for models, OS, apps, web, files, dev, databases, hardware, robotics, IoT, cloud, finance, enterprise, science, remote workers; every action traceable and permissioned |
| UI / UX | Adaptive desktop, tablet, mobile and spatial environments; window/compositor/launcher/taskbar/dock/widgets/workspaces/accessibility; shared design system |
| Store & application ecosystem | Apps, games, models, agents, skills, plugins, drivers, themes, workflows, datasets, templates, courses, assets, APIs, VMs, containers, scientific tools, manufacturing; signing, reviews, licences, billing, refunds, rollback |
| Development environment (IDE) | Editor, LSP/DAP, terminals, Git, build/test/security, AI agents, notebooks, visual/electronic/3D/hardware design, cloud/remote workspaces, requirements, CI/CD |
| Scientific & engineering stack | Maths/HPC/data/ML, physics/chemistry/materials/biology, CAD/BIM/CFD/FEA, electronics/FPGA, robotics/simulation, geospatial/astronomy, quantum, graphics, manufacturing, energy, optimisation |

## 2. Deployment profiles

Bare metal · VM guest · host application · browser/PWA · Android/iOS clients · embedded/IoT/robotics · cloud · edge/server · offline. All share identity, APIs, runtime, AI, permissions and sync where supported. Universal compatibility means a common architecture with platform-specific implementations, not one binary for all hardware.

## 3. Canonical ownership — proposed

| Project | Proposed responsibility |
|---|---|
| Aetherius-OS | Core OS, kernel integration, system services, UX, applications, compatibility, store infrastructure |
| Aetherius-ONE | AI orchestration, model routing, agents, multimodal and resource governance |
| Genesis | Persistent intelligence: Organism, Model, Human, shared identity/memory/governance |
| Genesis-Model | First-party models, data/tokenisation, training, inference, benchmarks |
| Agent-Bridge | Secure execution, permissions, approvals, adapters, isolation, audit |
| IDE-Workspace | Universal development environment and web workspace |
| Pi-Agent | Transitional runtime/harness foundation, progressively consolidated into Aetherius-ONE |
| Hive Mind | Shared agent communication/collaboration fabric |
| MAT | Materials science, chemistry and scientific knowledge |
| Codex | Structured knowledge, documentation and research infrastructure |
| Craft Anything | Design, creation, engineering and manufacturing reference |
| Genesis World | Simulation and virtual-world infrastructure |

These ownership assignments are proposals and require versioned interface contracts before enforcement.

## 4. Requirement namespaces (proposed; reconciliation required before permanent use)

`INF` (existing 620 infrastructure), `KRN`, `HW`, `BOOT`, `SYS`, `RUN`, `VIRT`, `NET`, `SEC`, `PRIV`, `DATA`, `DIST`, `UI`, `ACC`, `AI`, `GEN`, `BRG`, `IDE`, `APP`, `STORE`, `SCI`, `ENG`, `ROB`, `QNT`, `TER`, `SUS`, `GOV`, `QA`, `REL`.

No numeric IDs are allocated here; existing permanent IDs must be preserved and overlaps cross-referenced rather than double-counted.

## 5. Lifecycle and evidence fields

Requirement lifecycle: discovered/registered → specified with acceptance criteria → designed/implemented → functionally tested/integrated → security/regression verified → independently verified → published/operationally accepted.

Every requirement record must carry: permanent ID, source, description, acceptance criteria, owner, dependencies, implementation files, commit SHA, test evidence, independent verification, integration evidence, release status and known limitations.

The existing **620/620 evidence mapping** and **620/620 independent functional acceptance** targets remain targets, not current verified progress. L0–L7 maturity classification remains in force.

## 6. Decisions requiring owner confirmation

- Linux as initial production kernel plus independent experimental kernel programme.
- Shared portable runtime and common platform contract across projects.
- Reconciliation of proposed namespaces with existing GMR/INF registries.
- Repo boundary/naming changes; no new repositories are created by this document.

## 7. Known gaps / related records

- `docs/audit/UNIFIED-ECOSYSTEM-GAP-REGISTER.md` — prioritized critical/high gaps and engineering order.
- `docs/audit/ATHENA-CONVERSATION-INGEST-2026-12-23.md` — conversation ingestion and image limitations.
- `docs/KERNEL-HAL-PREFLIGHT.md` — fail-closed HAL and arm64 CI.
- `docs/APP-SLICES-LEDGERLANDS-FOOTBALL.md` — absorbed app products/slices.
- `docs/ABSORPTION-DELETION-RECORD-2026-12-23.md` — old-repo snapshots and deletions.

**Completion status:** architecture baseline recorded only; full 620/620 verification, independent audit and implementation across the listed domains remain open.

## Architecture reconciliation v3.0 (2026-12-25)

The machine-readable reconciled registry is
[`docs/architecture/canonical-architecture.v1.json`](architecture/canonical-architecture.v1.json),
validated by `tools/canonical_architecture.py` and `tests/test_canonical_architecture.py`.

It preserves all 17 legacy layer identifiers through an explicit crosswalk to the
20-layer expanded architecture, preserves the nine legacy deployment profiles and
maps them to the expanded deployment targets, keeps existing namespaces and
permanent requirement IDs, resolves ARC-F001–ARC-F016 in a machine-readable record,
integrates Parent/Child/Grandchild and VM-A/VM-B/HyperVM contracts, and separates
L0–L7 authority levels from I0–I15 innovation maturity and evidence status.

Reconciliation in this registry is not independent functional qualification.
Poietek and Universal Bridge remain transitional subsystems assigned through
Aetherius OS/Poietek with licensing boundaries preserved; authorised predecessor
repository retirement still requires the established preservation, parity and
independent acceptance gates.

### Decentralised fabric reconciliation

The proposed Aetherius Universal Decentralised Fabric (AUDF) is registered as an
internal Aetherius OS subsystem, not another repository or canonical project.
Protocol candidates (Nostr, ActivityPub, AT Protocol, Matrix, libp2p, IPFS and
optional ledger adapters) are tracked as unintegrated adapter candidates; blockchain
is explicitly optional and never mandatory for ordinary OS operation.

Local-first foundations implemented in `tools/audf_fabric.py` are limited to event
store/replay checks, deterministic LWW CRDT merge, capability attenuation,
protocol-adapter registration and offline outbox/fallback routing. Live network
transports, production cryptography, DID resolution, consensus and digital-economy
operations remain unqualified and require separate implementation and independent
acceptance. Regression coverage is in `tests/test_audf_fabric.py`.

### Stage 20 decentralised infrastructure extension (2026-12-25)

ARC-F017–ARC-F036 are recorded in the machine-readable registry, with layer-scope
extensions mapped onto existing L02–L20 layers (no additional layer IDs) and 12
proposed Stage 20 shared contracts mapped to the existing 12 shared contracts.
Nostr, ActivityPub, AT Protocol, Matrix, libp2p, IPFS, consensus/ledger, mesh/onion,
distributed identity, privacy-enhancing computation, post-quantum agility, digital
economy, service discovery, offline recovery, distributed updates, cross-protocol
identity and moderation remain adapter/integration candidates, not deployed networks.

Implemented local foundations:
- `tools/audf_fabric.py` — event store/replay checks, LWW CRDT, protocol adapter
  interface, local-first/offline outbox routing with bounded retry/dead-letter,
  attenuated capability grants and caller-supplied verification hooks.
- `tools/audf_protocols.py` — protocol registry, version/capability negotiation,
  trusted service discovery/revocation and threshold update-manifest verification
  with caller-supplied signature verifiers and expiry checks.

Limitations remain explicit: no live protocol transports, production cryptography,
DID resolution, consensus/finality, wallets or distributed benchmarks are claimed;
blockchain stays optional. Tests: `tests/test_canonical_architecture.py` (13),
`tests/test_audf_fabric.py` (6), `tests/test_audf_protocols.py` (3).

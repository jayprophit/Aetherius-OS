# Aetherius OS

**One ecosystem. One coherent experience. Modular, user-controlled computing.**

Architecture and product charter **v3.0 — 25 December 2026**

**Development status: `NOT_RELEASABLE`.** This document defines the target product and acceptance criteria. It is not a claim of competitive superiority, certification or completed implementation. Consult revision-bound evidence and release gates before relying on any capability.

## 1. Mission

Aetherius OS aims to unite personal computing, professional productivity, artificial intelligence, creative production, software engineering, scientific research, communications, commerce and distributed infrastructure in one coherent environment. Users should be able to complete entire workflows without maintaining dozens of disconnected applications, accounts and subscriptions. External services remain optional and interoperable; one experience does not require one monolithic executable or one mandatory cloud provider.

Design principles: **local-first, offline-capable, privacy-preserving, accessible, modular, energy-efficient, secure by default, portable, recoverable, transparent about evidence, and extensible through documented interfaces.** Prefer owner-original implementations where justified; reuse compatible standards and third-party components rather than unnecessarily rebuilding mature technology.

## Foundational architecture — AI-native heterogeneous operating system

Aetherius OS is intended to be an owner-original operating system designed from firmware and kernel upwards for binary, ternary and quantum computing, with AI integrated into system architecture rather than confined to applications. Conventional binary hardware is the initial boot and control substrate; native ternary hardware and quantum processors require separately qualified hardware, drivers and execution contracts. This is a target architecture, not a claim that these capabilities currently exist.

### Kernel-level intelligence and authority

Genesis supplies intelligent planning, workload classification, adaptive resource recommendations, fault diagnosis and optimisation through authenticated, bounded system interfaces. Deterministic privileged kernel mechanisms retain final authority over memory protection, scheduling constraints, interrupts, isolation, permissions and safety. AI cannot rewrite privileged code or grant itself authority. Evaluate bounded kernel-resident inference only where timing, memory, isolation and fallback requirements can be demonstrated; keep general model inference outside the trusted kernel.

### Binary, ternary and quantum execution foundations

- Binary: native CPU execution, ISA, MMU, interrupts, processes, threads, drivers, memory, storage and networking.
- Ternary: balanced and unbalanced trits, arithmetic and logic, ISA, assembler, compiler, VM, memory representations, low-bit neural execution, FPGA research and physical processor interfaces.
- Quantum: qubits, qutrits, circuits, intermediate representations, compilation, device discovery, job scheduling, calibration, measurement, noise, error correction, resource estimation, simulation and authenticated QPU adapters. Classical control remains explicit.
- Tri-Compute Middle Bridge: typed representations, translation, capability discovery, workload decomposition, heterogeneous scheduling, resource accounting, validation, provenance and result comparison. Quantum state is not treated as ordinary copyable classical memory.
- AI compute: CPU/GPU/NPU and low-bit acceleration, model lifecycle, bounded inference, memory budgets, thermal and energy-aware routing, deterministic fallback and controlled optimisation.
- Hybrid compiler and runtime: backend-specific lowering, typed data interchange, ABI contracts, isolation, error propagation, asynchronous jobs and reproducible receipts.
- Research: native ternary processors, quantum control, photonics, neuromorphic systems and temporal/coherence experiments remain explicitly qualified research tracks.

### Qualification boundary

The currently documented native evidence is an early x86-64 UEFI QEMU/OVMF boot demonstration. Software ternary arithmetic and quantum simulation are not evidence of native ternary or quantum hardware execution. Each kernel, compiler, driver, AI policy and backend must receive permanent requirement mappings, executable tests and revision-bound evidence. Progress through native binary foundations, bounded heterogeneous reference runtimes, authenticated accelerator interfaces, integrated scheduling and physical hardware qualification without narrowing the target architecture.

## 2. Evidence and current position

The historical README is preserved without modification as [`README.historical-v2.md`](README.historical-v2.md).

Reported programme evidence spans different dated scopes and must not be added together or treated as proof of product readiness:

- historical 108 tested application entry points and 15 passing app suites;
- 152 catalogue directories in the application catalogue;
- early x86-64 UEFI native boot demonstration under QEMU/OVMF (see [`native/README.md`](native/README.md));
- bounded authenticated MAT–Agent Bridge–Genesis World integration;
- Poietek Universal Bridge session parsing and canonical project import foundations.

These are implementer/CI results at exact revisions; they are not independent qualification. Native production userspace, physical hardware qualification, signed installers, live regulated financial integrations and independent programme acceptance remain outstanding. Historical G19 baseline: **0/620 independently accepted**; reconcile the current registry before reporting progress.

**Status vocabulary:** `proposed → specified → implemented → connected → tested → independently qualified → released`. `simulated`, `experimental`, `blocked` and `superseded` are explicit qualifiers. Never infer functionality from a directory, screenshot, registry entry or passing compilation.

## 3. Canonical ecosystem and authority

| Component | Canonical responsibility |
| --- | --- |
| **Aetherius OS** | Kernel, hardware abstraction, system services, applications, Touch OS, settings, store, identity integration and release distribution |
| **Genesis** | Owner-original model, cognition, learning, memory, embodied world, native Hive Mind, Singular Mind and Smart Mesh |
| **Aetherius ONE** | Provider-neutral agent orchestration, engineering harness, IDE, visual development, Pi-Agent and IDE-Workspace consolidation |
| **Agent Bridge** | Authenticated protocol adapters, service discovery, tool execution, cross-project communication and hardware interoperability |
| **Agent-Bridge-Comm** | Versioned communication, acknowledgements and engineering handoff evidence ([source](https://github.com/jayprophit/agent-bridge-comm)) |
| **Hive Mind** | Intended permanent portfolio coordinator and local-first REA stack; Projects Pi remains interim until the handoff is qualified ([owner direction and candidate contract](https://github.com/jayprophit/hive-mind/pull/6)). Native Genesis collective features are separately scoped. |
| **MAT / Codex** | Scientific knowledge, materials data, calculation, simulation, evidence and publication |
| **Poietek** | Transitional creative/audio subsystem destined for OS integration |
| **Universal Bridge** | Transitional hardware/session interoperability subsystem destined for Poietek; preserve licensing boundaries |

Genesis is the default orchestrator when active unless the user overrides it. Aetherius ONE supplies an independent provider-neutral orchestration path. No duplicate identity or competing authoritative state is permitted. LedgerLands, CryptoMonopoly and football-card-game belong to the OS application estate. Retire source repositories only after authorised preservation, functional parity, dependency migration, restoration and independent acceptance.

## 4. Target architecture

```mermaid
flowchart TD
 U[Desktop / tablet / mobile / web / spatial / embedded] --> S[Unified shell and Touch OS]
 S --> A[Applications and shared domain engines]
 A --> P[Identity / permissions / files / search / settings / notifications]
 P --> G[Genesis cognition and orchestration]
 P --> O[Aetherius ONE development and agent runtime]
 G <--> B[Agent Bridge authenticated interoperability]
 O <--> B
 B <--> M[MAT scientific services]
 B <--> C[Poietek and Universal Bridge]
 P --> R[Runtime / sandbox / VM / containers]
 R --> K[Kernel / drivers / firmware / hardware abstraction]
 K --> H[Binary / ternary / quantum / accelerator backends]
 P --> D[Local data / encrypted sync / optional distributed services]
```

The canonical architecture registry must reconcile existing 17-layer and proposed 20-layer inventories rather than create conflicting numbering. Separate stable public contracts from implementation details. Shared services include identity, policy, capability discovery, event bus, resource accounting, cryptography, audit, versioned schemas, migrations, telemetry, accessibility and recovery. Choose one authoritative implementation per responsibility; allow alternative backends behind tested interfaces.

### Release hierarchy

- **Parent:** protected owner engineering, simulation, qualification, signing and release authority.
- **Child:** distributed regional infrastructure, identity attestation, routing, selective sharing, consensus and service operation; no automatic Parent privileges.
- **Grandchild:** personal/business OS, local-first user data, one canonical Genesis identity per human, optional cloud and network participation.

Release path: **sandbox → simulation → qualification → signed artefact → Child distribution → Grandchild canary → general release**; rollback and revocation tested at every boundary. VM-A digital embodiment, VM-B virtual computer/hardware and HyperVM worker isolation remain distinct contracts.

## 5. Complete product scope — target inventory

| Domain | Required applications, engines and mechanisms | Comparison families |
| --- | --- | --- |
| OS and device | Boot, recovery, installer, updater, desktop, window manager, launcher, files, search, terminal, task manager, accessibility, input, printing, power, storage, network, device management, drivers, firmware | Windows, macOS, Linux, BSD, Android, iPadOS, ChromeOS, HarmonyOS, Omarchy, Qubes |
| Office and knowledge | Documents, spreadsheets, slides, PDF, notes, email, calendar, contacts, tasks, OCR, citation manager, knowledge graph, collaborative editing | Microsoft 365, LibreOffice, Google Workspace, Notion, Obsidian |
| AI | Chat, voice, vision, image/video/audio generation, reasoning, retrieval, model training, evaluation, memory, agents, local inference, provider routing, multimodal tools | ChatGPT, Claude, Gemini, Grok, DeepSeek, Qwen, BitNet, JEPA |
| Development | IDE, terminal, debugger, Git, package manager, visual blocks, no-code/low-code, API designer, database studio, reverse engineering, CI/CD, test harness, deployment | VS Code, JetBrains, Codex, OpenCode, Hermes, Manus, n8n, Ghidra |
| Creative | Raster/vector, layout, photography, animation, video, VFX, colour, 3D, sculpting, rendering, typography, publishing, asset library | Adobe, Affinity, Blender, DaVinci Resolve |
| Audio | Poietek DAW, MIDI, score, recording, editing, mixing, mastering, DSP, plugins, instruments, sampling, spatial audio, hardware/session bridge | Logic, Ableton, Cubase, Pro Tools, Reason, REAPER, Bitwig |
| Engineering | CAD, BIM, CAM, CAE, GIS, PCB, electronics, robotics, digital twins, manufacturing, metrology, simulation | Autodesk, FreeCAD, KiCad, ROS 2, OpenFOAM |
| Science | MAT, periodic table, materials design, chemistry, physics, biology, mathematics, uncertainty, laboratory records, reproducible notebooks | Materials Project, NIST, PubChem, MATLAB, Mathematica, ASE, pymatgen |
| Games and spatial | Game engine, physics, animation, multiplayer, asset pipelines, XR, simulation, LedgerLands, CryptoMonopoly, football-card-game | Unreal, Unity, Godot, Steam |
| Communications | Messaging, calls, conferencing, social, communities, federated feeds, Nostr, secure sharing, mesh, VPN, offline sync | Matrix, Signal, WebRTC, ActivityPub, Nostr |
| Commerce and work | Store, marketplace, jobs, recruitment, learning, courses, events, blogging/news, CRM, ERP, accounting, inventory, logistics, autonomous company departments | Shopify, Amazon, Moodle, Odoo, SAP, LinkedIn |
| Finance | Budgeting, accounting, wallets, paper trading, backtesting, risk, market data, fiat/crypto, staking, mining, minting, DeFi, NFT and governance | Financial platforms and chain protocols; live activity separately authorised and regulated |
| Infrastructure | Virtual machines, containers, orchestration, edge/cloud, storage, observability, backups, disaster recovery, MLOps, AIOps, DevSecOps | QEMU/KVM, Kubernetes, Podman, OpenTelemetry, Prometheus |
| Security | Secure boot, signed updates, sandboxing, identity, key vault, firewall, endpoint protection, forensics, threat detection, privacy controls, supply-chain integrity | NIST, OWASP, CIS, established OS security models |
| IoT and robotics | Discovery, sensors, actuators, gateways, automation, device twins, firmware, safety interlocks, edge inference | Home Assistant, MQTT, ROS 2, Matter, Renode |
| Personal and family | Health/wellness records where authorised, education, parental controls, time limits, permissions, personal assistant, accessibility, travel and home management | Platform family and accessibility ecosystems |

This is a domain inventory, not a complete per-app manifest. Every actual app, plugin, image, icon, font, preset, sample, setting, control, schema, dependency, firmware component and mechanism must have a permanent ID, canonical owner, source, licence, version, runtime connection, tests, evidence and lifecycle status. Generate detailed catalogues from the actual tree and reconcile historical requirements.

## 6. Shared experience, settings and accessibility

One coherent design system with responsive desktop/tablet/mobile layouts and touch, pen, keyboard, mouse, voice and spatial input. Support offline workflows, localisation, RTL, high contrast, reduced motion, screen readers, keyboard navigation and user-controlled themes. Shared file picker, clipboard, search, notifications, undo/redo, export, collaboration and recovery contracts are required.

Each setting must trace from UI to schema, validation, permission, persistence, effective runtime behaviour, migration and reset. Cover display, audio, MIDI, network, privacy, security, accessibility, accounts, storage, updates, power, hardware, firmware, AI providers, budgets, parental controls and developer options. Test real interaction, not static mockups.

## 7. Compute and research

Binary native execution, balanced/unbalanced ternary reference arithmetic, ternary ISA/VM/compiler and hardware research, quantum/qudit circuit simulation, hybrid scheduling and accelerator interfaces must be separately qualified. Distinguish native hardware, emulation, simulation and remote hardware execution.

Preserve historical VQE, QAOA, Grover, Shor, annealing, quantum chemistry, QKD, photonics, superfluid light, memristors, spiking networks, whole-brain emulation and time-crystal research. Do not claim quantum advantage, consciousness, 50-qubit dense simulation or energy gains without evidence. A dense 50-qubit complex128 state alone requires 16 PiB; use bounded statevectors, tensor networks or other justified representations. Register scientific hypotheses, limitations, uncertainty and reproducible experiments.

## 8. Security, data ownership and governance

Local encrypted storage and user-controlled export, backup, deletion and recovery are baseline requirements. Optional Nostr, blockchain, P2P and cloud services must not force personal data onto immutable public ledgers. Reconcile the historical decentralised-data policy through an owner-approved architecture decision; keep sensitive payloads off-chain by default. Separate identity, credentials, permissions and payment eligibility. Ordinary computing must not require financial KYC.

Apply least privilege, authenticated IPC, isolation, secure boot, signed updates, SBOMs, dependency pinning, vulnerability disclosure, incident response and tested rollback. Use reviewed cryptographic libraries; evaluate NIST ML-KEM, ML-DSA and SLH-DSA with crypto agility. No custom cryptographic production assurance without review.

Owner-original code, assets and research remain distinct from third-party contributions. Renaming/de-naming does not transfer copyright or remove attribution duties. Preserve SPDX identifiers, notices, source URLs, exact revisions, licence texts, contributor records, patent/trademark restrictions, dataset and model terms. Reconcile AGPL default, designated Apache-2.0 paths and commercial modules against `LICENSE` and `LICENSING.md`. Do not absorb incompatible proprietary code without permission. Maintain data processing records, consent, retention, jurisdiction-specific obligations and applicable accessibility, consumer, financial, AI and product-safety assessments. Governance or consensus cannot override law or individual permissions. Obtain qualified legal review before regulated releases.

## 9. Competitive qualification

Compare equivalent versions, hardware, workloads, settings and quality levels; publish raw results, scripts, seeds, environment, repetitions, uncertainty, failures and costs. No aggregate score can hide a failed mandatory security, safety, accessibility or functional gate.

| Domain | Candidate benchmark / acceptance evidence |
| --- | --- |
| OS | LTP, kselftest where applicable, QEMU boot, physical device matrix, suspend/resume, update/rollback, crash recovery |
| Performance | Phoronix, fio, iperf3, STREAM, p50/p95/p99 latency, throughput, peak RAM, energy/workload |
| AI | MLPerf, LM Evaluation Harness, MMLU-Pro, GPQA, SWE-bench, HumanEval/EvalPlus, held-out contamination checks |
| Agents | GAIA, OSWorld, WebArena, task completion, cost, permission violations, recovery |
| Creative/audio | Reference renders, codec fidelity, DSP null tests, round-trip latency, jitter, dropouts, MIDI timing, plugin/host interoperability |
| Science | Matbench, analytical oracles, convergence, conservation, uncertainty, dataset provenance |
| UI | Playwright, Appium, axe-core, WCAG 2.2 AA assessment, assistive technology, task completion and visual regression |
| Security | OWASP ASVS/MASVS, fuzzing, threat models, independent review, supply-chain verification |
| Distributed | Fault injection, partitions, replay, consistency, failover, restore, load and soak tests |
| Hardware | Renode/QEMU, hardware-in-loop, driver compatibility, firmware recovery and physical safety tests |

**Five-star target:** 1 foundation; 2 bounded prototype; 3 integrated; 4 production-qualified; 5 independently demonstrated competitive operational acceptance. Proposed scoring weights: functionality 15, architecture 10, competitive performance 10, integration 10, security 10, reliability 10, performance/efficiency 10, UX 5, compatibility 5, sustainability 5, deployment 5, maintainability 5 (total 100). Target at least 95/100 with all mandatory gates and domain-specific thresholds met. This is a proposed rubric, not an achieved rating. Avoid double-counting performance: competitive performance measures relative workflow outcomes; performance/efficiency measures absolute resource budgets.

## 10. Engineering and release priorities

1. Reconcile source inventory, historical conversations, all forks, requirements and canonical architecture. Preserve immutable archives and provenance; de-duplicate by semantic and functional equivalence, not filename alone.
2. Resolve MAT scientific validation, publication hash and tablet E2E failures; preserve the real MAT–Bridge–Genesis integration. *(These three CI failures were subsequently remediated on the MAT development branch; independent acceptance remains pending.)*
3. Qualify Poietek importer integrity, actual decoded audio, MIDI clips, UI, playback, persistence, rendering, hardware and Universal Bridge licensing/integration.
4. Advance native OS protected memory, userspace, system calls, storage, networking, drivers, compositor, installer and signed releases. Current native evidence is early QEMU/OVMF boot only; see [`native/README.md`](native/README.md).
5. Complete Genesis cognition, model evaluation, embodied feedback, native Hive/Singular/Smart Mesh and identity continuity.
6. Complete ONE production authentication, isolated workers, visual runtimes and deployment; Bridge independent service deployment and recovery.
7. Qualify every application, settings workflow, plugin, asset and device; run comparative benchmarks and independent acceptance. Resolve G19, WPK-F/G, AUEH and all registered findings.
8. Retire authorised repositories only after durable owner-controlled backup and restore, functional parity, dependency migration, licence review and independent acceptance.

Continuous loop: `discover → recover → register → map → compare → benchmark → specify → design → implement → integrate → execute → test → fix → optimise → retest → security/licence review → independent verification → commit → push → readback → CI → checkpoint → repeat`. No paid spend or protected-branch release without authorisation.

## 11. Development and evidence navigation

Use the actual repository manifests and pinned toolchains; do not infer installation commands from historical stack lists. See:

- [`docs/EXECUTION_STATUS.md`](docs/EXECUTION_STATUS.md)
- [`docs/BUILD-MANIFEST-REGISTRY.yaml`](docs/BUILD-MANIFEST-REGISTRY.yaml)
- [`docs/PROJECT-TODOS.yaml`](docs/PROJECT-TODOS.yaml)
- [`docs/PROMPT-AND-GAP-AUDIT-2026-10-29.md`](docs/PROMPT-AND-GAP-AUDIT-2026-10-29.md)
- [`docs/RELEASE-SCOPE-RECOMMENDATION.md`](docs/RELEASE-SCOPE-RECOMMENDATION.md)
- [`release/README.md`](release/README.md)
- [`docs/MASTER-AETHERIUS-ARCHITECTURE-REGISTRY.md`](docs/MASTER-AETHERIUS-ARCHITECTURE-REGISTRY.md)
- [`TODO_AI_HANDOFF.md`](TODO_AI_HANDOFF.md)
- [`README.historical-v2.md`](README.historical-v2.md) — complete historical README preserved without modification

Links are retained from the supplied charter; verify targets at the publication revision.

## 12. External standards and benchmark references

Candidate references — not claims of adoption or live-verified latest versions: NIST PQC, OWASP ASVS, WCAG 2.2, SPDX, OpenTelemetry, MLCommons, SWE-bench, Matbench, MIDI Association, QEMU, MCP. Record exact versions, licences and applicability before integration.

## 13. Licence and AI assistance

See `LICENSE`, [`LICENSING.md`](LICENSING.md) and [`AI_ASSISTANCE.md`](AI_ASSISTANCE.md). Jonathan Powell directs and reviews the project with AI coding assistance. Copyright and other rights depend on applicable law and actual contributions; no blanket ownership claim over third-party or AI-generated material is made.

## 14. Historical reference index

The complete historical reference index and previous OS inventories are preserved unchanged in [`README.historical-v2.md`](README.historical-v2.md). Historical counts, paths and workflow statements in that document are historical records, not current verification.

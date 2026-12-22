# Platform layers — containers, Docker, front end, back end, full stack, database, network, blockchain, Nostr/onion router

**Date:** 2026-12-22 · Companion to `FORK-ABSORPTION-MAP.md` and `LIVE-RESEARCH-FEED-2026-12-22.md`

Each requested layer below records the owning project, current fork supply, what is missing, and the verification path: offline simulation → deterministic tests → live-data verification with owner approval.

## Containers & isolation (`CONTAINERS`)

- **Owner project:** Aetherius-OS (host/self-host isolation) + Agent-Bridge (untrusted worker isolation via adapter)
- **Fork supply:** No code absorbed yet; 21 mapped forks include gVisor, Firecracker, QEMU, helm, seL4, systemd, cosign, in-toto, opentofu, Redox, 9front, coreboot, U-Boot, EDK2, Tock, Zephyr, FreeRTOS, cFS, pyOCD, Renode, Wasmtime.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Add a sandbox policy contract, OCI/runtime adapter boundary, measured-boot/attestation plan, and offline container-escape test fixtures.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `9front` | Aetherius-OS | null | small coherent OS/userland design reference |
| `cFS` | Aetherius-OS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `coreboot` | Aetherius-OS | GPL-2.0 | firmware/boot architecture |
| `cosign` | Aetherius-OS | Apache-2.0 | artifact/container signing |
| `edk2` | Aetherius-OS | NOASSERTION | OS/runtime/virtualization capability reference |
| `firecracker` | Agent-Bridge | Apache-2.0 | microVM isolation and fast disposable worker sandboxes |
| `FreeRTOS-Kernel` | Aetherius-OS | MIT | OS/runtime/virtualization capability reference |
| `gvisor` | Agent-Bridge | Apache-2.0 | userspace kernel/container isolation |
| `helm` | Aetherius-OS | Apache-2.0 | Kubernetes packaging |
| `in-toto` | Aetherius-OS | NOASSERTION | software supply-chain provenance/attestations |
| `opentofu` | Aetherius-OS | MPL-2.0 | infrastructure-as-code |
| `pyOCD` | Aetherius-OS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `qemu` | Aetherius-OS | NOASSERTION | machine virtualization/emulation |
| `redox` | Aetherius-OS | MIT | OS/runtime/virtualization capability reference |
| `renode` | Aetherius-OS | NOASSERTION | OS/runtime/virtualization capability reference |
| `seL4` | Aetherius-OS | NOASSERTION | capability-based microkernel/security reference |
| `systemd` | Aetherius-OS | GPL-2.0 | service lifecycle/logging/socket activation reference |
| `tock` | Aetherius-OS | NOASSERTION | OS/runtime/virtualization capability reference |
| `u-boot` | Aetherius-OS | null | "Das U-Boot" Source Tree |
| `wasmtime` | Aetherius-OS | Apache-2.0 | sandboxed WebAssembly runtime |
| `zephyr` | Aetherius-OS | Apache-2.0 | OS/runtime/virtualization capability reference |

## Docker containers & orchestration (`DOCKER_CONTAINERS`)

- **Owner project:** Aetherius-OS self-host/CI; hive-mind for local stack templates
- **Fork supply:** 10 mapped forks: moby, containerd, runc, BuildKit, Compose, k3s, kind, bootc, oras, devops-directive-docker-course.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Never expose Docker socket to agents by default; add Compose templates with resource limits, read-only roots, no-new-privileges, dropped caps, network policy, and backup/restore.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `bootc` | Aetherius-OS | NOASSERTION | transactional bootable-container/OS image update pattern |
| `buildkit` | Aetherius-OS | null | concurrent, cache-efficient, and Dockerfile-agnostic builder toolkit |
| `compose` | Aetherius-OS | Apache-2.0 | purpose not safe to infer from repository name; upstream verification required |
| `containerd` | Aetherius-OS | Apache-2.0 | container lifecycle runtime |
| `devops-directive-docker-course` | hive-mind-rea-template | null | build/DevOps/observability capability reference |
| `k3s` | Aetherius-OS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `kind` | Aetherius-OS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `moby` | Aetherius-OS | Apache-2.0 | container engine architecture |
| `oras` | Aetherius-OS | Apache-2.0 | OCI artifact distribution |
| `runc` | Aetherius-OS | Apache-2.0 | OCI low-level container execution |

## Front end (`FRONTEND`)

- **Owner project:** IDE-Workspace (editor/IDE UI), Aetherius-OS (shell dashboards), hive-mind (REA visualisation)
- **Fork supply:** 6 mapped forks: Monaco Editor, xterm.js, Theia, VS Code, Open VSX, Open WebUI, Code Server, Tauri, Cesium, Napari, God’s Eye View (some counted in other layers).
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Build accessible, offline-capable UI with fixture/live mode labels; browser tests at phone viewport; no fixture data shown as live; CSP and sandboxed iframes.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `cesium` | IDE-Workspace | Apache-2.0 | 3D geospatial globe/tiles reference |
| `gods-eye-view` | hive-mind-rea-template | NOASSERTION | geospatial/radio/sensor capability reference |
| `monaco-editor` | IDE-Workspace | MIT | code-editor component |
| `napari` | IDE-Workspace | BSD-3-Clause | scientific multidimensional image viewer |
| `openvsx` | IDE-Workspace | EPL-2.0 | open extension registry |
| `xterm.js` | IDE-Workspace | MIT | web terminal component |

## Back end (`BACKEND`)

- **Owner project:** Aetherius-OS services + Agent-Bridge runtime
- **Fork supply:** 14 mapped forks: FastAPI, gRPC, NATS, Temporal, Keycloak, OpenBao, OPA, LiteLLM, LiveKit, MCP servers/SDKs, Playwright, A2A and related.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Define capability-scoped APIs, authn/authz, rate limits, idempotency, audit logs, secret handling, and provider-mocked integration tests before live models.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `A2A` | Aetherius-OS | Apache-2.0 | agent-to-agent interoperability protocol |
| `fastapi` | Aetherius-OS | MIT | purpose not safe to infer from repository name; upstream verification required |
| `grpc` | Genesis-Model | Apache-2.0 | compute/model runtime or compiler reference |
| `inspector` | Agent-Bridge | null | IDE/agent/developer workflow reference |
| `keycloak` | Aetherius-OS | Apache-2.0 | identity/OIDC/OAuth/RBAC |
| `litellm` | Genesis-Model | NOASSERTION | compute/model runtime or compiler reference |
| `livekit` | Aetherius-OS | Apache-2.0 | realtime WebRTC voice/video rooms |
| `opa` | Aetherius-OS | Apache-2.0 | policy-as-code authorization |
| `openbao` | Aetherius-OS | MPL-2.0 | self-hosted secrets management |
| `playwright` | Agent-Bridge | Apache-2.0 | deterministic browser automation/testing |
| `python-sdk` | Agent-Bridge | MIT | compute/model runtime or compiler reference |
| `servers` | Agent-Bridge | NOASSERTION | purpose not safe to infer from repository name; upstream verification required |
| `temporal` | IDE-Workspace | MIT | durable workflow execution reference |
| `typescript-sdk` | Agent-Bridge | NOASSERTION | compute/model runtime or compiler reference |

## Full stack (`FULLSTACK`)

- **Owner project:** IDE-Workspace + Aetherius-OS + Agent-Bridge
- **Fork supply:** 7 mapped forks: Tauri, Open WebUI, n8n, Code Server, Theia, VS Code, Craft Anything.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Vertical slice from UI → API → runtime → storage → policy with local fixtures; cross-OS CI; no cloud dependency by default.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `code-server` | IDE-Workspace | MIT | IDE/agent/developer workflow reference |
| `craft-anything` | hive-mind-rea-template | Apache-2.0 | Craft Anything: understand how any software works, and craft your own. |
| `n8n` | Aetherius-OS | NOASSERTION | visual workflow/automation reference |
| `open-webui` | Aetherius-OS | NOASSERTION | IDE/agent/developer workflow reference |
| `tauri` | IDE-Workspace | Apache-2.0 | lightweight cross-platform desktop app shell |
| `theia` | IDE-Workspace | EPL-2.0 | extensible IDE platform reference |
| `vscode` | IDE-Workspace | MIT | editor/workbench/extension architecture reference |

## Database & storage (`DATABASE`)

- **Owner project:** Aetherius-OS storage layer; Genesis-Model memory; hive-mind knowledge store
- **Fork supply:** 27 mapped forks: SQLite, DuckDB, PGlite, RxDB, cr-sqlite, Electric, Automerge/Yjs, Qdrant, Neo4j, SurrealDB, Valkey, TimescaleDB, CockroachDB, ScyllaDB, YugabyteDB, InfluxDB, TiKV, SeaweedFS, Ceph, JuiceFS, Restic, Rclone, Syncthing, Git LFS, Prometheus.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Start with SQLite + JSON/CRDT local-first; optional adapters for vector/graph/distributed stores; migration, backup/restore, export/delete, encryption-at-rest and RLS/ACL tests.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `arrow` | Aetherius-OS | Apache-2.0 | storage/database/synchronization capability reference |
| `automerge` | Aetherius-OS | MIT | CRDT collaboration/sync |
| `ceph` | Aetherius-OS | NOASSERTION | distributed object/block/file storage |
| `cockroach` | Aetherius-OS | NOASSERTION | storage/database/synchronization capability reference |
| `cr-sqlite` | Aetherius-OS | MIT | storage/database/synchronization capability reference |
| `ditto` | Aetherius-OS | EPL-2.0 | storage/database/synchronization capability reference |
| `duckdb---community` | Aetherius-OS | MIT | storage/database/synchronization capability reference |
| `electric` | Aetherius-OS | Apache-2.0 | storage/database/synchronization capability reference |
| `git-lfs` | Aetherius-OS | NOASSERTION | build/DevOps/observability capability reference |
| `influxdb` | Aetherius-OS | Apache-2.0 | time-series telemetry |
| `juicefs` | Aetherius-OS | Apache-2.0 | storage/database/synchronization capability reference |
| `neo4j` | Aetherius-OS | GPL-3.0 | knowledge-graph relationships |
| `pglite` | Aetherius-OS | Apache-2.0 | storage/database/synchronization capability reference |
| `qdrant` | Aetherius-OS | Apache-2.0 | vector retrieval engine |
| `rclone` | Aetherius-OS | MIT | multi-cloud storage transport |
| `restic` | Aetherius-OS | BSD-2-Clause | encrypted backup/restore |
| `rxdb` | Aetherius-OS | Apache-2.0 | offline-first reactive client database |
| `scylladb` | Aetherius-OS | NOASSERTION | storage/database/synchronization capability reference |
| `seaweedfs` | Aetherius-OS | Apache-2.0 | distributed file/object storage |
| `sqlite` | Aetherius-OS | NOASSERTION | embedded relational persistence |
| `surrealdb` | Aetherius-OS | NOASSERTION | multi-model database patterns |
| `syncthing` | Aetherius-OS | MPL-2.0 | peer-to-peer file synchronization |
| `tikv` | Aetherius-OS | Apache-2.0 | storage/database/synchronization capability reference |
| `timescaledb` | Aetherius-OS | NOASSERTION | PostgreSQL time-series patterns |
| `valkey` | Aetherius-OS | BSD-3-Clause | storage/database/synchronization capability reference |
| `yjs` | Aetherius-OS | NOASSERTION | realtime collaborative CRDT data |
| `yugabyte-db` | Aetherius-OS | NOASSERTION | storage/database/synchronization capability reference |

## Network (`NETWORK`)

- **Owner project:** Aetherius-OS network/communications + Agent-Bridge device bridge
- **Fork supply:** 32 mapped forks: libp2p, Zenoh, NATS, gRPC, OpenThread, Matter, ESPHome, Home Assistant core, LiveKit, LSL, GNU Radio, Gqrx, UHD, SoapySDR, RTL-SDR, Liquid-DSP, SatDump, Orekit, PROJ, GDAL, PDAL, SigMF, PulseView, sigrok, HIDAPI, libusb, pyusb, pyserial, PyVISA, PyMeasure, MAVLink, FAST-LIO, OpenVINS, robot_localization, PX4, ArduPilot.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Deny-by-default listeners, capability grants per adapter, offline network simulation (packet loss, partitions, NAT, relay failure), and device I/O sandbox tests.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `ardupilot` | Genesis | GPL-3.0 | autopilot architecture/reference |
| `connectedhomeip` | Aetherius-OS | Apache-2.0 | Matter smart-home/device protocol |
| `core` | Aetherius-OS | Apache-2.0 | purpose not safe to infer from repository name; upstream verification required |
| `esphome` | Aetherius-OS | NOASSERTION | networking/messaging/device protocol reference |
| `FAST_LIO` | Genesis | GPL-2.0 | LiDAR-inertial odometry |
| `gdal` | Aetherius-OS | NOASSERTION | geospatial raster/vector I/O |
| `gnuradio` | Aetherius-OS | GPL-3.0 | signal-processing/SDR flowgraphs |
| `gqrx` | Aetherius-OS | GPL-3.0 | SDR receiver UI/workflow |
| `hidapi` | Aetherius-OS | NOASSERTION | geospatial/radio/sensor capability reference |
| `liblsl` | Aetherius-OS | NOASSERTION | networking/messaging/device protocol reference |
| `libsigrok` | Aetherius-OS | GPL-3.0 | instrument/device acquisition abstraction |
| `libusb` | Aetherius-OS | LGPL-2.1 | geospatial/radio/sensor capability reference |
| `liquid-dsp` | Genesis | MIT | chip/FPGA/quantum toolchain research reference |
| `mavlink` | Genesis | NOASSERTION | drone/vehicle telemetry protocol |
| `nats-server` | Aetherius-OS | Apache-2.0 | lightweight messaging/event bus |
| `open_vins` | Genesis | GPL-3.0 | visual-inertial navigation |
| `openthread` | Aetherius-OS | BSD-3-Clause | Thread mesh networking |
| `Orekit` | Aetherius-OS | Apache-2.0 | orbital mechanics/spaceflight library |
| `PDAL` | Aetherius-OS | NOASSERTION | point-cloud geospatial processing |
| `phone-harness` | Agent-Bridge | MIT | networking/messaging/device protocol reference |
| `PROJ` | Aetherius-OS | NOASSERTION | coordinate-reference transformations |
| `pulseview` | Aetherius-OS | GPL-3.0 | logic/signal analyzer UI |
| `PX4-Autopilot` | Genesis | BSD-3-Clause | autopilot architecture/reference |
| `pyserial` | Aetherius-OS | NOASSERTION | geospatial/radio/sensor capability reference |
| `pyusb` | Aetherius-OS | BSD-3-Clause | geospatial/radio/sensor capability reference |
| `robot_localization` | Genesis | NOASSERTION | state estimation/fusion |
| `rtl-sdr` | Aetherius-OS | GPL-2.0 | low-cost software-defined radio device support |
| `SatDump` | Aetherius-OS | GPL-3.0 | satellite signal decoding |
| `SigMF` | Aetherius-OS | CC-BY-SA-4.0 | RF dataset metadata standard |
| `SoapySDR` | Aetherius-OS | BSL-1.0 | SDR hardware abstraction |
| `uhd` | Aetherius-OS | NOASSERTION | USRP hardware driver/API |
| `zenoh` | Aetherius-OS | NOASSERTION | distributed pub/sub/query for edge/robotics |

## Blockchain (`BLOCKCHAIN`)

- **Owner project:** Aetherius-OS provenance/identity/privacy; LedgerLands only as app domain
- **Fork supply:** 10 mapped forks: anoncreds-rs, circom, snarkjs, RISC Zero, SP1, C2PA-rs, Kubo/IPFS, Microsoft SEAL, OpenFHE, TFHE-rs.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Simulated chain/proof verification only; no custody, token sale, live trading or mainnet writes without owner + legal approval. Add verifiable credential and provenance fixtures.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `anoncreds-rs` | Aetherius-OS | Apache-2.0 | privacy-preserving verifiable credentials |
| `c2pa-rs` | Aetherius-OS | NOASSERTION | media provenance/content credentials |
| `circom` | Aetherius-OS | GPL-3.0 | zero-knowledge circuit tooling |
| `kubo` | Aetherius-OS | NOASSERTION | storage/database/synchronization capability reference |
| `openfhe-development` | Aetherius-OS | BSD-2-Clause | homomorphic encryption research/library |
| `risc0` | Aetherius-OS | Apache-2.0 | zkVM / verifiable compute reference |
| `SEAL` | Aetherius-OS | MIT | homomorphic encryption library |
| `snarkjs` | Aetherius-OS | GPL-3.0 | zk proof tooling |
| `sp1` | Aetherius-OS | Apache-2.0 | zkVM / verifiable compute reference |
| `tfhe-rs` | Aetherius-OS | NOASSERTION | fully homomorphic encryption library |

## Nostr / onion router (`NOSTR_ONION_ROUTER`)

- **Owner project:** Aetherius-OS private transport layer + Pi-Agent privacy docs
- **Fork supply:** 1 mapped transport candidate: rust-libp2p. No direct Nostr or Tor/Arti fork exists on the account yet.
- **Status:** MAPPED_NOT_ABSORBED — no upstream code imported in this pass.
- **Absorption/verification path:** Owner action: fork/audit maintained Nostr client and Arti/Tor or onion-service adapter; simulate relay churn, eclipse attacks, metadata leakage, offline queues, key rotation and kill switch; live relay tests only in a sandbox with no personal data.

| Fork | Primary project | Licence | Use |
|---|---|---|---|
| `rust-libp2p` | Aetherius-OS | MIT | peer-to-peer networking |

## Cross-layer verification performed in this pass

- Offline simulation: generated and validated 353 fork-routing rows (one project + one layer per fork), checked counts and layer integrity, and simulated deterministic routing/failure cases in Python.
- Live data: GitHub API snapshot of `jayprophit` repositories (615 repos, 353 forks); all five Aetherius GitHub Pages URLs returned HTTP 200; public HN/arXiv/Wikipedia/Lobsters/YouTube RSS feeds fetched and recorded in `LIVE-RESEARCH-FEED-2026-12-22.md`.
- Not run locally: Node/TypeScript/vitest suites (no Node on iPad), PyTorch suites (no torch wheel), live credentials/model/provider calls, social-platform APIs requiring login/credentials. These remain CI/owner-gated.


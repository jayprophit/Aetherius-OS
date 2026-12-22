# Fork Absorption Map — 353 forks

**Generated:** 2026-12-22 · **Source:** live GitHub API for `jayprophit` (353 forks at date) joined with `docs/FORK-ROUTING-REGISTRY.yaml`.

Every forked repository is assigned to **one primary project** and **one primary layer**. This is a routing map: it records where a fork belongs and how it may be absorbed, not a claim that code has already been imported. No upstream code is rebranded as first-party. Licence review, security review and tests are required before adoption.

## Project summary

| Project | Fork count |
|---|---:|
| Aetherius-OS | 139 |
| Genesis | 51 |
| Genesis-Model | 44 |
| Poietek | 36 |
| Universal-Bridge | 24 |
| Materials-Atlas-Table-Codex---MAT | 20 |
| Pi-Agent | 13 |
| IDE-Workspace | 11 |
| Agent-Bridge | 8 |
| hive-mind-rea-template | 6 |
| Aetherius_One | 1 |

## Layer summary

| Layer | Fork count |
|---|---:|
| Audio, music & bioacoustics (`AUDIO_AND_MUSIC`) | 49 |
| AI model runtime & training (`AI_MODEL_RUNTIME`) | 40 |
| Network, radio, sensors & device I/O (`NETWORK`) | 32 |
| Database & storage (`DATABASE`) | 27 |
| Robotics, embodiment & simulation (`ROBOTICS_AND_EMBODIMENT`) | 26 |
| Science & materials (`SCIENCE_AND_MATERIALS`) | 22 |
| Bio, neuro & health (`BIO_NEURO_AND_HEALTH`) | 21 |
| Containers & isolation (`CONTAINERS`) | 21 |
| Observability, DevOps & toolchain (`OBSERVABILITY_AND_TOOLCHAIN`) | 19 |
| Kernel, hardware & chip design (`KERNEL_HARDWARE_AND_CHIP`) | 16 |
| Back end (`BACKEND`) | 14 |
| Creative media, CAD & games (`CREATIVE_MEDIA_AND_GAMES`) | 14 |
| Agents & developer automation (`AGENT_AND_DEVELOPER`) | 11 |
| Blockchain, ZK, provenance & content addressing (`BLOCKCHAIN`) | 10 |
| Docker containers & orchestration (`DOCKER_CONTAINERS`) | 10 |
| Full stack (`FULLSTACK`) | 7 |
| Front end (`FRONTEND`) | 6 |
| Business & apps (`BUSINESS_AND_APPS`) | 2 |
| Memory & knowledge (`MEMORY_AND_KNOWLEDGE`) | 2 |
| Reference & learning (`REFERENCE_AND_LEARNING`) | 2 |
| Nostr / onion router / private transport (`NOSTR_ONION_ROUTER`) | 1 |
| Security & identity (`SECURITY_AND_IDENTITY`) | 1 |

## Requested cross-cutting layers

### Containers & Docker containers

**Absorption rule:** container runtimes and builders are studied/adapted inside **Aetherius-OS** self-host and CI layers; untrusted agent execution is isolated by **Agent-Bridge** worker adapters (gVisor/Firecracker) only after an explicit security gate. Dockerfiles and compose files are deployment artefacts, never privileged execution authority.

- `9front` → **Aetherius-OS** · small coherent OS/userland design reference (`null`)
- `bootc` → **Aetherius-OS** · transactional bootable-container/OS image update pattern (`NOASSERTION`)
- `buildkit` → **Aetherius-OS** · concurrent, cache-efficient, and Dockerfile-agnostic builder toolkit (`null`)
- `cFS` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`Apache-2.0`)
- `compose` → **Aetherius-OS** · purpose not safe to infer from repository name; upstream verification required (`Apache-2.0`)
- `containerd` → **Aetherius-OS** · container lifecycle runtime (`Apache-2.0`)
- `coreboot` → **Aetherius-OS** · firmware/boot architecture (`GPL-2.0`)
- `cosign` → **Aetherius-OS** · artifact/container signing (`Apache-2.0`)
- `devops-directive-docker-course` → **hive-mind-rea-template** · build/DevOps/observability capability reference (`null`)
- `edk2` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`NOASSERTION`)
- `firecracker` → **Agent-Bridge** · microVM isolation and fast disposable worker sandboxes (`Apache-2.0`)
- `FreeRTOS-Kernel` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`MIT`)
- `gvisor` → **Agent-Bridge** · userspace kernel/container isolation (`Apache-2.0`)
- `helm` → **Aetherius-OS** · Kubernetes packaging (`Apache-2.0`)
- `in-toto` → **Aetherius-OS** · software supply-chain provenance/attestations (`NOASSERTION`)
- `k3s` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`Apache-2.0`)
- `kind` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`Apache-2.0`)
- `moby` → **Aetherius-OS** · container engine architecture (`Apache-2.0`)
- `opentofu` → **Aetherius-OS** · infrastructure-as-code (`MPL-2.0`)
- `oras` → **Aetherius-OS** · OCI artifact distribution (`Apache-2.0`)
- `pyOCD` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`Apache-2.0`)
- `qemu` → **Aetherius-OS** · machine virtualization/emulation (`NOASSERTION`)
- `redox` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`MIT`)
- `renode` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`NOASSERTION`)
- `runc` → **Aetherius-OS** · OCI low-level container execution (`Apache-2.0`)
- `seL4` → **Aetherius-OS** · capability-based microkernel/security reference (`NOASSERTION`)
- `systemd` → **Aetherius-OS** · service lifecycle/logging/socket activation reference (`GPL-2.0`)
- `tock` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`NOASSERTION`)
- `u-boot` → **Aetherius-OS** · "Das U-Boot" Source Tree (`null`)
- `wasmtime` → **Aetherius-OS** · sandboxed WebAssembly runtime (`Apache-2.0`)
- `zephyr` → **Aetherius-OS** · OS/runtime/virtualization capability reference (`Apache-2.0`)

### Front end

**Absorption rule:** UI/editor components feed **IDE-Workspace** through an Aetherius adapter layer; visualisations and dashboards are embedded as sandboxed views, never given blanket filesystem or model authority.

- `cesium` → **IDE-Workspace** · 3D geospatial globe/tiles reference (`Apache-2.0`)
- `code-server` → **IDE-Workspace** · IDE/agent/developer workflow reference (`MIT`)
- `craft-anything` → **hive-mind-rea-template** · Craft Anything: understand how any software works, and craft your own. (`Apache-2.0`)
- `gods-eye-view` → **hive-mind-rea-template** · geospatial/radio/sensor capability reference (`NOASSERTION`)
- `monaco-editor` → **IDE-Workspace** · code-editor component (`MIT`)
- `n8n` → **Aetherius-OS** · visual workflow/automation reference (`NOASSERTION`)
- `napari` → **IDE-Workspace** · scientific multidimensional image viewer (`BSD-3-Clause`)
- `open-webui` → **Aetherius-OS** · IDE/agent/developer workflow reference (`NOASSERTION`)
- `openvsx` → **IDE-Workspace** · open extension registry (`EPL-2.0`)
- `tauri` → **IDE-Workspace** · lightweight cross-platform desktop app shell (`Apache-2.0`)
- `theia` → **IDE-Workspace** · extensible IDE platform reference (`EPL-2.0`)
- `vscode` → **IDE-Workspace** · editor/workbench/extension architecture reference (`MIT`)
- `xterm.js` → **IDE-Workspace** · web terminal component (`MIT`)

### Back end

**Absorption rule:** service patterns (API, policy, identity, messaging, orchestration) are absorbed behind Aetherius-owned interfaces; provider/model credentials stay in Keychain/secrets, never in adapters or logs.

- `A2A` → **Aetherius-OS** · agent-to-agent interoperability protocol (`Apache-2.0`)
- `fastapi` → **Aetherius-OS** · purpose not safe to infer from repository name; upstream verification required (`MIT`)
- `grpc` → **Genesis-Model** · compute/model runtime or compiler reference (`Apache-2.0`)
- `inspector` → **Agent-Bridge** · IDE/agent/developer workflow reference (`null`)
- `keycloak` → **Aetherius-OS** · identity/OIDC/OAuth/RBAC (`Apache-2.0`)
- `litellm` → **Genesis-Model** · compute/model runtime or compiler reference (`NOASSERTION`)
- `livekit` → **Aetherius-OS** · realtime WebRTC voice/video rooms (`Apache-2.0`)
- `opa` → **Aetherius-OS** · policy-as-code authorization (`Apache-2.0`)
- `openbao` → **Aetherius-OS** · self-hosted secrets management (`MPL-2.0`)
- `playwright` → **Agent-Bridge** · deterministic browser automation/testing (`Apache-2.0`)
- `python-sdk` → **Agent-Bridge** · compute/model runtime or compiler reference (`MIT`)
- `servers` → **Agent-Bridge** · purpose not safe to infer from repository name; upstream verification required (`NOASSERTION`)
- `temporal` → **IDE-Workspace** · durable workflow execution reference (`MIT`)
- `typescript-sdk` → **Agent-Bridge** · compute/model runtime or compiler reference (`NOASSERTION`)

### Database & storage

**Absorption rule:** local-first defaults remain SQLite/JSON/CRDT; distributed stores are optional adapters. Every store must have documented backup/restore, schema migrations, access control and a deletion/export path.

- `arrow` → **Aetherius-OS** · storage/database/synchronization capability reference (`Apache-2.0`)
- `automerge` → **Aetherius-OS** · CRDT collaboration/sync (`MIT`)
- `ceph` → **Aetherius-OS** · distributed object/block/file storage (`NOASSERTION`)
- `cockroach` → **Aetherius-OS** · storage/database/synchronization capability reference (`NOASSERTION`)
- `cr-sqlite` → **Aetherius-OS** · storage/database/synchronization capability reference (`MIT`)
- `ditto` → **Aetherius-OS** · storage/database/synchronization capability reference (`EPL-2.0`)
- `duckdb---community` → **Aetherius-OS** · storage/database/synchronization capability reference (`MIT`)
- `electric` → **Aetherius-OS** · storage/database/synchronization capability reference (`Apache-2.0`)
- `git-lfs` → **Aetherius-OS** · build/DevOps/observability capability reference (`NOASSERTION`)
- `influxdb` → **Aetherius-OS** · time-series telemetry (`Apache-2.0`)
- `juicefs` → **Aetherius-OS** · storage/database/synchronization capability reference (`Apache-2.0`)
- `neo4j` → **Aetherius-OS** · knowledge-graph relationships (`GPL-3.0`)
- `pglite` → **Aetherius-OS** · storage/database/synchronization capability reference (`Apache-2.0`)
- `qdrant` → **Aetherius-OS** · vector retrieval engine (`Apache-2.0`)
- `rclone` → **Aetherius-OS** · multi-cloud storage transport (`MIT`)
- `restic` → **Aetherius-OS** · encrypted backup/restore (`BSD-2-Clause`)
- `rxdb` → **Aetherius-OS** · offline-first reactive client database (`Apache-2.0`)
- `scylladb` → **Aetherius-OS** · storage/database/synchronization capability reference (`NOASSERTION`)
- `seaweedfs` → **Aetherius-OS** · distributed file/object storage (`Apache-2.0`)
- `sqlite` → **Aetherius-OS** · embedded relational persistence (`NOASSERTION`)
- `surrealdb` → **Aetherius-OS** · multi-model database patterns (`NOASSERTION`)
- `syncthing` → **Aetherius-OS** · peer-to-peer file synchronization (`MPL-2.0`)
- `tikv` → **Aetherius-OS** · storage/database/synchronization capability reference (`Apache-2.0`)
- `timescaledb` → **Aetherius-OS** · PostgreSQL time-series patterns (`NOASSERTION`)
- `valkey` → **Aetherius-OS** · storage/database/synchronization capability reference (`BSD-3-Clause`)
- `yjs` → **Aetherius-OS** · realtime collaborative CRDT data (`NOASSERTION`)
- `yugabyte-db` → **Aetherius-OS** · storage/database/synchronization capability reference (`NOASSERTION`)

### Network

**Absorption rule:** network transports, radio/SDR and device I/O are isolated adapters with explicit capability grants. No default open listener; P2P/relay endpoints are deny-by-default and user-gated.

- `ardupilot` → **Genesis** · autopilot architecture/reference (`GPL-3.0`)
- `connectedhomeip` → **Aetherius-OS** · Matter smart-home/device protocol (`Apache-2.0`)
- `core` → **Aetherius-OS** · purpose not safe to infer from repository name; upstream verification required (`Apache-2.0`)
- `esphome` → **Aetherius-OS** · networking/messaging/device protocol reference (`NOASSERTION`)
- `FAST_LIO` → **Genesis** · LiDAR-inertial odometry (`GPL-2.0`)
- `gdal` → **Aetherius-OS** · geospatial raster/vector I/O (`NOASSERTION`)
- `gnuradio` → **Aetherius-OS** · signal-processing/SDR flowgraphs (`GPL-3.0`)
- `gqrx` → **Aetherius-OS** · SDR receiver UI/workflow (`GPL-3.0`)
- `hidapi` → **Aetherius-OS** · geospatial/radio/sensor capability reference (`NOASSERTION`)
- `liblsl` → **Aetherius-OS** · networking/messaging/device protocol reference (`NOASSERTION`)
- `libsigrok` → **Aetherius-OS** · instrument/device acquisition abstraction (`GPL-3.0`)
- `libusb` → **Aetherius-OS** · geospatial/radio/sensor capability reference (`LGPL-2.1`)
- `liquid-dsp` → **Genesis** · chip/FPGA/quantum toolchain research reference (`MIT`)
- `mavlink` → **Genesis** · drone/vehicle telemetry protocol (`NOASSERTION`)
- `nats-server` → **Aetherius-OS** · lightweight messaging/event bus (`Apache-2.0`)
- `open_vins` → **Genesis** · visual-inertial navigation (`GPL-3.0`)
- `openthread` → **Aetherius-OS** · Thread mesh networking (`BSD-3-Clause`)
- `Orekit` → **Aetherius-OS** · orbital mechanics/spaceflight library (`Apache-2.0`)
- `PDAL` → **Aetherius-OS** · point-cloud geospatial processing (`NOASSERTION`)
- `phone-harness` → **Agent-Bridge** · networking/messaging/device protocol reference (`MIT`)
- `PROJ` → **Aetherius-OS** · coordinate-reference transformations (`NOASSERTION`)
- `pulseview` → **Aetherius-OS** · logic/signal analyzer UI (`GPL-3.0`)
- `PX4-Autopilot` → **Genesis** · autopilot architecture/reference (`BSD-3-Clause`)
- `pyserial` → **Aetherius-OS** · geospatial/radio/sensor capability reference (`NOASSERTION`)
- `pyusb` → **Aetherius-OS** · geospatial/radio/sensor capability reference (`BSD-3-Clause`)
- `robot_localization` → **Genesis** · state estimation/fusion (`NOASSERTION`)
- `rtl-sdr` → **Aetherius-OS** · low-cost software-defined radio device support (`GPL-2.0`)
- `SatDump` → **Aetherius-OS** · satellite signal decoding (`GPL-3.0`)
- `SigMF` → **Aetherius-OS** · RF dataset metadata standard (`CC-BY-SA-4.0`)
- `SoapySDR` → **Aetherius-OS** · SDR hardware abstraction (`BSL-1.0`)
- `uhd` → **Aetherius-OS** · USRP hardware driver/API (`NOASSERTION`)
- `zenoh` → **Aetherius-OS** · distributed pub/sub/query for edge/robotics (`NOASSERTION`)

### Blockchain

**Absorption rule:** provenance, verifiable credentials, zero-knowledge and content addressing are optional **Aetherius-OS** layers documented in `docs/AETHERIUS_BLOCKCHAIN_AND_NOSTR.md`. No custody, token issuance, live-money trading or chain writes without owner approval and legal review.

- `anoncreds-rs` → **Aetherius-OS** · privacy-preserving verifiable credentials (`Apache-2.0`)
- `c2pa-rs` → **Aetherius-OS** · media provenance/content credentials (`NOASSERTION`)
- `circom` → **Aetherius-OS** · zero-knowledge circuit tooling (`GPL-3.0`)
- `kubo` → **Aetherius-OS** · storage/database/synchronization capability reference (`NOASSERTION`)
- `openfhe-development` → **Aetherius-OS** · homomorphic encryption research/library (`BSD-2-Clause`)
- `risc0` → **Aetherius-OS** · zkVM / verifiable compute reference (`Apache-2.0`)
- `SEAL` → **Aetherius-OS** · homomorphic encryption library (`MIT`)
- `snarkjs` → **Aetherius-OS** · zk proof tooling (`GPL-3.0`)
- `sp1` → **Aetherius-OS** · zkVM / verifiable compute reference (`Apache-2.0`)
- `tfhe-rs` → **Aetherius-OS** · fully homomorphic encryption library (`NOASSERTION`)

### Nostr / onion router

**Absorption rule:** the private transport layer belongs to **Aetherius-OS** network/privacy (paired with Pi-Agent `docs/ONION_ROUTING_AND_PRIVACY.md`). No direct Nostr or Tor fork exists on the account yet. `rust-libp2p` is the nearest mapped transport candidate; `kubo`/`c2pa-rs`/`anoncreds-rs` cover content addressing, provenance and identity. Owner action: fork/audit a maintained Nostr client library and a Tor/Arti or onion-service adapter before any implementation. Simulate routing and failure modes offline first; never bypass network controls.

- `rust-libp2p` → **Aetherius-OS** · peer-to-peer networking (`MIT`)

## Complete routing table

| Fork | Project | Layer | Licence | Use |
|---|---|---|---|---|
| `agent-framework` | Pi-Agent | AGENT_AND_DEVELOPER | MIT | IDE/agent/developer workflow reference |
| `antigravity-sdk-python` | Pi-Agent | AGENT_AND_DEVELOPER | Apache-2.0 | IDE/agent/developer workflow reference |
| `autogen` | Pi-Agent | AGENT_AND_DEVELOPER | CC-BY-4.0 | multi-agent orchestration reference |
| `browser-use` | Pi-Agent | AGENT_AND_DEVELOPER | MIT | browser-control agent patterns |
| `crewAI` | Pi-Agent | AGENT_AND_DEVELOPER | MIT | role/team-agent orchestration reference |
| `graphiti` | Pi-Agent | AGENT_AND_DEVELOPER | Apache-2.0 | IDE/agent/developer workflow reference |
| `langgraph` | Pi-Agent | AGENT_AND_DEVELOPER | MIT | stateful agent-graph orchestration reference |
| `OpenHands` | Pi-Agent | AGENT_AND_DEVELOPER | MIT | autonomous coding-agent workflow reference |
| `pydantic-ai` | Pi-Agent | AGENT_AND_DEVELOPER | MIT | typed agent/tool contracts |
| `SkillSpector` | Pi-Agent | AGENT_AND_DEVELOPER | Apache-2.0 | IDE/agent/developer workflow reference |
| `smolagents` | Pi-Agent | AGENT_AND_DEVELOPER | Apache-2.0 | small agent runtime reference |
| `pennylane` | Genesis | AI_MODEL_RUNTIME | Apache-2.0 | hybrid quantum ML/optimization framework |
| `qiskit` | Genesis | AI_MODEL_RUNTIME | Apache-2.0 | quantum SDK/simulation/hardware interface |
| `stable-baselines3` | Genesis | AI_MODEL_RUNTIME | MIT | reinforcement-learning algorithms for controlled experiments |
| `accelerate` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | compute/model runtime or compiler reference |
| `BitNet` | Genesis-Model | AI_MODEL_RUNTIME | MIT | low-bit/ternary-style model inference research |
| `ComfyUI` | Genesis-Model | AI_MODEL_RUNTIME | GPL-3.0 | node-based generative-media workflow reference |
| `dask` | Genesis-Model | AI_MODEL_RUNTIME | BSD-3-Clause | compute/model runtime or compiler reference |
| `Depth-Anything-V2` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | monocular depth estimation |
| `detectron2` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | Genesis avatar/voice/vision/realtime-media reference |
| `diffusers` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | diffusion image/video model pipeline |
| `executorch` | Genesis-Model | AI_MODEL_RUNTIME | NOASSERTION | edge/mobile model runtime |
| `F5-TTS` | Genesis-Model | AI_MODEL_RUNTIME | MIT | neural TTS/voice-cloning reference |
| `faster-whisper` | Genesis-Model | AI_MODEL_RUNTIME | MIT | accelerated Whisper STT |
| `ggml` | Genesis-Model | AI_MODEL_RUNTIME | MIT | low-level tensor/quantization runtime concepts |
| `iree` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | portable ML compiler/runtime |
| `kokkos` | Genesis-Model | AI_MODEL_RUNTIME | NOASSERTION | compute/model runtime or compiler reference |
| `llama.cpp` | Genesis-Model | AI_MODEL_RUNTIME | MIT | CPU-first GGUF/quantized inference |
| `mediapipe` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | realtime face/body/hand tracking |
| `mlc-llm` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | cross-platform compiled LLM deployment |
| `mmpose` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | human pose estimation |
| `ollama` | Genesis-Model | AI_MODEL_RUNTIME | MIT | local model lifecycle and inference UX/runtime |
| `onnxruntime` | Genesis-Model | AI_MODEL_RUNTIME | MIT | portable ONNX inference |
| `opencv` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | general computer vision pipeline |
| `OpenVoice` | Genesis-Model | AI_MODEL_RUNTIME | MIT | voice cloning/style transfer reference |
| `OpenVoiceOS` | Genesis-Model | AI_MODEL_RUNTIME | null | open voice-assistant stack reference |
| `OpenXR-SDK-Source` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | XR runtime/application interface |
| `peft` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | compute/model runtime or compiler reference |
| `protobuf` | Genesis-Model | AI_MODEL_RUNTIME | NOASSERTION | compute/model runtime or compiler reference |
| `ray` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | compute/model runtime or compiler reference |
| `sam2` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | image/video segmentation |
| `sherpa-onnx` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | offline STT/TTS/speech runtime |
| `transformers` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | compute/model runtime or compiler reference |
| `tvm` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | tensor compiler/runtime |
| `ultralytics` | Genesis-Model | AI_MODEL_RUNTIME | AGPL-3.0 | Genesis avatar/voice/vision/realtime-media reference |
| `unsupervised-speech-translation` | Genesis-Model | AI_MODEL_RUNTIME | null | Genesis avatar/voice/vision/realtime-media reference |
| `VibeVoice` | Genesis-Model | AI_MODEL_RUNTIME | MIT | TTS/voice generation reference |
| `VibeVoice-community` | Genesis-Model | AI_MODEL_RUNTIME | MIT | expressive long-form/multi-speaker TTS reference |
| `vllm` | Genesis-Model | AI_MODEL_RUNTIME | Apache-2.0 | high-throughput model serving |
| `whisper.cpp` | Genesis-Model | AI_MODEL_RUNTIME | MIT | local CPU-first speech recognition |
| `video-use` | Pi-Agent | AI_MODEL_RUNTIME | MIT | Genesis avatar/voice/vision/realtime-media reference |
| `BEBE-datasets` | Aetherius-OS | AUDIO_AND_MUSIC | GPL-3.0 | biology/neuroscience/health research reference |
| `alp-data` | Genesis-Model | AUDIO_AND_MUSIC | MIT | purpose not safe to infer from repository name; upstream verification required |
| `avex` | Genesis-Model | AUDIO_AND_MUSIC | MIT | purpose not safe to infer from repository name; upstream verification required |
| `voxaboxen` | Genesis-Model | AUDIO_AND_MUSIC | AGPL-3.0 | Genesis avatar/voice/vision/realtime-media reference |
| `acoustic-representation-toolbox` | Poietek | AUDIO_AND_MUSIC | null | audio/music/media engine or workflow reference |
| `animalsynth` | Poietek | AUDIO_AND_MUSIC | null | audio/music/media engine or workflow reference |
| `aubio` | Poietek | AUDIO_AND_MUSIC | GPL-3.0 | audio onset/pitch/tempo analysis |
| `audio-embeddings` | Poietek | AUDIO_AND_MUSIC | null | audio/music/media engine or workflow reference |
| `audiocraft` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `basic-pitch` | Poietek | AUDIO_AND_MUSIC | Apache-2.0 | audio-to-MIDI transcription |
| `BEBE` | Poietek | AUDIO_AND_MUSIC | GPL-3.0 | audio/music/media engine or workflow reference |
| `bioacoustic-ssl` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `bioacoustics-model-zoo` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `biodenoising` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `BirdNET-Analyzer` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `demucs` | Poietek | AUDIO_AND_MUSIC | MIT | music source separation |
| `essentia` | Poietek | AUDIO_AND_MUSIC | AGPL-3.0 | music/audio analysis |
| `librosa` | Poietek | AUDIO_AND_MUSIC | ISC | audio/music/media engine or workflow reference |
| `multiband-audio` | Poietek | AUDIO_AND_MUSIC | null | audio/music/media engine or workflow reference |
| `NatureLM-audio` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `opensoundscape` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `pedalboard` | Poietek | AUDIO_AND_MUSIC | GPL-3.0 | audio effects/plugin processing |
| `rnnoise` | Poietek | AUDIO_AND_MUSIC | BSD-3-Clause | audio/music/media engine or workflow reference |
| `sound-event-detection` | Poietek | AUDIO_AND_MUSIC | MIT | audio/music/media engine or workflow reference |
| `sound-separation` | Poietek | AUDIO_AND_MUSIC | Apache-2.0 | audio/music/media engine or workflow reference |
| `sperm-whale-clan-and-coda-detection` | Poietek | AUDIO_AND_MUSIC | Apache-2.0 | audio/music/media engine or workflow reference |
| `clap` | Universal-Bridge | AUDIO_AND_MUSIC | MIT | CLAP audio plugin standard |
| `csound` | Universal-Bridge | AUDIO_AND_MUSIC | LGPL-2.1 | audio synthesis/DSP engine |
| `fluidsynth` | Universal-Bridge | AUDIO_AND_MUSIC | LGPL-2.1 | SoundFont synthesizer |
| `jack2` | Universal-Bridge | AUDIO_AND_MUSIC | GPL-2.0 | low-latency audio/MIDI server |
| `JUCE` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | cross-platform audio/plugin application framework reference |
| `liblo` | Universal-Bridge | AUDIO_AND_MUSIC | LGPL-2.1 | audio/music/media engine or workflow reference |
| `libpd` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | audio/music/media engine or workflow reference |
| `libremidi` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | modern cross-platform MIDI I/O |
| `libsamplerate` | Universal-Bridge | AUDIO_AND_MUSIC | BSD-2-Clause | sample-rate conversion |
| `libsndfile` | Universal-Bridge | AUDIO_AND_MUSIC | LGPL-2.1 | audio file I/O |
| `lilv` | Universal-Bridge | AUDIO_AND_MUSIC | ISC | audio/music/media engine or workflow reference |
| `lv2` | Universal-Bridge | AUDIO_AND_MUSIC | ISC | open audio plugin standard |
| `miniaudio` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | audio/music/media engine or workflow reference |
| `pipewire` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | Linux professional audio/video graph |
| `portaudio` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | cross-platform audio I/O |
| `pure-data` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | visual audio/DSP patching |
| `python-rtmidi` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | audio/music/media engine or workflow reference |
| `rtaudio` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | cross-platform realtime audio I/O |
| `rtmidi` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | audio/music/media engine or workflow reference |
| `sfizz` | Universal-Bridge | AUDIO_AND_MUSIC | BSD-2-Clause | audio/music/media engine or workflow reference |
| `supercollider` | Universal-Bridge | AUDIO_AND_MUSIC | GPL-3.0 | audio synthesis/DSP language and server |
| `tracktion_engine` | Universal-Bridge | AUDIO_AND_MUSIC | NOASSERTION | DAW/audio engine reference |
| `vst3sdk` | Universal-Bridge | AUDIO_AND_MUSIC | MIT | VST3 plugin/host interfaces |
| `A2A` | Aetherius-OS | BACKEND | Apache-2.0 | agent-to-agent interoperability protocol |
| `fastapi` | Aetherius-OS | BACKEND | MIT | purpose not safe to infer from repository name; upstream verification required |
| `keycloak` | Aetherius-OS | BACKEND | Apache-2.0 | identity/OIDC/OAuth/RBAC |
| `livekit` | Aetherius-OS | BACKEND | Apache-2.0 | realtime WebRTC voice/video rooms |
| `opa` | Aetherius-OS | BACKEND | Apache-2.0 | policy-as-code authorization |
| `openbao` | Aetherius-OS | BACKEND | MPL-2.0 | self-hosted secrets management |
| `inspector` | Agent-Bridge | BACKEND | null | IDE/agent/developer workflow reference |
| `playwright` | Agent-Bridge | BACKEND | Apache-2.0 | deterministic browser automation/testing |
| `python-sdk` | Agent-Bridge | BACKEND | MIT | compute/model runtime or compiler reference |
| `servers` | Agent-Bridge | BACKEND | NOASSERTION | purpose not safe to infer from repository name; upstream verification required |
| `typescript-sdk` | Agent-Bridge | BACKEND | NOASSERTION | compute/model runtime or compiler reference |
| `grpc` | Genesis-Model | BACKEND | Apache-2.0 | compute/model runtime or compiler reference |
| `litellm` | Genesis-Model | BACKEND | NOASSERTION | compute/model runtime or compiler reference |
| `temporal` | IDE-Workspace | BACKEND | MIT | durable workflow execution reference |
| `biopython` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | general bioinformatics toolkit |
| `brainflow` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | biosensor/EEG acquisition abstraction |
| `brian2` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | spiking neural simulation |
| `cellpose` | Aetherius-OS | BIO_NEURO_AND_HEALTH | BSD-3-Clause | cell segmentation |
| `CRISPResso2` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | CRISPR editing outcome analysis |
| `DeepLabCut` | Aetherius-OS | BIO_NEURO_AND_HEALTH | LGPL-3.0 | markerless animal/human pose tracking |
| `gatk` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | genomics variant analysis |
| `mne-python` | Aetherius-OS | BIO_NEURO_AND_HEALTH | BSD-3-Clause | EEG/MEG signal analysis |
| `nengo` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | neural engineering/neuromorphic modelling |
| `nest-simulator` | Aetherius-OS | BIO_NEURO_AND_HEALTH | GPL-2.0 | spiking neural-network simulation |
| `nextflow` | Aetherius-OS | BIO_NEURO_AND_HEALTH | Apache-2.0 | biology/neuroscience/health research reference |
| `nrn` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | NEURON biophysical neural simulation |
| `opensim-core` | Aetherius-OS | BIO_NEURO_AND_HEALTH | Apache-2.0 | biology/neuroscience/health research reference |
| `pysam` | Aetherius-OS | BIO_NEURO_AND_HEALTH | MIT | biology/neuroscience/health research reference |
| `samtools` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | genomics alignment processing |
| `scanpy` | Aetherius-OS | BIO_NEURO_AND_HEALTH | BSD-3-Clause | single-cell omics analysis |
| `scikit-bio` | Aetherius-OS | BIO_NEURO_AND_HEALTH | BSD-3-Clause | biology/neuroscience/health research reference |
| `sleap` | Aetherius-OS | BIO_NEURO_AND_HEALTH | BSD-3-Clause-Clear | animal pose estimation |
| `snntorch` | Aetherius-OS | BIO_NEURO_AND_HEALTH | MIT | spiking neural networks in PyTorch |
| `spikeinterface` | Aetherius-OS | BIO_NEURO_AND_HEALTH | MIT | biology/neuroscience/health research reference |
| `tvb-root` | Aetherius-OS | BIO_NEURO_AND_HEALTH | NOASSERTION | large-scale brain network simulation |
| `anoncreds-rs` | Aetherius-OS | BLOCKCHAIN | Apache-2.0 | privacy-preserving verifiable credentials |
| `c2pa-rs` | Aetherius-OS | BLOCKCHAIN | NOASSERTION | media provenance/content credentials |
| `circom` | Aetherius-OS | BLOCKCHAIN | GPL-3.0 | zero-knowledge circuit tooling |
| `kubo` | Aetherius-OS | BLOCKCHAIN | NOASSERTION | storage/database/synchronization capability reference |
| `openfhe-development` | Aetherius-OS | BLOCKCHAIN | BSD-2-Clause | homomorphic encryption research/library |
| `risc0` | Aetherius-OS | BLOCKCHAIN | Apache-2.0 | zkVM / verifiable compute reference |
| `SEAL` | Aetherius-OS | BLOCKCHAIN | MIT | homomorphic encryption library |
| `snarkjs` | Aetherius-OS | BLOCKCHAIN | GPL-3.0 | zk proof tooling |
| `sp1` | Aetherius-OS | BLOCKCHAIN | Apache-2.0 | zkVM / verifiable compute reference |
| `tfhe-rs` | Aetherius-OS | BLOCKCHAIN | NOASSERTION | fully homomorphic encryption library |
| `beans-next` | Aetherius-OS | BUSINESS_AND_APPS | null | business/accounting/productivity app workflow reference |
| `crm` | Aetherius-OS | BUSINESS_AND_APPS | MIT | business CRM workflow/schema reference |
| `9front` | Aetherius-OS | CONTAINERS | null | small coherent OS/userland design reference |
| `cFS` | Aetherius-OS | CONTAINERS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `coreboot` | Aetherius-OS | CONTAINERS | GPL-2.0 | firmware/boot architecture |
| `cosign` | Aetherius-OS | CONTAINERS | Apache-2.0 | artifact/container signing |
| `edk2` | Aetherius-OS | CONTAINERS | NOASSERTION | OS/runtime/virtualization capability reference |
| `FreeRTOS-Kernel` | Aetherius-OS | CONTAINERS | MIT | OS/runtime/virtualization capability reference |
| `helm` | Aetherius-OS | CONTAINERS | Apache-2.0 | Kubernetes packaging |
| `in-toto` | Aetherius-OS | CONTAINERS | NOASSERTION | software supply-chain provenance/attestations |
| `opentofu` | Aetherius-OS | CONTAINERS | MPL-2.0 | infrastructure-as-code |
| `pyOCD` | Aetherius-OS | CONTAINERS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `qemu` | Aetherius-OS | CONTAINERS | NOASSERTION | machine virtualization/emulation |
| `redox` | Aetherius-OS | CONTAINERS | MIT | OS/runtime/virtualization capability reference |
| `renode` | Aetherius-OS | CONTAINERS | NOASSERTION | OS/runtime/virtualization capability reference |
| `seL4` | Aetherius-OS | CONTAINERS | NOASSERTION | capability-based microkernel/security reference |
| `systemd` | Aetherius-OS | CONTAINERS | GPL-2.0 | service lifecycle/logging/socket activation reference |
| `tock` | Aetherius-OS | CONTAINERS | NOASSERTION | OS/runtime/virtualization capability reference |
| `u-boot` | Aetherius-OS | CONTAINERS | null | "Das U-Boot" Source Tree |
| `wasmtime` | Aetherius-OS | CONTAINERS | Apache-2.0 | sandboxed WebAssembly runtime |
| `zephyr` | Aetherius-OS | CONTAINERS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `firecracker` | Agent-Bridge | CONTAINERS | Apache-2.0 | microVM isolation and fast disposable worker sandboxes |
| `gvisor` | Agent-Bridge | CONTAINERS | Apache-2.0 | userspace kernel/container isolation |
| `blender` | Poietek | CREATIVE_MEDIA_AND_GAMES | NOASSERTION | 3D/DCC/modifier/node/render pipeline reference |
| `CuraEngine` | Poietek | CREATIVE_MEDIA_AND_GAMES | AGPL-3.0 | 3D-print slicing engine |
| `FFmpeg` | Poietek | CREATIVE_MEDIA_AND_GAMES | NOASSERTION | media codecs/transcoding pipeline |
| `FreeCAD` | Poietek | CREATIVE_MEDIA_AND_GAMES | LGPL-2.1 | parametric CAD architecture/workbench reference |
| `godot-official` | Poietek | CREATIVE_MEDIA_AND_GAMES | MIT | realtime 2D/3D/game/UI engine reference |
| `IfcOpenShell` | Poietek | CREATIVE_MEDIA_AND_GAMES | LGPL-3.0 | BIM/IFC parsing and geometry |
| `kicad-source-mirror` | Poietek | CREATIVE_MEDIA_AND_GAMES | GPL-3.0 | EDA/PCB design reference |
| `OCCT` | Poietek | CREATIVE_MEDIA_AND_GAMES | LGPL-2.1 | CAD geometry kernel |
| `openfx` | Poietek | CREATIVE_MEDIA_AND_GAMES | BSD-3-Clause | creative/CAD/3D/application framework reference |
| `openscad` | Poietek | CREATIVE_MEDIA_AND_GAMES | NOASSERTION | scripted solid modelling |
| `OpenTimelineIO` | Poietek | CREATIVE_MEDIA_AND_GAMES | Apache-2.0 | editorial timeline interchange |
| `OpenUSD` | Poietek | CREATIVE_MEDIA_AND_GAMES | NOASSERTION | scene description/interchange |
| `plugin-GUI` | Poietek | CREATIVE_MEDIA_AND_GAMES | GPL-3.0 | creative/CAD/3D/application framework reference |
| `PrusaSlicer` | Poietek | CREATIVE_MEDIA_AND_GAMES | AGPL-3.0 | 3D-print slicer/workflow reference |
| `arrow` | Aetherius-OS | DATABASE | Apache-2.0 | storage/database/synchronization capability reference |
| `automerge` | Aetherius-OS | DATABASE | MIT | CRDT collaboration/sync |
| `ceph` | Aetherius-OS | DATABASE | NOASSERTION | distributed object/block/file storage |
| `cockroach` | Aetherius-OS | DATABASE | NOASSERTION | storage/database/synchronization capability reference |
| `cr-sqlite` | Aetherius-OS | DATABASE | MIT | storage/database/synchronization capability reference |
| `ditto` | Aetherius-OS | DATABASE | EPL-2.0 | storage/database/synchronization capability reference |
| `duckdb---community` | Aetherius-OS | DATABASE | MIT | storage/database/synchronization capability reference |
| `electric` | Aetherius-OS | DATABASE | Apache-2.0 | storage/database/synchronization capability reference |
| `git-lfs` | Aetherius-OS | DATABASE | NOASSERTION | build/DevOps/observability capability reference |
| `influxdb` | Aetherius-OS | DATABASE | Apache-2.0 | time-series telemetry |
| `juicefs` | Aetherius-OS | DATABASE | Apache-2.0 | storage/database/synchronization capability reference |
| `neo4j` | Aetherius-OS | DATABASE | GPL-3.0 | knowledge-graph relationships |
| `pglite` | Aetherius-OS | DATABASE | Apache-2.0 | storage/database/synchronization capability reference |
| `qdrant` | Aetherius-OS | DATABASE | Apache-2.0 | vector retrieval engine |
| `rclone` | Aetherius-OS | DATABASE | MIT | multi-cloud storage transport |
| `restic` | Aetherius-OS | DATABASE | BSD-2-Clause | encrypted backup/restore |
| `rxdb` | Aetherius-OS | DATABASE | Apache-2.0 | offline-first reactive client database |
| `scylladb` | Aetherius-OS | DATABASE | NOASSERTION | storage/database/synchronization capability reference |
| `seaweedfs` | Aetherius-OS | DATABASE | Apache-2.0 | distributed file/object storage |
| `sqlite` | Aetherius-OS | DATABASE | NOASSERTION | embedded relational persistence |
| `surrealdb` | Aetherius-OS | DATABASE | NOASSERTION | multi-model database patterns |
| `syncthing` | Aetherius-OS | DATABASE | MPL-2.0 | peer-to-peer file synchronization |
| `tikv` | Aetherius-OS | DATABASE | Apache-2.0 | storage/database/synchronization capability reference |
| `timescaledb` | Aetherius-OS | DATABASE | NOASSERTION | PostgreSQL time-series patterns |
| `valkey` | Aetherius-OS | DATABASE | BSD-3-Clause | storage/database/synchronization capability reference |
| `yjs` | Aetherius-OS | DATABASE | NOASSERTION | realtime collaborative CRDT data |
| `yugabyte-db` | Aetherius-OS | DATABASE | NOASSERTION | storage/database/synchronization capability reference |
| `bootc` | Aetherius-OS | DOCKER_CONTAINERS | NOASSERTION | transactional bootable-container/OS image update pattern |
| `buildkit` | Aetherius-OS | DOCKER_CONTAINERS | null | concurrent, cache-efficient, and Dockerfile-agnostic builder toolkit |
| `compose` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | purpose not safe to infer from repository name; upstream verification required |
| `containerd` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | container lifecycle runtime |
| `k3s` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `kind` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | OS/runtime/virtualization capability reference |
| `moby` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | container engine architecture |
| `oras` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | OCI artifact distribution |
| `runc` | Aetherius-OS | DOCKER_CONTAINERS | Apache-2.0 | OCI low-level container execution |
| `devops-directive-docker-course` | hive-mind-rea-template | DOCKER_CONTAINERS | null | build/DevOps/observability capability reference |
| `cesium` | IDE-Workspace | FRONTEND | Apache-2.0 | 3D geospatial globe/tiles reference |
| `monaco-editor` | IDE-Workspace | FRONTEND | MIT | code-editor component |
| `napari` | IDE-Workspace | FRONTEND | BSD-3-Clause | scientific multidimensional image viewer |
| `openvsx` | IDE-Workspace | FRONTEND | EPL-2.0 | open extension registry |
| `xterm.js` | IDE-Workspace | FRONTEND | MIT | web terminal component |
| `gods-eye-view` | hive-mind-rea-template | FRONTEND | NOASSERTION | geospatial/radio/sensor capability reference |
| `n8n` | Aetherius-OS | FULLSTACK | NOASSERTION | visual workflow/automation reference |
| `open-webui` | Aetherius-OS | FULLSTACK | NOASSERTION | IDE/agent/developer workflow reference |
| `code-server` | IDE-Workspace | FULLSTACK | MIT | IDE/agent/developer workflow reference |
| `tauri` | IDE-Workspace | FULLSTACK | Apache-2.0 | lightweight cross-platform desktop app shell |
| `theia` | IDE-Workspace | FULLSTACK | EPL-2.0 | extensible IDE platform reference |
| `vscode` | IDE-Workspace | FULLSTACK | MIT | editor/workbench/extension architecture reference |
| `craft-anything` | hive-mind-rea-template | FULLSTACK | Apache-2.0 | Craft Anything: understand how any software works, and craft your own. |
| `chisel` | Aetherius-OS | KERNEL_HARDWARE_AND_CHIP | Apache-2.0 | secure TCP-over-HTTP tunnelling reference |
| `OpenROAD` | Aetherius-OS | KERNEL_HARDWARE_AND_CHIP | BSD-3-Clause | build/DevOps/observability capability reference |
| `verible` | Aetherius-OS | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | build/DevOps/observability capability reference |
| `circt` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | compiler infrastructure for hardware design |
| `cocotb` | Genesis | KERNEL_HARDWARE_AND_CHIP | BSD-3-Clause | Python hardware verification |
| `cva6` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | RISC-V CPU core reference |
| `ibex` | Genesis | KERNEL_HARDWARE_AND_CHIP | Apache-2.0 | small RISC-V core reference |
| `litex` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | chip/FPGA/quantum toolchain research reference |
| `nextpnr` | Genesis | KERNEL_HARDWARE_AND_CHIP | ISC | FPGA place-and-route |
| `opentitan` | Genesis | KERNEL_HARDWARE_AND_CHIP | Apache-2.0 | open silicon/root-of-trust reference |
| `riscv-gnu-toolchain` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | RISC-V compiler toolchain |
| `riscv-isa-sim` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | RISC-V ISA simulator |
| `rocket-chip` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | RISC-V SoC generator reference |
| `verilator` | Genesis | KERNEL_HARDWARE_AND_CHIP | NOASSERTION | RTL simulation |
| `xls` | Genesis | KERNEL_HARDWARE_AND_CHIP | Apache-2.0 | hardware synthesis from higher-level programs |
| `yosys` | Genesis | KERNEL_HARDWARE_AND_CHIP | ISC | RTL synthesis |
| `llama_index` | Genesis | MEMORY_AND_KNOWLEDGE | MIT | retrieval/context framework reference |
| `mem0` | Genesis | MEMORY_AND_KNOWLEDGE | Apache-2.0 | agent memory abstraction/reference |
| `connectedhomeip` | Aetherius-OS | NETWORK | Apache-2.0 | Matter smart-home/device protocol |
| `core` | Aetherius-OS | NETWORK | Apache-2.0 | purpose not safe to infer from repository name; upstream verification required |
| `esphome` | Aetherius-OS | NETWORK | NOASSERTION | networking/messaging/device protocol reference |
| `gdal` | Aetherius-OS | NETWORK | NOASSERTION | geospatial raster/vector I/O |
| `gnuradio` | Aetherius-OS | NETWORK | GPL-3.0 | signal-processing/SDR flowgraphs |
| `gqrx` | Aetherius-OS | NETWORK | GPL-3.0 | SDR receiver UI/workflow |
| `hidapi` | Aetherius-OS | NETWORK | NOASSERTION | geospatial/radio/sensor capability reference |
| `liblsl` | Aetherius-OS | NETWORK | NOASSERTION | networking/messaging/device protocol reference |
| `libsigrok` | Aetherius-OS | NETWORK | GPL-3.0 | instrument/device acquisition abstraction |
| `libusb` | Aetherius-OS | NETWORK | LGPL-2.1 | geospatial/radio/sensor capability reference |
| `nats-server` | Aetherius-OS | NETWORK | Apache-2.0 | lightweight messaging/event bus |
| `openthread` | Aetherius-OS | NETWORK | BSD-3-Clause | Thread mesh networking |
| `Orekit` | Aetherius-OS | NETWORK | Apache-2.0 | orbital mechanics/spaceflight library |
| `PDAL` | Aetherius-OS | NETWORK | NOASSERTION | point-cloud geospatial processing |
| `PROJ` | Aetherius-OS | NETWORK | NOASSERTION | coordinate-reference transformations |
| `pulseview` | Aetherius-OS | NETWORK | GPL-3.0 | logic/signal analyzer UI |
| `pyserial` | Aetherius-OS | NETWORK | NOASSERTION | geospatial/radio/sensor capability reference |
| `pyusb` | Aetherius-OS | NETWORK | BSD-3-Clause | geospatial/radio/sensor capability reference |
| `rtl-sdr` | Aetherius-OS | NETWORK | GPL-2.0 | low-cost software-defined radio device support |
| `SatDump` | Aetherius-OS | NETWORK | GPL-3.0 | satellite signal decoding |
| `SigMF` | Aetherius-OS | NETWORK | CC-BY-SA-4.0 | RF dataset metadata standard |
| `SoapySDR` | Aetherius-OS | NETWORK | BSL-1.0 | SDR hardware abstraction |
| `uhd` | Aetherius-OS | NETWORK | NOASSERTION | USRP hardware driver/API |
| `zenoh` | Aetherius-OS | NETWORK | NOASSERTION | distributed pub/sub/query for edge/robotics |
| `phone-harness` | Agent-Bridge | NETWORK | MIT | networking/messaging/device protocol reference |
| `ardupilot` | Genesis | NETWORK | GPL-3.0 | autopilot architecture/reference |
| `FAST_LIO` | Genesis | NETWORK | GPL-2.0 | LiDAR-inertial odometry |
| `liquid-dsp` | Genesis | NETWORK | MIT | chip/FPGA/quantum toolchain research reference |
| `mavlink` | Genesis | NETWORK | NOASSERTION | drone/vehicle telemetry protocol |
| `open_vins` | Genesis | NETWORK | GPL-3.0 | visual-inertial navigation |
| `PX4-Autopilot` | Genesis | NETWORK | BSD-3-Clause | autopilot architecture/reference |
| `robot_localization` | Genesis | NETWORK | NOASSERTION | state estimation/fusion |
| `rust-libp2p` | Aetherius-OS | NOSTR_ONION_ROUTER | MIT | peer-to-peer networking |
| `7zip` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | null | OS/runtime/virtualization capability reference |
| `ansible` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | GPL-3.0 | configuration automation |
| `bazel` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | large-scale reproducible builds |
| `CMake` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | BSD-3-Clause | cross-platform native build system |
| `conan` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | MIT | C/C++ package management |
| `dagster` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | build/DevOps/observability capability reference |
| `libarchive` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | NOASSERTION | OS/runtime/virtualization capability reference |
| `llvm-project` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | NOASSERTION | build/DevOps/observability capability reference |
| `meson` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | fast native build system |
| `ninja` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | build executor |
| `pyinstaller` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | NOASSERTION | build/DevOps/observability capability reference |
| `ruff` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | MIT | build/DevOps/observability capability reference |
| `vcpkg` | Aetherius-OS | OBSERVABILITY_AND_TOOLCHAIN | MIT | C/C++ dependency management |
| `emscripten` | Genesis-Model | OBSERVABILITY_AND_TOOLCHAIN | NOASSERTION | compute/model runtime or compiler reference |
| `uv` | Genesis-Model | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | compute/model runtime or compiler reference |
| `tree-sitter` | IDE-Workspace | OBSERVABILITY_AND_TOOLCHAIN | MIT | incremental code parsing/syntax trees |
| `grafana` | hive-mind-rea-template | OBSERVABILITY_AND_TOOLCHAIN | AGPL-3.0 | observability dashboards |
| `opentelemetry-collector` | hive-mind-rea-template | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | distributed tracing/metrics/log pipeline |
| `prometheus` | hive-mind-rea-template | OBSERVABILITY_AND_TOOLCHAIN | Apache-2.0 | metrics collection/alerting |
| `hello-world-1` | Aetherius_One | REFERENCE_AND_LEARNING | null | purpose not safe to infer from repository name; upstream verification required |
| `link` | Universal-Bridge | REFERENCE_AND_LEARNING | NOASSERTION | purpose not safe to infer from repository name; upstream verification required |
| `AliceVision` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | photogrammetry/3D reconstruction |
| `bullet3` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | physics/robot simulation |
| `Carla` | Genesis | ROBOTICS_AND_EMBODIMENT | null | autonomous-vehicle simulation |
| `colmap` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | photogrammetry/SfM/MVS |
| `depthai-core` | Genesis | ROBOTICS_AND_EMBODIMENT | MIT | robotics/perception/simulation/embodiment reference |
| `drake` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | robotics planning/control/simulation |
| `genesis-world` | Genesis | ROBOTICS_AND_EMBODIMENT | Apache-2.0 | purpose not safe to infer from repository name; upstream verification required |
| `gtsam` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | factor-graph estimation |
| `gz-sim` | Genesis | ROBOTICS_AND_EMBODIMENT | Apache-2.0 | robotics/physics simulation |
| `habitat-lab` | Genesis | ROBOTICS_AND_EMBODIMENT | MIT | embodied-agent simulation |
| `IsaacLab` | Genesis | ROBOTICS_AND_EMBODIMENT | BSD-3-Clause | robot learning/simulation reference |
| `kalibr` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | camera/IMU calibration |
| `lerobot` | Genesis | ROBOTICS_AND_EMBODIMENT | Apache-2.0 | robot-learning datasets/models/tooling |
| `moveit2` | Genesis | ROBOTICS_AND_EMBODIMENT | BSD-3-Clause | robot motion planning/manipulation |
| `mujoco` | Genesis | ROBOTICS_AND_EMBODIMENT | Apache-2.0 | physics/robot simulation |
| `navigation2` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | robot navigation stack |
| `Open3D` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | 3D geometry/point-cloud toolkit |
| `openMVG` | Genesis | ROBOTICS_AND_EMBODIMENT | MPL-2.0 | structure-from-motion |
| `ORB_SLAM3` | Genesis | ROBOTICS_AND_EMBODIMENT | GPL-3.0 | visual/inertial SLAM |
| `pcl` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | point-cloud processing |
| `pinocchio` | Genesis | ROBOTICS_AND_EMBODIMENT | BSD-2-Clause | rigid-body dynamics |
| `ros2` | Genesis | ROBOTICS_AND_EMBODIMENT | null | robotics middleware and node graph |
| `ros2_control` | Genesis | ROBOTICS_AND_EMBODIMENT | Apache-2.0 | robot hardware/control abstraction |
| `rtabmap` | Genesis | ROBOTICS_AND_EMBODIMENT | NOASSERTION | RGB-D/LiDAR SLAM and mapping |
| `sofa` | Genesis | ROBOTICS_AND_EMBODIMENT | LGPL-2.1 | purpose not safe to infer from repository name; upstream verification required |
| `webots` | Genesis | ROBOTICS_AND_EMBODIMENT | Apache-2.0 | robot simulation |
| `pyvisa` | Aetherius-OS | SCIENCE_AND_MATERIALS | MIT | geospatial/radio/sensor capability reference |
| `scipy-community` | Genesis-Model | SCIENCE_AND_MATERIALS | BSD-3-Clause | compute/model runtime or compiler reference |
| `aiida-core` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | scientific workflow/provenance engine |
| `cantera` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | chemical kinetics/thermodynamics |
| `dolfinx` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | LGPL-3.0 | finite-element simulation |
| `EnergyPlus` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | building energy simulation |
| `lammps` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | GPL-2.0 | molecular dynamics simulation |
| `matminer` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | materials feature/data mining |
| `mfem` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | BSD-3-Clause | finite-element methods |
| `moose` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | LGPL-2.1 | scientific/materials/engineering engine or data reference |
| `openbabel` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | GPL-2.0 | chemical format/conversion toolkit |
| `openmm` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | null | molecular simulation |
| `petsc` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | scalable numerical solver toolkit |
| `PlasmaPy` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | BSD-3-Clause | plasma-physics analysis |
| `pymatgen` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | materials/crystal analysis |
| `pymatgen-core` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | scientific/materials/engineering engine or data reference |
| `pymeasure` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | MIT | scientific/materials/engineering engine or data reference |
| `pyscf` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | Apache-2.0 | quantum chemistry |
| `q-e` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | GPL-2.0 | electronic-structure/materials simulation |
| `rdkit` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | BSD-3-Clause | cheminformatics/molecular descriptors |
| `SU2` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | CFD/multiphysics solver |
| `warpx` | Materials-Atlas-Table-Codex---MAT | SCIENCE_AND_MATERIALS | NOASSERTION | particle-in-cell plasma simulation |
| `no-ai-slop` | Pi-Agent | SECURITY_AND_IDENTITY | MIT | security/identity/provenance capability reference |

## Absorption gates

1. **Licence gate:** identify SPDX licence and obligations; unknown/NOASSERTION is reference-only. AGPL/GPL/MPL/EPL/CC-BY-SA notice and source obligations recorded before distribution.
2. **Security gate:** dependency scan, secret scan, sandbox boundary, no auto-update from upstream without review.
3. **Capability gate:** map to an Aetherius capability ID and a target project; one primary owner project per fork.
4. **Simulation gate:** offline deterministic simulation/fixture first; no live credentials or destructive actions.
5. **Live gate:** explicit owner approval, live-data verification with recorded output, rollback path and stop control.
6. **Disposition gate:** after verified absorption, unstar/unfork/delete or retain fork as reference with a recorded decision. Do not delete learning repos merely because they are empty.

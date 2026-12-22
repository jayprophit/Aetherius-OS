# Aetherius OS — Kernel-level binary, ternary, quantum, time-crystal and AI

**Recorded:** 2026-12-22 · **Status:** REQUIREMENT + HONEST STATUS (no new hardware capability claimed)
Owner direction: Aetherius OS must have **binary, ternary, quantum, time-crystal and AI at the kernel level**.

## 1. Hard truth about "kernel level"

- **Binary** — kernels already operate in binary; the existing `kernel/compute/aetherius_kernel/binary.py` is a **NATIVE_HOST** packed uint64/XNOR/popcount reference. Real.
- **Ternary** — no ternary hardware exists on the target devices. `ternary.py` is **SIMULATED** (dual bit-masks on a binary CPU). Kernel-level support means a first-class kernel module + syscall interface that is *honestly labelled SIMULATED* until ternary hardware is present.
- **Quantum** — `quantum.py` is a **SIMULATED** local state-vector simulator (max ~24 qubits); remote QPU is **BLOCKED_DEPENDENCY**. No quantum speed-up is claimed.
- **Time crystal** — only the measured research simulator `accel-dtc-sim-r1` (DTC-8spin driven spin chain, BUILD85 experiment) exists. Treat it as a **research accelerator profile**, SIMULATED, never as perpetual energy/memory or "unlimited memory".
- **AI at kernel level** — does NOT mean running a language model in ring 0. It means the kernel enforces AI policy and dispatches AI accelerators: eBPF/LSM hooks, capability-gated model/kernel interfaces, scheduler hints for local accelerators (GPU/NPU/bit-accelerator), audit of every privileged inference request. Model weights stay in userspace/Agent-Bridge/Genesis runtime. No kernel module may download models or hold API keys.

## 2. Required kernel architecture (Aetherius Kernel — `aetherius_kernel`)

| Module | Responsibility | Backend states (capability report) |
|---|---|---|
| `ak_binary` | bit-packed binary ops, XNOR+POPCOUNT kernels, native test path | `NATIVE_HOST` (x86_64 host test) / future `NATIVE_ARM` |
| `ak_ternary` | ternary arithmetic, packing, balanced/unsigned logic | `SIMULATED` (bit-mask emulation) until real ternary hardware; `HARDWARE_GATED` |
| `ak_quantum` | circuit/state-vector simulation, circuit interface | `SIMULATED` (state-vector, ≤ N qubits cap); `REMOTE_QPU` = BLOCKED_DEPENDENCY |
| `ak_timecrystal` | DTC/spin-chain simulation driver, experiment profile | `SIMULATED` research only (DTC-8spin); no claim of hardware time crystal |
| `ak_ai` | AI policy + accelerator dispatch: eBPF/LSM hooks, cgroup/device admission, capability checks, audit events | `POLICY_ONLY`; no model weights or keys in kernel |
| `ak_dispatch` | capability report, fail-closed backend selection, no phantom devices | enforced by tests (`test_hal.py`: simulated devices must not be PHYSICAL_LOCAL) |

**Kernel rules**
1. Every op reports its backend state (`NATIVE_HOST` / `SIMULATED` / `HARDWARE_GATED` / `BLOCKED_DEPENDENCY`); nothing labelled native unless measured on that hardware.
2. The HAL **refuses to expose phantom devices** — simulated ternary/quantum/time-crystal devices are `SIMULATED_LOCAL`, never `PHYSICAL_LOCAL`.
3. `ak_ai` is policy/dispatch only; all tool calls remain with Agent-Bridge; all model inference remains userspace (Genesis/Agent-Bridge/Ollama). Kernel interfaces authenticated/capability-scoped, audited.
4. Fail-closed: unsupported backend → explicit error code, not silent fallback.
5. Same capability model is exposed to userspace via `/v1` style read-only registry so Aetherius OS UI can state truthfully what each backend is.

## 3. Kernel build & boot plan (work packages)

| ID | Deliverable | Evidence gate |
|---|---|---|
| K-01 | Kernel compute modules in a real build: `kernel/compute` wired into CMake + Linux kernel module / eBPF program build (or userspace daemon proving interfaces first) | CI build on Linux; unit tests (`kernel/compute/tests`, currently 49 pytest on a Linux box with numpy) |
| K-02 | Syscall/ioctl/UAPI contract (`ak_*`): capability query, submit binary/ternary/quantum/time-crystal op, fail-closed errors | ABI tests + fuzzing of parser |
| K-03 | HAL no-phantom enforcement integrated in kernel side; HAL report readable by userspace | test_hal in CI; e2e on QEMU |
| K-04 | Bootable kernel image (Linux-based Aetherius kernel or QEMU-tested module set); first boot smoke in QEMU | QEMU boot log in CI; no claim of bare-metal general-purpose OS |
| K-05 | `ak_ai` eBPF/LSM policy hooks: model/accelerator access admission, audit, emergency stop | e2e test: denied/approved inference request; audit records |
| K-06 | Time-crystal research driver (DTC sim) with honest `SIMULATED` label + reproducible benchmark | reproducible numbers in reports; no hardware claim |
| K-07 | Arch/Omarchy-style distribution packaging with these modules + modprobe config; ISO boot test | ISO built + booted in QEMU in CI |

## 4. Current state (verified in repo)

- `kernel/compute/aetherius_kernel/` exists: `binary.py` (NATIVE_HOST), `ternary.py`/`quantum.py` (SIMULATED), `capabilities.py`, `dispatch.py`; Python tests 49 (need numpy on a Linux runner — blocked on the iPad).
- `native/kernel/` host scaffold: `test_kernel.exe` 126 checks (x86_64, not a bootable OS).
- DTC-8spin research experiment recorded in Aetherius OS research docs (`accel-dtc-sim-r1`, SIMULATED_LOCAL).
- **Missing:** kernel/UAPI integration, bootable image, `ak_ai` hooks, kernel-side HAL enforcement, QEMU tests, ISO. Not built yet — this document is the requirement of record.

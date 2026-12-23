# Kernel HAL preflight and arm64 CI (2026-12-23)

**Module:** `kernel/compute/aetherius_kernel/hal.py`
**Tests:** `kernel/compute/tests/test_hal.py` (4 tests)

## Built

- `platform_preflight(architecture=None, system=None)` returns host arch/system/Python,
  available/blocked backends from `capability_report()`, explicit hardware-claims map and
  `no_phantom_hardware: true`.
- Claims remain false for binary custom ISA, ternary hardware, quantum hardware, GPU, NPU
  and bootable general-purpose OS; remote QPU stays blocked.
- Unknown backend lookup fails closed.
- CLI: `python -m aetherius_kernel.hal` prints JSON.
- CI kernel job now runs HAL preflight before pytest; added `kernel-arm64-tests` on
  `ubuntu-24.04-arm`.

## Verified CI (Aetherius-OS commit 4f8a71d)

- Ubuntu kernel binary/ternary/quantum job: **success** (HAL preflight + compute tests).
- **kernel tests (arm64)**: **success** (HAL preflight + compute tests).
- typecheck/test/build, secret scans, register validation, Pages: **success**.
- No GPU/QPU/ternary hardware or bootable OS claimed.

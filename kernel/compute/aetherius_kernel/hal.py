"""Hardware abstraction / platform preflight with fail-closed capability claims.

There is no phantom hardware in this report: only capabilities already declared
by the compute kernel are reported, and ternary/quantum/NPU/GPU remain
unavailable unless real evidence/backends exist.
"""
from __future__ import annotations

import json
import platform
from typing import Any

from .capabilities import capability_report

SUPPORTED_ARCH_LABELS = {"x86_64", "amd64", "aarch64", "arm64", "armv7l", "riscv64"}


def platform_preflight(architecture: str | None = None, system: str | None = None) -> dict[str, Any]:
    arch = (architecture or platform.machine() or "unknown").lower()
    sysname = (system or platform.system() or "unknown").lower()
    if not arch.strip():
        raise ValueError("architecture required")
    report = capability_report()
    available = sorted(b["backend_id"] for b in report["backends"] if b.get("available"))
    blocked = sorted(b["backend_id"] for b in report["backends"] if not b.get("available"))
    return {
        "schema_version": "1.0.0",
        "host": {"system": sysname, "architecture": arch, "python": platform.python_version()},
        "architecture_supported": arch in SUPPORTED_ARCH_LABELS,
        "execution_scope": "NATIVE_HOST_CPU_AND_SIMULATORS",
        "hardware_claims": {
            "binary_custom_isa": False,
            "ternary_hardware": False,
            "quantum_hardware": False,
            "gpu_accelerator": False,
            "npu": False,
            "bootable_general_purpose_os": False,
        },
        "available_backends": available,
        "blocked_backends": blocked,
        "kernel_verdict": report.get("verdict"),
        "no_phantom_hardware": True,
        "notes": [
            "HAL reports configured backend capabilities; it does not probe or claim unconfigured devices.",
            "Remote QPU and hardware ternary remain blocked until real provider/device evidence exists.",
        ],
    }


def backend_status(backend_id: str) -> dict[str, Any]:
    for b in capability_report()["backends"]:
        if b["backend_id"] == backend_id:
            return dict(b)
    raise KeyError("unknown backend: " + backend_id)


def main() -> int:
    print(json.dumps(platform_preflight(), indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

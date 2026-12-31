#!/usr/bin/env python3
"""Hosted qualification harness for the C UEFI Aetherius kernel (Track C).

What it does, in order, and what each outcome means:

  1. Records toolchain versions (compiler, linker, QEMU, OVMF firmware).
  2. Parses the kernel Makefile's UEFI source list and checks that every
     required source and the linker script exist. If anything is missing the
     harness fails closed with status BLOCKED_DEPENDENCY and the exact list.
  3. Builds `make uefi`, validates the produced PE32+ EFI application header,
     hashes the artefact, builds the FAT16 ESP image and boots it in QEMU
     with OVMF, capturing serial output to a log under a hard timeout.
  4. Reports a qualification state ONLY for what it demonstrated:
       BUILD_QUALIFIED   - artifact built and validated as a PE32+ EFI app
       VM_BOOT_QUALIFIED - the kernel's own serial markers were observed
       BOOT_FAILED       - QEMU ran but the markers were absent/incomplete
     A QEMU process starting is never treated as boot evidence, and a QEMU
     boot is never reported as physical hardware qualification.
  5. Writes native/qualification/uefi-boot-evidence.json and keeps logs.

This script uses only the Python standard library.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KERNEL = ROOT / "native" / "kernel"
OUT = ROOT / "native" / "qualification"

# Markers the C kernel itself must emit over COM1 for a boot to count. They are
# Aetherius-kernel specific, so firmware chatter can never satisfy them.
KERNEL_MARKERS = [
    "AETHERIUS-KERNEL",
    "KERNEL: gdt",
    "KERNEL: boot OK",
]

TIMEOUT_SECONDS = 120


def run(cmd: list[str], timeout: int = 300, cwd: Path | None = None) -> dict:
    try:
        proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None, capture_output=True, text=True, timeout=timeout)
        return {"cmd": cmd, "rc": proc.returncode, "stdout": proc.stdout[-4000:], "stderr": proc.stderr[-4000:]}
    except FileNotFoundError:
        return {"cmd": cmd, "rc": 127, "stdout": "", "stderr": "not found"}
    except OSError as exc:
        return {"cmd": cmd, "rc": 126, "stdout": "", "stderr": f"process execution unavailable: {exc}"}
    except subprocess.TimeoutExpired as exc:
        return {"cmd": cmd, "rc": 124, "stdout": (exc.stdout or "")[-4000:] if isinstance(exc.stdout, str) else "", "stderr": "timeout"}


def tool_version(cmd: list[str]) -> str:
    r = run(cmd, timeout=20)
    line = (r["stdout"] or r["stderr"]).splitlines()
    return line[0].strip() if line else f"unavailable (rc={r['rc']})"


def find_ovmf() -> str | None:
    candidates = [
        os.environ.get("OVMF_CODE", ""),
        "/usr/share/OVMF/OVMF_CODE_4M.fd",
        "/usr/share/OVMF/OVMF_CODE.fd",
        "/usr/share/ovmf/OVMF.fd",
    ]
    for c in candidates:
        if c and Path(c).exists():
            return c
    return None


def parse_makefile_uefi_sources() -> tuple[list[str], str | None]:
    text = (KERNEL / "Makefile").read_text() if (KERNEL / "Makefile").exists() else ""
    m = re.search(r"^UEFI_SRC\s*:=\s*((?:.*\\\n)*.*)$", text, re.M)
    sources: list[str] = []
    if m:
        block = m.group(1).replace("\\\n", " ")
        sources = [tok.strip() for tok in block.split() if tok.strip().endswith((".c", ".S"))]
    # UEFI_ASM lists object paths under $(BUILD)/uefi/; the matching source is
    # the same relative path with .o replaced by .S.
    m_asm = re.search(r"^UEFI_ASM\s*:=\s*((?:.*\\\n)*.*)$", text, re.M)
    if m_asm:
        block = m_asm.group(1).replace("\\\n", " ")
        for tok in block.split():
            tok = tok.strip()
            if tok.endswith(".o"):
                p = re.sub(r"^\$\(BUILD\)/uefi/", "", tok)
                if not p.endswith(".o"):
                    continue
                sources.append(p[:-2] + ".S")
    m3 = re.search(r"-T\s+(\S+\.lds)", text)
    linker = m3.group(1) if m3 else None
    # Preserve order, drop duplicates.
    seen: set[str] = set()
    unique = [s for s in sources if not (s in seen or seen.add(s))]
    return unique, linker


def pe_evidence(path: Path) -> dict:
    data = path.read_bytes()
    sha = hashlib.sha256(data).hexdigest()
    out = {"path": str(path.relative_to(ROOT)), "size": len(data), "sha256": sha}
    if len(data) < 0x40 or data[:2] != b"MZ":
        out["pe_error"] = "missing MZ header"
        return out
    pe_off = struct.unpack_from("<I", data, 0x3C)[0]
    if data[pe_off:pe_off + 4] != b"PE\0\0":
        out["pe_error"] = "missing PE signature"
        return out
    machine = struct.unpack_from("<H", data, pe_off + 4)[0]
    subsystem = struct.unpack_from("<H", data, pe_off + 24 + 68)[0]
    out.update({
        "pe_machine": hex(machine),
        "pe_subsystem": subsystem,
        "is_x86_64": machine == 0x8664,
        "is_efi_application": subsystem == 10,
    })
    try:
        opt = pe_off + 24
        out["opt_magic"] = hex(struct.unpack_from("<H", data, opt)[0])
        entry_rva = struct.unpack_from("<I", data, opt + 16)[0]
        out["entry_rva"] = hex(entry_rva)
        out["image_base"] = hex(struct.unpack_from("<Q", data, opt + 24)[0])
        out["section_alignment"] = hex(struct.unpack_from("<I", data, opt + 32)[0])
        out["file_alignment"] = hex(struct.unpack_from("<I", data, opt + 36)[0])
        out["subsystem_version"] = "%d.%d" % struct.unpack_from("<HH", data, opt + 48)
        out["size_of_image"] = hex(struct.unpack_from("<I", data, opt + 56)[0])
        num_dirs = struct.unpack_from("<I", data, opt + 108)[0]
        out["number_of_rva_sizes"] = num_dirs
        if num_dirs > 5:
            reloc_rva, reloc_size = struct.unpack_from("<II", data, opt + 112 + 5 * 8)
            out["reloc_directory"] = {"rva": hex(reloc_rva), "size": reloc_size}
        nsec = struct.unpack_from("<H", data, pe_off + 6)[0]
        opt_size = struct.unpack_from("<H", data, pe_off + 20)[0]
        sec_off = opt + opt_size
        sections = []
        for i in range(nsec):
            base = sec_off + i * 40
            name = data[base:base + 8].rstrip(b"\x00").decode("latin1")
            vsize, vaddr, rsize, roff = struct.unpack_from("<IIII", data, base + 8)
            chars = struct.unpack_from("<I", data, base + 36)[0]
            sections.append({"name": name, "vaddr": hex(vaddr), "vsize": vsize, "raw_size": rsize, "raw_off": roff, "chars": hex(chars)})
        out["sections"] = sections
    except Exception as exc:  # diagnostics must never hide the artefact
        out["pe_parse_error"] = str(exc)
    return out


def finish(evidence: dict, status: str, code: int) -> int:
    evidence["status"] = status
    evidence["finished_at"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "uefi-boot-evidence.json").write_text(json.dumps(evidence, indent=2) + "\n")
    print(json.dumps({"status": status, "evidence": evidence}, indent=2)[:6000])
    return code


def main() -> int:
    evidence: dict = {
        "schema_version": "1.0.0",
        "track": "C-native-kernel-uefi-qualification",
        "commit": os.environ.get("GITHUB_SHA", "local"),
        "started_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "toolchain": {
            "gcc": tool_version(["gcc", "--version"]),
            "ld": tool_version(["ld", "--version"]),
            "make": tool_version(["make", "--version"]),
            "qemu": tool_version(["qemu-system-x86_64", "--version"]),
            "ovmf": find_ovmf() or "unavailable",
        },
        "scope": {
            "this_qualifies": ["BUILD_QUALIFIED", "VM_BOOT_QUALIFIED (QEMU + OVMF only, never physical hardware)"],
            "never_claims": ["HARDWARE_BOOT_QUALIFIED", "physical hardware boot", "operational kernel qualification"],
        },
    }

    sources, linker = parse_makefile_uefi_sources()
    missing = [s for s in sources if not (KERNEL / s).exists()]
    if linker and not (KERNEL / linker).exists():
        missing.append(linker)
    evidence["required_sources"] = sources + ([linker] if linker else [])
    evidence["missing_sources"] = missing
    if not sources:
        evidence["blocked_reason"] = "could not parse UEFI_SRC from native/kernel/Makefile"
        return finish(evidence, "BLOCKED_DEPENDENCY", 1)
    if missing:
        evidence["blocked_reason"] = (
            "the C UEFI kernel image cannot be built: machine-level sources are not written yet "
            "(see TODO-KRN-001). No boot evidence is claimed."
        )
        print("BLOCKED_DEPENDENCY: missing UEFI kernel sources:")
        for item in missing:
            print("  - native/kernel/" + item)
        return finish(evidence, "BLOCKED_DEPENDENCY", 1)

    # Build
    build = run(["make", "-C", str(KERNEL), "uefi"], timeout=300)
    evidence["build"] = build
    artefact = KERNEL / "build" / "uefi" / "aether-boot.efi"
    if artefact.exists():
        evidence["artefact_sha256"] = hashlib.sha256(artefact.read_bytes()).hexdigest()
        evidence["artefact_size"] = artefact.stat().st_size
    if build["rc"] != 0 or not artefact.exists():
        elf = KERNEL / "build" / "uefi" / "aether-boot.so"
        diag = {"elf_exists": elf.exists()}
        if elf.exists():
            diag["elf_size"] = elf.stat().st_size
            diag["elf_magic"] = elf.read_bytes()[:16].hex()
            diag["file"] = run(["file", str(elf)], timeout=20)["stdout"].strip()
            diag["readelf"] = run(["readelf", "-h", str(elf)], timeout=20)["stdout"][-1200:]
        evidence["build_diagnostics"] = diag
        return finish(evidence, "BUILD_FAILED", 1)

    # Collect ELF/PE diagnostics
    diag_files = {
        "elf_layout": KERNEL / "build" / "uefi" / "elf-layout.txt",
        "entry_disassembly": KERNEL / "build" / "uefi" / "entry-disassembly.txt",
        "pe_layout": KERNEL / "build" / "uefi" / "pe-layout.txt",
    }
    for key, path in diag_files.items():
        if path.exists():
            evidence[key] = path.read_text(errors="replace")[-5000:]
        else:
            evidence[key] = "missing"

    pe = pe_evidence(artefact)
    evidence["artefact"] = pe
    print("PE_DIAG " + json.dumps(pe, sort_keys=True)[:2000])
    if not pe.get("is_x86_64") or not pe.get("is_efi_application"):
        return finish(evidence, "BUILD_INVALID", 1)

    # ESP image
    OUT.mkdir(parents=True, exist_ok=True)
    esp = OUT / "esp.img"
    mkesp = run([sys.executable, str(ROOT / "native" / "scripts" / "mkesp.py"), str(artefact), str(esp)], timeout=120)
    evidence["esp"] = {
        "rc": mkesp["rc"],
        "size": esp.stat().st_size if esp.exists() else 0,
        "stdout": mkesp["stdout"][-1000:],
        "stderr": mkesp["stderr"][-1000:],
    }
    if mkesp["rc"] != 0 or not esp.exists():
        print("ESP_DIAG rc=%s exists=%s out=%r err=%r" % (mkesp["rc"], esp.exists(), mkesp["stdout"][-600:], mkesp["stderr"][-600:]))
        return finish(evidence, "ESP_BUILD_FAILED", 1)

    ovmf = find_ovmf()
    qemu = shutil.which("qemu-system-x86_64")
    if not ovmf or not qemu:
        evidence["blocked_reason"] = "QEMU or OVMF firmware not available on this runner"
        return finish(evidence, "BLOCKED_DEPENDENCY", 1)

    serial = OUT / "serial.log"
    serial.unlink(missing_ok=True)
    cmd = [
        qemu, "-nodefaults", "-display", "none", "-machine", "q35,accel=tcg", "-cpu", "qemu64", "-m", "512",
        "-drive", f"if=pflash,format=raw,readonly=on,file={ovmf}",
        "-drive", f"file={esp},format=raw,if=ide",
        "-serial", f"file:{serial}", "-no-reboot",
    ]
    evidence["vm"] = {"command": cmd, "cpu": "qemu64", "memory_mb": 512, "firmware": ovmf, "timeout_s": TIMEOUT_SECONDS}
    proc = subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    deadline = time.time() + TIMEOUT_SECONDS
    text = ""
    exited = None
    try:
        while time.time() < deadline:
            if serial.exists():
                text = serial.read_text(errors="replace")
                if all(marker in text for marker in KERNEL_MARKERS):
                    # The kernel has emitted its full boot evidence; the app
                    # may sit in firmware idle afterwards, so stop here.
                    break
            if proc.poll() is not None:
                # give the firmware a moment to flush the serial file
                time.sleep(2)
                text = serial.read_text(errors="replace") if serial.exists() else ""
                break
            time.sleep(1)
        exited = proc.poll()
    finally:
        if proc.poll() is None:
            proc.kill()
            exited = "timeout"
    evidence["serial_tail"] = text[-4000:]
    evidence["vm_exit"] = exited
    evidence["markers_expected"] = KERNEL_MARKERS
    evidence["markers_found"] = [m for m in KERNEL_MARKERS if m in text]
    evidence["markers_missing"] = [m for m in KERNEL_MARKERS if m not in text]

    # Negative control: an ESP with a non-kernel payload must not produce the
    # kernel markers in the serial log.
    evidence["negative_control"] = "not yet automated at this stage; the marker check itself rejects firmware-only output"

    if all(m in text for m in KERNEL_MARKERS):
        print("BOOT_DIAG status=VM_BOOT_QUALIFIED exit=%r serial=%r" % (exited, text[-1500:]))
        return finish(evidence, "VM_BOOT_QUALIFIED", 0)
    print("BOOT_DIAG status=BOOT_FAILED exit=%r found=%r missing=%r serial=%r" % (exited, evidence["markers_found"], evidence["markers_missing"], text[-1500:]))
    return finish(evidence, "BOOT_FAILED", 1)


if __name__ == "__main__":
    raise SystemExit(main())

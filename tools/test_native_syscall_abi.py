#!/usr/bin/env python3
"""Compile-only x86-64 syscall ABI qualification.

This probe inspects compiler-generated assembly. It MUST NOT execute the
host syscall instruction: an Aetherius ABI number is not a host OS syscall.
"""
import os
import platform
from pathlib import Path
import re
import shlex
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
PROBE = r'''
#include "aether/syscall.h"
int64_t probe_syscall6(void) {
    return aether_syscall6(26, 11, 22, 33, 44, 55, 66);
}
'''
EXPECTED = {
    "rax": 26,
    "rdi": 11,
    "rsi": 22,
    "rdx": 33,
    "r10": 44,
    "r8": 55,
    "r9": 66,
}
ALIASES = {
    "eax": "rax",
    "edi": "rdi",
    "esi": "rsi",
    "edx": "rdx",
    "r10d": "r10",
    "r8d": "r8",
    "r9d": "r9",
}


class NativeSyscallABI(unittest.TestCase):
    def test_six_arguments_use_documented_x86_64_registers(self):
        self.assertIn(platform.machine().lower(), {"x86_64", "amd64"},
                      "this compile qualification requires an x86-64 host")
        with tempfile.TemporaryDirectory(prefix="aether-abi-") as tmp:
            src = Path(tmp) / "probe.c"
            out = Path(tmp) / "probe.s"
            src.write_text(PROBE, encoding="utf-8")
            subprocess.run(
                shlex.split(os.environ.get("CC", "cc")) + [
                    "-std=c11", "-O2", "-Wall", "-Wextra", "-Werror",
                    "-Wpedantic", "-S", "-I", str(ROOT / "native/kernel/include"),
                    str(src), "-o", str(out),
                ],
                check=True,
                timeout=30,
            )
            assembly = out.read_text(encoding="utf-8")
        # The constant-only fixture should emit each distinct argument into
        # its ABI register before exactly one syscall. No execution occurs.
        syscalls = list(re.finditer(r"(?m)^\s*syscall\s*(?:#.*)?$", assembly))
        self.assertEqual(len(syscalls), 1, assembly)
        prefix = assembly[:syscalls[0].start()]
        register_values = {}
        for match in re.finditer(
            r"(?m)^\s*mov(?:abs)?[lq]\s+\$(0x[0-9a-fA-F]+|\d+),\s*%(\w+)\b",
            prefix,
        ):
            immediate, name = match.groups()
            register_values[ALIASES.get(name, name)] = int(immediate, 0)
        for name, expected in EXPECTED.items():
            with self.subTest(register=name):
                self.assertEqual(register_values.get(name), expected, assembly)


if __name__ == "__main__":
    unittest.main()

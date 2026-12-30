"""Independent arbitrary-precision oracle for the pure C tick conversion.

No privileged instructions, hardware timer, or wall-clock source is used.
The native source is compiled under its freestanding warning policy and
called through a temporary host shared library to check integer arithmetic.
"""
import ctypes
import os
from pathlib import Path
import random
import shlex
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
MAX = (1 << 64) - 1


class NativeTimekeeping(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls._tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls._tmp.cleanup)
        library = Path(cls._tmp.name) / "timekeeping.so"
        subprocess.run(
            shlex.split(os.environ.get("CC", "cc"))
            + ["-std=c11", "-shared", "-fPIC", "-ffreestanding", "-fno-builtin",
               "-fno-stack-protector", "-O2", "-Wall", "-Wextra", "-Werror",
               "-Wpedantic", "-Wshadow", "-Wconversion", "-Wmissing-prototypes",
               "-Wstrict-prototypes", "-Wold-style-definition", "-I",
               str(ROOT / "native/kernel/include"),
               str(ROOT / "native/kernel/arch/x86_64/idt.c"), "-o", str(library)],
            check=True,
        )
        cls.lib = ctypes.CDLL(str(library))
        cls.fn = cls.lib.aether_ticks_to_ms
        cls.fn.argtypes = [ctypes.c_uint64, ctypes.c_uint64]
        cls.fn.restype = ctypes.c_uint64

    def check_pair(self, ticks, hz):
        expected = min(MAX, ticks * 1000 // hz) if hz else 0
        actual = self.fn(ticks, hz)
        self.assertEqual(actual, expected, (ticks, hz, actual, expected))

    def test_directed_boundaries(self):
        boundary = MAX // 1000
        values = [0, 1, 2, 999, 1000, 1001, boundary - 1, boundary,
                  boundary + 1, MAX // 2, MAX - 1, MAX]
        for ticks in values:
            for hz in values:
                with self.subTest(ticks=ticks, hz=hz):
                    self.check_pair(ticks, hz)

    def test_seeded_full_range_and_saturation(self):
        rng = random.Random(2672026)
        for _ in range(10000):
            ticks, hz = rng.getrandbits(64), rng.getrandbits(64)
            self.check_pair(ticks, hz)
            self.check_pair(ticks, rng.randrange(0, 1001))
            self.check_pair(ticks, ticks)
            self.check_pair(ticks, (ticks - 1) & MAX)

    def test_monotonic_over_old_intermediate_overflow(self):
        start = MAX // 1000 - 10
        for hz in (1, 2, 100, 1000, MAX):
            series = [self.fn(t, hz) for t in range(start, start + 21)]
            self.assertEqual(series, sorted(series))
            for ticks in range(start, start + 21):
                self.check_pair(ticks, hz)


if __name__ == "__main__":
    unittest.main()

"""Tests for the shared Virtual Low-Bit Accelerator contract."""
import json
import random
import unittest

from aetherius_kernel.lowbit_accel import (
    LowBitError, PackedBinary, PackedTernary, benchmark_lowbit, binary_dot,
    binary_gemm, binary_linear, capabilities, choose_precision, pack_binary,
)


class TestLowBitAccelerator(unittest.TestCase):
    def test_binary_pack_mask_and_xnor_popcount(self):
        p = pack_binary([1, -1, 1, 1, -1], pad_to=8)
        self.assertEqual(p.length, 5)
        self.assertEqual(p.padded_length, 8)
        self.assertEqual(p.bits, 0b01101)  # padding bits above index 4 are zero
        # explicit oracle: sum([1,-1,1,1,-1] * [1,1,-1,1,1]) = 1-1-1+1-1 = -1
        self.assertEqual(binary_dot(p, pack_binary([1, 1, -1, 1, 1], pad_to=8)), -1)
        self.assertEqual(binary_linear([[1, -1, 1, 1, -1]], [1, 1, -1, 1, 1], pad_to=8), [-1])

    def test_padding_masks_are_strict(self):
        with self.assertRaises(LowBitError):
            PackedBinary(1 << 8, 8, 8)  # padding bit set
        with self.assertRaises(LowBitError):
            PackedTernary(1 << 8, 0, 8, 8)
        self.assertEqual(binary_gemm([[-1, 1, 1, 1, 1]], [[1, 1, -1, -1, -1]], pad_to=16)[0][0], -3)
        with self.assertRaises(LowBitError):
            binary_dot(pack_binary([1, 1], pad_to=8), pack_binary([1, 1, 1], pad_to=8))

    def test_binary_and_ternary_gemm_match_scalar_reference(self):
        rng = random.Random(11)
        for _ in range(5):
            k = rng.randint(1, 20)
            m, n = rng.randint(1, 4), rng.randint(1, 4)
            Wb = [[rng.choice((-1, 1)) for _ in range(k)] for _ in range(m)]
            Ab = [[rng.choice((-1, 1)) for _ in range(k)] for _ in range(n)]
            ref = [[sum(x * y for x, y in zip(row, a)) for a in Ab] for row in Wb]
            self.assertEqual(binary_gemm(Wb, Ab, pad_to=8), ref)
            Wt = [[rng.choice((-1, 0, 1)) for _ in range(k)] for _ in range(m)]
            At = [[rng.choice((-1, 0, 1)) for _ in range(k)] for _ in range(n)]
            ref_t = [[sum(x * y for x, y in zip(row, a)) for a in At] for row in Wt]
            from aetherius_kernel.lowbit_accel import ternary_gemm
            self.assertEqual(ternary_gemm(Wt, At, pad_to=8), ref_t)

    def test_int2_int4_int8_and_adaptive_precision(self):
        from aetherius_kernel.lowbit_accel import pack_ints, unpack_ints, int_gemm, encode_quantized
        self.assertEqual(unpack_ints(pack_ints([-2, -1, 0, 1], 2), 4, 2), [-2, -1, 0, 1])
        self.assertEqual(unpack_ints(pack_ints([-8, -1, 0, 7], 4), 4, 4), [-8, -1, 0, 7])
        self.assertEqual(unpack_ints(pack_ints([-128, 0, 127], 8), 3, 8), [-128, 0, 127])
        self.assertEqual(unpack_ints(pack_ints([0, 1, 2, 3], 2, signed=False), 4, 2, signed=False), [0, 1, 2, 3])
        with self.assertRaises(LowBitError):
            pack_ints([2], 2)
        self.assertEqual(int_gemm([[1, -1, 2]], [[1, 1, -1]], 4), [[-2]])
        qb = choose_precision([1.0, 1.0, 1.0], max_abs_error=0.0)
        self.assertEqual(qb.precision, "binary")
        qt = choose_precision([-1.0, 0.0, 1.0], max_abs_error=0.0)
        self.assertEqual(qt.precision, "ternary")
        q4 = choose_precision([-3.0, 0.0, 3.0], max_abs_error=0.6)
        self.assertIn(q4.precision, ("binary", "ternary", "int4"))
        enc = encode_quantized(qb)
        self.assertIn("encoded_bytes", enc)

    def test_dispatch_capabilities_and_benchmark(self):
        from aetherius_kernel.lowbit_accel import dispatch_dot
        self.assertEqual(dispatch_dot("binary", [1, -1, 1], [-1, -1, 1], mode="bitset"), 1)
        self.assertEqual(dispatch_dot("ternary", [1, 0, -1], [1, 1, -1], mode="auto"), 2)
        self.assertEqual(dispatch_dot("binary", [1, 1], [1, -1], mode="scalar"), 0)
        caps = capabilities()
        self.assertTrue(caps["binary_gemm"] and caps["ternary_gemm"])
        self.assertFalse(caps["hardware_simd"])
        self.assertFalse(caps["gpu_execution"])
        result = benchmark_lowbit(m=4, n=4, k=16, repeats=2)
        self.assertTrue(result["all_correct"])
        self.assertIn("bitset_both_domains", result["timing_s"])


if __name__ == "__main__":
    unittest.main()

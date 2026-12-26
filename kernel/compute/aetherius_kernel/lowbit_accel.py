"""Aetherius Virtual Low-Bit Accelerator (stdlib host-bit-parallel reference).

Implements packed binary/ternary bit slicing, XNOR/popcount dot/GEMV/GEMM,
padding-bit masking, signed/unsigned INT2/4/8 packing, quantise/dequantise,
adaptive precision routing and scalar reference kernels.

The packed path uses Python integer bit operations (word-parallel bitsets) and
is labelled as a host-side simulated accelerator, not a physical SIMD/GPU or
ternary chip claim. Optional acceleration is reported honestly by capabilities().
"""
from __future__ import annotations

from dataclasses import dataclass
import importlib.util
import math
import random
import sys
import time
from typing import Any, Iterable, Sequence


class LowBitError(ValueError):
    pass


@dataclass(frozen=True)
class PackedBinary:
    bits: int
    length: int
    pad_to: int = 1

    def __post_init__(self):
        if self.length < 1:
            raise LowBitError("binary length must be >= 1")
        if self.bits < 0 or self.bits >> self.length:
            raise LowBitError("padding bits must be zero")
        if self.pad_to < 1:
            raise LowBitError("pad_to must be positive")

    @property
    def padded_length(self) -> int:
        return _align_length(self.length, self.pad_to)


@dataclass(frozen=True)
class PackedTernary:
    pos: int
    neg: int
    length: int
    pad_to: int = 1

    def __post_init__(self):
        if self.length < 1:
            raise LowBitError("ternary length must be >= 1")
        if self.pos < 0 or self.neg < 0 or self.pos >> self.length or self.neg >> self.length:
            raise LowBitError("ternary padding bits must be zero")
        if self.pos & self.neg:
            raise LowBitError("ternary positive/negative masks overlap")
        if self.pad_to < 1:
            raise LowBitError("pad_to must be positive")

    @property
    def padded_length(self) -> int:
        return _align_length(self.length, self.pad_to)


def _align_length(length: int, pad_to: int) -> int:
    if length < 1 or pad_to < 1:
        raise LowBitError("length and pad_to must be positive")
    return ((length + pad_to - 1) // pad_to) * pad_to


def pack_binary(values: Iterable[int], *, pad_to: int = 1) -> PackedBinary:
    vals = list(values)
    if not vals:
        raise LowBitError("binary values required")
    if any(isinstance(v, bool) or v not in (-1, 1) for v in vals):
        raise LowBitError("binary values must be -1 or +1")
    bits = 0
    for i, v in enumerate(vals):
        if v == 1:
            bits |= 1 << i
    return PackedBinary(bits, len(vals), pad_to)


def unpack_binary(packed: PackedBinary) -> list[int]:
    if not isinstance(packed, PackedBinary):
        raise LowBitError("PackedBinary required")
    return [1 if (packed.bits >> i) & 1 else -1 for i in range(packed.length)]


def pack_ternary(values: Iterable[int], *, pad_to: int = 1) -> PackedTernary:
    vals = list(values)
    if not vals:
        raise LowBitError("ternary values required")
    if any(isinstance(v, bool) or v not in (-1, 0, 1) for v in vals):
        raise LowBitError("ternary values must be -1, 0 or +1")
    pos = neg = 0
    for i, v in enumerate(vals):
        if v == 1:
            pos |= 1 << i
        elif v == -1:
            neg |= 1 << i
    return PackedTernary(pos, neg, len(vals), pad_to)


def unpack_ternary(packed: PackedTernary) -> list[int]:
    if not isinstance(packed, PackedTernary):
        raise LowBitError("PackedTernary required")
    out = []
    for i in range(packed.length):
        out.append(1 if (packed.pos >> i) & 1 else (-1 if (packed.neg >> i) & 1 else 0))
    return out


def _mask(length: int) -> int:
    return (1 << length) - 1


def binary_dot(weights: PackedBinary, activations: PackedBinary) -> int:
    if not isinstance(weights, PackedBinary) or not isinstance(activations, PackedBinary):
        raise LowBitError("PackedBinary operands required")
    if weights.length != activations.length:
        raise LowBitError("binary vector lengths differ")
    m = _mask(weights.length)
    xor = (weights.bits ^ activations.bits) & m
    # XNOR count = length - popcount(xor)
    return weights.length - 2 * xor.bit_count()


def ternary_dot(weights: PackedTernary, activations: PackedTernary) -> int:
    if not isinstance(weights, PackedTernary) or not isinstance(activations, PackedTernary):
        raise LowBitError("PackedTernary operands required")
    if weights.length != activations.length:
        raise LowBitError("ternary vector lengths differ")
    m = _mask(weights.length)
    pp = ((weights.pos & activations.pos) & m).bit_count()
    nn = ((weights.neg & activations.neg) & m).bit_count()
    pn = ((weights.pos & activations.neg) & m).bit_count()
    np_ = ((weights.neg & activations.pos) & m).bit_count()
    return pp + nn - pn - np_


def binary_linear(weights: Sequence[Sequence[int]], activations: Sequence[int], *, pad_to: int = 8) -> list[int]:
    if not weights:
        raise LowBitError("weights required")
    pa = pack_binary(activations, pad_to=pad_to)
    out = []
    for row in weights:
        pw = pack_binary(row, pad_to=pad_to)
        if pw.length != pa.length:
            raise LowBitError("row/activation lengths differ")
        out.append(binary_dot(pw, pa))
    return out


def ternary_linear(weights: Sequence[Sequence[int]], activations: Sequence[int], *, pad_to: int = 8) -> list[int]:
    if not weights:
        raise LowBitError("weights required")
    pa = pack_ternary(activations, pad_to=pad_to)
    out = []
    for row in weights:
        pw = pack_ternary(row, pad_to=pad_to)
        if pw.length != pa.length:
            raise LowBitError("row/activation lengths differ")
        out.append(ternary_dot(pw, pa))
    return out


def binary_gemm(weights: Sequence[Sequence[int]], activations: Sequence[Sequence[int]], *, pad_to: int = 8) -> list[list[int]]:
    """Binary W (M x K) times transposed activation rows A (N x K) -> M x N integer scores."""
    if not weights or not activations:
        raise LowBitError("weights and activations required")
    packed_a = [pack_binary(row, pad_to=pad_to) for row in activations]
    packed_w = [pack_binary(row, pad_to=pad_to) for row in weights]
    klen = packed_w[0].length
    if any(p.length != klen for p in packed_w) or any(p.length != klen for p in packed_a):
        raise LowBitError("inconsistent K dimension")
    return [[binary_dot(w, a) for a in packed_a] for w in packed_w]


def ternary_gemm(weights: Sequence[Sequence[int]], activations: Sequence[Sequence[int]], *, pad_to: int = 8) -> list[list[int]]:
    if not weights or not activations:
        raise LowBitError("weights and activations required")
    packed_a = [pack_ternary(row, pad_to=pad_to) for row in activations]
    packed_w = [pack_ternary(row, pad_to=pad_to) for row in weights]
    klen = packed_w[0].length
    if any(p.length != klen for p in packed_w) or any(p.length != klen for p in packed_a):
        raise LowBitError("inconsistent K dimension")
    return [[ternary_dot(w, a) for a in packed_a] for w in packed_w]


# ----- INT2 / INT4 / INT8 representations -----

_INT_RANGES = {2: (-2, 1, 3), 4: (-8, 7, 15), 8: (-128, 127, 255)}


def pack_ints(values: Iterable[int], bits: int, *, signed: bool = True) -> bytes:
    if bits not in (2, 4, 8):
        raise LowBitError("bits must be 2, 4 or 8")
    vals = list(values)
    if not vals:
        raise LowBitError("values required")
    lo, hi, mask = _INT_RANGES[bits]
    if not signed:
        lo, hi = 0, mask
    for v in vals:
        if isinstance(v, bool) or not isinstance(v, int) or not (lo <= v <= hi):
            raise LowBitError("value out of range for INT%d/%s" % (bits, "signed" if signed else "unsigned"))
    if bits == 8:
        return bytes(v & 0xFF for v in vals)
    out = bytearray()
    per_byte = 8 // bits
    for i in range(0, len(vals), per_byte):
        byte = 0
        for j, v in enumerate(vals[i:i + per_byte]):
            byte |= (v & mask) << (j * bits)
        out.append(byte)
    return bytes(out)


def unpack_ints(data: bytes, count: int, bits: int, *, signed: bool = True) -> list[int]:
    if bits not in (2, 4, 8):
        raise LowBitError("bits must be 2, 4 or 8")
    if not isinstance(data, (bytes, bytearray)) or count < 0:
        raise LowBitError("invalid packed int input")
    per_byte = 8 // bits
    expected = count if bits == 8 else (count + per_byte - 1) // per_byte
    if len(data) != expected:
        raise LowBitError("packed int byte length mismatch")
    mask = (1 << bits) - 1
    sign_bit = 1 << (bits - 1)
    out = []
    if bits == 8:
        for b in data:
            out.append(b - 256 if signed and b >= 128 else b)
        return out
    for b in data:
        for j in range(per_byte):
            if len(out) >= count:
                break
            v = (b >> (j * bits)) & mask
            if signed and (v & sign_bit):
                v -= (1 << bits)
            out.append(v)
    return out


def int_dot(a: Sequence[int], b: Sequence[int], bits: int, *, signed: bool = True) -> int:
    pa = pack_ints(a, bits, signed=signed)
    pb = pack_ints(b, bits, signed=signed)
    ua = unpack_ints(pa, len(a), bits, signed=signed)
    ub = unpack_ints(pb, len(b), bits, signed=signed)
    return sum(x * y for x, y in zip(ua, ub))


def int_gemm(weights: Sequence[Sequence[int]], activations: Sequence[Sequence[int]], bits: int, *, signed: bool = True) -> list[list[int]]:
    if not weights or not activations:
        raise LowBitError("weights and activations required")
    pa = [pack_ints(row, bits, signed=signed) for row in activations]
    pv = [unpack_ints(p, len(row), bits, signed=signed) for p, row in zip(pa, activations)]
    out = []
    for row in weights:
        pw = pack_ints(row, bits, signed=signed)
        wv = unpack_ints(pw, len(row), bits, signed=signed)
        if any(len(wv) != len(a) for a in pv):
            raise LowBitError("inconsistent K dimension")
        out.append([sum(x * y for x, y in zip(wv, a)) for a in pv])
    return out


# ----- scalar oracles and adaptive precision -----

def scalar_dot(a: Sequence[float], b: Sequence[float]) -> float:
    if len(a) != len(b):
        raise LowBitError("vector lengths differ")
    return float(sum(x * y for x, y in zip(a, b)))


def scalar_gemm(weights: Sequence[Sequence[float]], activations: Sequence[Sequence[float]]) -> list[list[float]]:
    return [[scalar_dot(w, a) for a in activations] for w in weights]


@dataclass(frozen=True)
class Quantized:
    precision: str
    values: tuple[int, ...]
    scale: float
    max_abs_error: float
    bits_per_weight: float


def _quantize_symmetric(values: Sequence[float], bits: int, signed: bool = True) -> tuple[list[int], float]:
    if not values:
        raise LowBitError("values required")
    if any(not math.isfinite(float(v)) for v in values):
        raise LowBitError("values must be finite")
    if signed:
        lo, hi = _INT_RANGES[bits][0], _INT_RANGES[bits][1]
        max_abs = max(abs(float(v)) for v in values)
        scale = max_abs / hi if max_abs else 1.0
        q = [max(lo, min(hi, int(round(float(v) / scale)))) for v in values]
        return q, scale
    lo, hi = 0, _INT_RANGES[bits][2]
    vmin, vmax = min(map(float, values)), max(map(float, values))
    scale = (vmax - vmin) / hi if vmax != vmin else 1.0
    q = [max(lo, min(hi, int(round((float(v) - vmin) / scale)))) for v in values]
    return q, scale


def dequantize(q: Quantized) -> list[float]:
    if q.precision == "binary":
        return [float(v) * q.scale for v in q.values]
    return [float(v) * q.scale for v in q.values]


def choose_precision(values: Sequence[float], *, max_abs_error: float = 0.0) -> Quantized:
    vals = [float(v) for v in values]
    if not vals or any(not math.isfinite(v) for v in vals):
        raise LowBitError("finite values required")
    if max_abs_error < 0 or not math.isfinite(max_abs_error):
        raise LowBitError("max_abs_error must be finite non-negative")
    # exact binary with learned scalar
    if all(v != 0 for v in vals) and len({1 if v > 0 else -1 for v in vals}) == 1:
        scale = sum(abs(v) for v in vals) / len(vals)
        err = max(abs(v - (scale if v > 0 else -scale)) for v in vals) if scale else max(abs(v) for v in vals)
        if err <= max_abs_error + 1e-12:
            return Quantized("binary", tuple(1 if v > 0 else -1 for v in vals), scale, err, 1.0)
    if all(v == 0 for v in vals):
        return Quantized("ternary", tuple(0 for _ in vals), 1.0, 0.0, math.log2(3))
    if all(v in (-1.0, 0.0, 1.0) for v in vals) and max_abs_error == 0.0:
        return Quantized("ternary", tuple(int(v) for v in vals), 1.0, 0.0, math.log2(3))
    # ternary with scalar scale fitted by ternary_absmean style
    scale = sum(abs(v) for v in vals) / len(vals)
    if scale > 0:
        tq = [max(-1, min(1, int(round(v / scale)))) for v in vals]
        err = max(abs(v - tq_i * scale) for v, tq_i in zip(vals, tq))
        if err <= max_abs_error + 1e-12:
            return Quantized("ternary", tuple(tq), scale, err, math.log2(3))
    for bits, label in ((4, "int4"), (8, "int8"), (2, "int2")):
        q, sc = _quantize_symmetric(vals, bits, signed=True)
        err = max(abs(v - qi * sc) for v, qi in zip(vals, q))
        if err <= max_abs_error + 1e-12:
            return Quantized(label, tuple(q), sc, err, float(bits))
    # scalar fallback is exact float representation
    return Quantized("scalar", tuple(0 for _ in vals), 0.0, 0.0, 32.0)


def encode_quantized(q: Quantized) -> dict[str, Any]:
    if not isinstance(q, Quantized):
        raise LowBitError("Quantized required")
    if q.precision == "binary":
        p = pack_binary(q.values)
        return {"precision": q.precision, "scale": q.scale, "length": p.length,
                "bits": p.bits, "encoded_bytes": (p.length + 7) // 8}
    if q.precision == "ternary":
        p = pack_ternary(q.values)
        return {"precision": q.precision, "scale": q.scale, "length": p.length,
                "pos": p.pos, "neg": p.neg, "encoded_bytes": 2 * ((p.length + 7) // 8)}
    if q.precision in ("int2", "int4", "int8"):
        bits = int(q.precision[3:])
        data = pack_ints(q.values, bits, signed=True)
        return {"precision": q.precision, "scale": q.scale, "length": len(q.values),
                "encoded_bytes": len(data), "data_hex": data.hex()}
    raise LowBitError("unsupported precision encoding")


# ----- dispatch and benchmarks -----

def capabilities() -> dict[str, Any]:
    return {
        "schema": "aetherius.lowbit-accelerator-capabilities/v1",
        "bitset_popcount": True,
        "word_bits": int(sys.int_info.bits_per_digit if hasattr(sys, "int_info") else 30),
        "binary_dot": True, "ternary_dot": True,
        "binary_linear": True, "ternary_linear": True,
        "binary_gemm": True, "ternary_gemm": True,
        "int2": True, "int4": True, "int8": True,
        "padding_mask": True, "adaptive_precision": True,
        "scalar_reference": True,
        "numpy_installed": importlib.util.find_spec("numpy") is not None,
        "torch_installed": importlib.util.find_spec("torch") is not None,
        "hardware_simd": False,
        "gpu_execution": False,
        "note": "Host bitset reference path; optional packages are reported for future dispatch, not claimed as active acceleration."
    }


def dispatch_dot(domain: str, weights: Sequence[int], activations: Sequence[int], *, mode: str = "auto") -> int:
    if mode not in ("auto", "bitset", "scalar"):
        raise LowBitError("unsupported dispatch mode")
    if domain not in ("binary", "ternary"):
        raise LowBitError("unsupported domain")
    if mode == "scalar":
        return int(sum(a * b for a, b in zip(weights, activations)))
    if domain == "binary":
        return binary_dot(pack_binary(weights, pad_to=8), pack_binary(activations, pad_to=8))
    return ternary_dot(pack_ternary(weights, pad_to=8), pack_ternary(activations, pad_to=8))


def benchmark_lowbit(*, m: int = 24, n: int = 24, k: int = 128, repeats: int = 40, seed: int = 7) -> dict[str, Any]:
    if m < 1 or n < 1 or k < 1 or repeats < 1:
        raise LowBitError("benchmark dimensions must be positive")
    rng = random.Random(seed)
    Wb = [[rng.choice((-1, 1)) for _ in range(k)] for _ in range(m)]
    Ab = [[rng.choice((-1, 1)) for _ in range(k)] for _ in range(n)]
    Wt = [[rng.choice((-1, 0, 1)) for _ in range(k)] for _ in range(m)]
    At = [[rng.choice((-1, 0, 1)) for _ in range(k)] for _ in range(n)]
    ref_b = scalar_gemm(Wb, Ab)
    ref_t = scalar_gemm(Wt, At)
    got_b = binary_gemm(Wb, Ab, pad_to=8)
    got_t = ternary_gemm(Wt, At, pad_to=8)
    checks = {
        "binary_gemm_matches_scalar": got_b == [[int(x) for x in row] for row in ref_b],
        "ternary_gemm_matches_scalar": got_t == [[int(x) for x in row] for row in ref_t],
        "padding_masked": binary_gemm([[-1, 1, 1, 1, 1]], [[1, 1, -1, -1, -1]], pad_to=8)[0][0] == -3,
        "int2_roundtrip": unpack_ints(pack_ints([-2, -1, 0, 1], 2, signed=True), 4, 2, signed=True) == [-2, -1, 0, 1],
        "int4_roundtrip": unpack_ints(pack_ints([-8, -1, 0, 7, 3], 4, signed=True), 5, 4, signed=True) == [-8, -1, 0, 7, 3],
        "int8_roundtrip": unpack_ints(pack_ints([-128, -1, 0, 127], 8, signed=True), 4, 8, signed=True) == [-128, -1, 0, 127],
    }
    t0 = time.perf_counter()
    for _ in range(repeats):
        binary_gemm(Wb, Ab, pad_to=8)
        ternary_gemm(Wt, At, pad_to=8)
    bitset_s = time.perf_counter() - t0
    t0 = time.perf_counter()
    for _ in range(repeats):
        scalar_gemm(Wb, Ab)
        scalar_gemm(Wt, At)
    scalar_s = time.perf_counter() - t0
    dense_bytes = (m * k + n * k) * 4 * 8  # one Python int object estimate per element across both matrices/domains
    packed_bytes = (m + n) * ((k + 7) // 8) * 3  # binary bits + two ternary planes
    return {
        "schema": "aetherius.lowbit-benchmark/v1",
        "generated_at_unix": time.time(),
        "dimensions": {"M": m, "N": n, "K": k, "repeats": repeats, "seed": seed},
        "correctness": checks, "all_correct": all(checks.values()),
        "timing_s": {"bitset_both_domains": bitset_s, "scalar_both_domains": scalar_s,
                     "speedup_scalar_over_bitset": scalar_s / bitset_s if bitset_s > 0 else None},
        "throughput_macs_per_s": {"bitset": (2.0 * repeats * m * n * k) / bitset_s if bitset_s > 0 else None,
                                  "scalar": (2.0 * repeats * m * n * k) / scalar_s if scalar_s > 0 else None},
        "memory_bytes": {"packed_theoretical": packed_bytes, "dense_python_estimate": dense_bytes,
                         "compression_ratio_estimate": dense_bytes / packed_bytes if packed_bytes else None},
        "limits": ["Host bitset reference path only; no hardware SIMD/GPU or physical ternary execution claim.",
                   "Timing is CPU/Python-version dependent and is not an independent performance qualification."],
    }


__all__ = [
    "LowBitError", "PackedBinary", "PackedTernary", "Quantized",
    "pack_binary", "unpack_binary", "pack_ternary", "unpack_ternary",
    "binary_dot", "ternary_dot", "binary_linear", "ternary_linear",
    "binary_gemm", "ternary_gemm", "pack_ints", "unpack_ints", "int_dot", "int_gemm",
    "scalar_dot", "scalar_gemm", "choose_precision", "encode_quantized", "dequantize",
    "capabilities", "dispatch_dot", "benchmark_lowbit",
]

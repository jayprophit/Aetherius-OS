"""Aetherius compute kernel: binary, balanced ternary, quantum simulation and low-bit accelerator.

Heavy optional numpy modules are loaded lazily so the stdlib low-bit accelerator
and bridge remain importable on workers without numpy.
"""
from importlib import import_module

__version__ = "0.3.0"

_LAZY = {
    "bin_dot": "binary", "bin_linear": "binary", "pack_bits": "binary", "to_pm1": "binary",
    "capability_report": "capabilities",
    "platform_preflight": "hal",
    "BinaryKernel": "dispatch", "ComputeKernel": "dispatch", "QuantumKernel": "dispatch", "TernaryKernel": "dispatch",
    "MAX_SIMULATED_QUBITS": "quantum", "ExecutionResult": "quantum",
    "LocalStatevectorBackend": "quantum", "QuantumProgram": "quantum",
    "QuantumUnavailableError": "quantum", "RemoteQPUBackend": "quantum", "probs_of": "quantum",
    "pack_ternary": "ternary", "ter_dot": "ternary", "ter_linear": "ternary", "to_ter_ref": "ternary",
    "TERNARY_EXECUTION_CLASS": "ternary", "TERNARY_DOMAIN": "ternary", "labelled_ternary_result": "ternary",
    "EXECUTION_CLASSES": "execution", "COMPUTATIONAL_DOMAINS": "execution",
    "validate_backend_record": "execution", "execution_report": "execution", "taxonomy": "execution",
    "NUMERICAL_REPRESENTATIONS": "execution", "ACCELERATION_MODES": "execution",
    "EXECUTION_LOCATIONS": "execution", "EXECUTION_TOPOLOGIES": "execution",
    "HARDWARE_TARGETS": "execution", "AVAILABILITY_STATES": "execution",
    "TriComputeBridge": "bridge", "BackendSpec": "bridge", "ComputeTask": "bridge", "BridgeResult": "bridge", "SecurityPolicy": "bridge",
    "LowBitError": "lowbit_accel", "PackedBinary": "lowbit_accel", "PackedTernary": "lowbit_accel",
    "pack_binary": "lowbit_accel", "pack_ternary": "lowbit_accel",
    "binary_gemm": "lowbit_accel", "ternary_gemm": "lowbit_accel", "benchmark_lowbit": "lowbit_accel",
    "choose_precision": "lowbit_accel",
}

__all__ = sorted(_LAZY)


def __getattr__(name):
    if name in _LAZY:
        module = import_module("." + _LAZY[name], __name__)
        value = getattr(module, name)
        globals()[name] = value
        return value
    raise AttributeError("module %r has no attribute %r" % (__name__, name))

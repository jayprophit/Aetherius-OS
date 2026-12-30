"""KRN-014: ternary and quantum execution stay simulation-only and fail closed.

These tests are the acceptance evidence for TODO-KRN-014:
  * local ternary and state-vector simulation run offline and deterministically
  * every simulated result carries the SIMULATED label
  * the online backend is disabled by default and fails closed
  * no hardware claim exists without measured evidence
"""

import json
from pathlib import Path

import numpy as np
import pytest

from aetherius_kernel import (
    TERNARY_DOMAIN,
    TERNARY_EXECUTION_CLASS,
    LocalStatevectorBackend,
    QuantumKernel,
    QuantumProgram,
    QuantumUnavailableError,
    RemoteQPUBackend,
    TernaryKernel,
    labelled_ternary_result,
)
from aetherius_kernel.capabilities import capability_report


def test_ternary_simulation_is_offline_and_deterministic():
    rng = np.random.default_rng(85)
    w = rng.choice([-1, 0, 1], size=200).astype(np.int8)
    a = rng.choice([-1, 0, 1], size=200).astype(np.int8)
    kernel = TernaryKernel()
    expected = int((w.astype(np.int64) * a.astype(np.int64)).sum())
    assert kernel.dot(w, a) == expected
    assert kernel.dot(w, a) == kernel.dot(w, a)

    W = rng.choice([-1, 0, 1], size=(4, 130)).astype(np.int8)
    v = rng.choice([-1, 0, 1], size=130).astype(np.int8)
    reference = [int((W[r].astype(np.int64) * v.astype(np.int64)).sum()) for r in range(4)]
    assert kernel.linear(W, v) == reference
    assert kernel.linear(W, v) == kernel.linear(W, v)


def test_statevector_simulation_is_offline_and_deterministic():
    program = QuantumProgram(2).h(0).cnot(0, 1)
    first = LocalStatevectorBackend().run(program, shots=200, seed=85)
    second = LocalStatevectorBackend().run(program, shots=200, seed=85)
    assert first.counts == second.counts
    assert sum(first.counts.values()) == 200
    assert np.allclose(np.asarray(first.statevector), np.asarray(second.statevector), atol=0, rtol=0)
    # The Bell state is [1/sqrt2, 0, 0, 1/sqrt2] regardless of host hardware.
    sv = np.asarray(first.statevector)
    assert np.allclose(np.abs(sv) ** 2, [0.5, 0.0, 0.0, 0.5], atol=1e-12)


def test_every_ternary_result_is_labelled_simulated():
    kernel = TernaryKernel()
    assert kernel.execution_class == "SIMULATED"
    assert kernel.domain == "TERNARY_SIMULATED"
    assert TERNARY_EXECUTION_CLASS == "SIMULATED"
    assert TERNARY_DOMAIN == "TERNARY_SIMULATED"

    result = kernel.dot_labelled([1, 0, -1], [1, -1, 0])
    assert result["value"] == 1
    assert result["execution_class"] == "SIMULATED"
    assert result["domain"] == "TERNARY_SIMULATED"
    assert result["operation"] == "dot"

    linear = kernel.linear_labelled([[1, 0, -1], [0, 1, 1]], [1, -1, 0])
    assert linear["execution_class"] == "SIMULATED"
    assert linear["operation"] == "linear"
    assert linear["value"] == [1, -1]

    # The helper labels a bare value the same way.
    wrapped = labelled_ternary_result(7, operation="dot", K=3)
    assert wrapped == {
        "domain": "TERNARY_SIMULATED",
        "execution_class": "SIMULATED",
        "operation": "dot",
        "value": 7,
        "K": 3,
    }


def test_every_quantum_result_is_labelled_simulated():
    result = LocalStatevectorBackend().run(QuantumProgram(1).h(0), shots=10, seed=1)
    assert result.domain == "QUANTUM_SIMULATED"
    assert result.metadata["execution_class"] == "SIMULATED"
    assert result.to_dict()["domain"] == "QUANTUM_SIMULATED"
    assert result.to_dict()["metadata"]["execution_class"] == "SIMULATED"
    assert LocalStatevectorBackend.execution_class == "SIMULATED"
    assert QuantumKernel().execution_class == "SIMULATED"
    assert QuantumKernel().backend.execution_class == "SIMULATED"


def test_remote_qpu_is_disabled_by_default_and_fails_closed():
    kernel = QuantumKernel()
    assert isinstance(kernel.backend, LocalStatevectorBackend)
    assert RemoteQPUBackend.enabled is False
    assert RemoteQPUBackend.available is False

    with pytest.raises(QuantumUnavailableError) as exc:
        RemoteQPUBackend().run(QuantumProgram(1).x(0))
    assert exc.value.code == "QUANTUM_HARDWARE_BLOCKED_DEPENDENCY"

    # Extra arguments do not open a fallback path.
    with pytest.raises(QuantumUnavailableError) as again:
        RemoteQPUBackend().run(QuantumProgram(1).x(0), shots=10, seed=1)
    assert again.value.code == "QUANTUM_HARDWARE_BLOCKED_DEPENDENCY"

    caps = capability_report()
    by_id = {backend["backend_id"]: backend for backend in caps["backends"]}
    remote = by_id["aetherius.quantum.remote-qpu"]
    assert remote["available"] is False
    assert remote["execution_class"] == "BLOCKED_DEPENDENCY"
    assert remote["limits"]["provider"] is None
    assert remote["limits"]["device"] is None


def test_no_hardware_claim_without_measured_evidence():
    caps = capability_report()
    claims = caps["claims"]
    assert claims["ternary_hardware"] is False
    assert claims["quantum_hardware"] is False
    assert claims["ternary_simulated"] is True
    assert claims["quantum_simulated"] is True

    # Nothing is recorded as HARDWARE: a hardware class would require measured
    # evidence on named hardware, and none exists.
    for backend in caps["backends"]:
        assert backend["execution_class"] != "HARDWARE", backend["backend_id"]
        if backend["domain"] in ("TERNARY", "QUANTUM"):
            assert backend["execution_class"] in ("SIMULATED", "BLOCKED_DEPENDENCY")
        if backend["execution_class"] == "BLOCKED_DEPENDENCY":
            assert backend["available"] is False

    manifest = json.loads((Path(__file__).resolve().parents[1] / "manifest.json").read_text())
    backends = manifest["backends"]
    assert backends["ternary"]["execution_class"] == "SIMULATED"
    assert backends["ternary"]["hardware_ternary"] is False
    assert backends["quantum"]["execution_class"] == "SIMULATED"
    assert backends["quantum"]["hardware_quantum"] is False
    assert backends["remote_qpu"]["execution_class"] == "BLOCKED_DEPENDENCY"
    assert backends["remote_qpu"]["available"] is False

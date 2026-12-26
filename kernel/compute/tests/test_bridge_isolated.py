"""Stage 40: execute real trusted kernels in independently killable workers."""
import os
import signal
import tempfile
import threading
import time
import types
import unittest
from unittest.mock import patch

from aetherius_kernel import isolated_worker
from aetherius_kernel.bridge import (
    BackendSpec, ComputeTask, ExecutionFailed, NoEligibleBackend, ResourceLimit,
    SecurityPolicy, SecurityViolation, TriComputeBridge, ValidationError,
    validate_quantum_operation,
)


def bridge(**kw):
    b = TriComputeBridge(SecurityPolicy(require_isolated_execution=True, **kw),
                         registration_authority=lambda spec: True)
    b.register_isolated_defaults()
    return b


def binary(task_id="binary"):
    return ComputeTask(task_id, "binary", "dot",
                       {"weights": [1, 0, 1], "activations": [1, 1, 0]})


class TestQuantumEndianness(unittest.TestCase):
    def test_reversed_measurement_is_not_an_alternative_convention(self):
        task = ComputeTask("little-endian", "quantum", "run", {
            "program": {"n_qubits": 2, "gates": [{"name": "x", "targets": [0]}]},
            "shots": 10,
        })
        result = types.SimpleNamespace(n_qubits=2, shots=10, counts={"01": 10})
        self.assertTrue(validate_quantum_operation(task, result))
        result.counts = {"10": 10}
        self.assertFalse(validate_quantum_operation(task, result))

    def test_nonfinite_statevector_is_rejected(self):
        task = ComputeTask("nan-state", "quantum", "run", {
            "program": {"n_qubits": 1, "gates": [{"name": "x", "targets": [0]}]}})
        result = types.SimpleNamespace(n_qubits=1, shots=0,
                                       statevector=[complex(float("nan"), 0), 1+0j])
        self.assertFalse(validate_quantum_operation(task, result))


class TestIsolatedPolicy(unittest.TestCase):
    def test_explicit_opt_in_and_authorisation_required(self):
        with self.assertRaises(SecurityViolation):
            TriComputeBridge(registration_authority=lambda s: True).register_isolated_defaults()
        b = TriComputeBridge(SecurityPolicy(require_isolated_execution=True))
        with self.assertRaises(SecurityViolation):
            b.register_backend(BackendSpec("fake", "binary", ("dot",), "native_host"),
                               lambda t: 1, lambda t, r: True)
        with self.assertRaises(SecurityViolation):
            b.register_isolated_defaults()
        with patch.object(isolated_worker, "available", return_value=False):
            with self.assertRaises(SecurityViolation):
                TriComputeBridge(SecurityPolicy(require_isolated_execution=True),
                                 registration_authority=lambda s: True).register_isolated_defaults()
        self.assertFalse(b.discover())
        with self.assertRaises(NoEligibleBackend):
            b.execute(binary())
        for bad in (True, 0, 32.5, 5 * 1024**3):
            with self.assertRaises(ValidationError):
                SecurityPolicy(worker_memory_bytes=bad)

    @unittest.skipIf(isolated_worker.available(), "actual unavailable-platform test")
    def test_actual_unsupported_platform_fails_closed(self):
        b = TriComputeBridge(SecurityPolicy(require_isolated_execution=True),
                             registration_authority=lambda s: True)
        with self.assertRaises(SecurityViolation):
            b.register_isolated_defaults()
        self.assertFalse(b.discover())
        with self.assertRaises(NoEligibleBackend):
            b.execute(binary())

    def test_policy_digest_bound_to_enforcement_mode_and_ceiling(self):
        p = SecurityPolicy()
        isolated = SecurityPolicy(require_isolated_execution=True)
        tighter = SecurityPolicy(require_isolated_execution=True, worker_memory_bytes=256*1024**2)
        self.assertNotEqual(p.digest(), isolated.digest())
        self.assertNotEqual(tighter.digest(), isolated.digest())


@unittest.skipUnless(isolated_worker.available(), "Linux resource limits required")
class TestRealBoundedWorker(unittest.TestCase):
    def test_three_domains_actual_execution_and_no_phantom_hardware(self):
        b = bridge()
        a = b.execute(binary())
        self.assertEqual(a.result, -1)
        t = b.execute(ComputeTask("ternary", "ternary", "linear",
                                  {"weights": [[1, 0, -1], [1, 1, 0]],
                                   "activations": [1, -1, 0]}))
        self.assertEqual(t.result, [1, 0])
        q = b.execute(ComputeTask("quantum", "quantum", "run", {
            "program": {"n_qubits": 2, "gates": [{"name": "x", "targets": [0]}]},
            "shots": 10, "seed": 7}))
        self.assertEqual(q.result["counts"], {"01": 10})
        self.assertEqual(q.scope, "simulated")
        for result in (a, t, q):
            self.assertTrue(result.validated)
            self.assertEqual(dict(result.metadata)["execution_mode"], "bounded_linux_subprocess")
            self.assertEqual(dict(result.metadata)["worker_memory_bytes"], 512*1024**2)
        report = b.capability_report()
        self.assertFalse(any(report["hardware_claims"].values()))
        self.assertTrue(all(r["execution_mode"] == "bounded_linux_subprocess"
                            for entries in report["domains"].values() for r in entries))
        self.assertEqual(b.tasks_submitted, 3)
        self.assertEqual(b.execute(binary()).provenance_digest, a.provenance_digest)
        self.assertEqual(b.tasks_submitted, 3)

    def test_real_deadline_kills_and_reaps_worker_and_charges_once(self):
        b = bridge(task_timeout_s=0.06)
        launched = []
        real_popen = isolated_worker.subprocess.Popen
        def record(*args, **kw):
            proc = real_popen(*args, **kw)
            launched.append(proc)
            return proc
        task = ComputeTask("timeout", "quantum", "run", {
            "program": {"n_qubits": 10, "gates": [{"name": "h", "targets": [0]}] * 100},
            "shots": 0})
        with patch.object(isolated_worker.subprocess, "Popen", side_effect=record):
            with self.assertRaisesRegex(ExecutionFailed, "timed out"):
                b.execute(task)
        self.assertEqual(len(launched), 1)
        self.assertEqual(launched[0].returncode, -signal.SIGKILL)
        self.assertEqual(b.budget_report()["in_flight_tasks"], 0)
        self.assertEqual(b.tasks_submitted, 1)
        self.assertEqual(len(b.history), 0)

    def test_real_external_cancellation_reaps_worker(self):
        b = bridge()
        cancel = threading.Event()
        launched = []
        real_popen = isolated_worker.subprocess.Popen
        def start_then_cancel(*args, **kw):
            proc = real_popen(*args, **kw)
            launched.append(proc)
            cancel.set()
            return proc
        with patch.object(isolated_worker.subprocess, "Popen", side_effect=start_then_cancel):
            with self.assertRaisesRegex(ExecutionFailed, "cancelled"):
                b.execute(binary("cancel"), cancel_event=cancel)
        self.assertEqual(len(launched), 1)
        self.assertIsNotNone(launched[0].poll())
        self.assertEqual(b.tasks_submitted, 1)
        self.assertEqual(len(b.history), 0)

    def test_memory_ceiling_and_result_ceiling_real_workers(self):
        b = bridge(task_timeout_s=10)
        # A tiny valid circuit, but the sampling array would need >512 MiB.
        # The ceiling is installed before any NumPy or kernel code imports.
        q = ComputeTask("memory", "quantum", "run", {
            "program": {"n_qubits": 2, "gates": []}, "shots": 200_000_000,
            "seed": 7})
        with self.assertRaises(ResourceLimit):
            b.execute(q)
        self.assertEqual(b.tasks_submitted, 1)
        self.assertEqual(b.history, ())
        tiny = bridge(max_result_bytes=5)
        with self.assertRaises(ResourceLimit):
            tiny.execute(ComputeTask("result", "binary", "linear",
                                     {"weights": [[1], [1], [1]], "activations": [1]}))
        self.assertEqual(tiny.tasks_submitted, 1)
        self.assertEqual(tiny.history, ())

    def test_durable_state_policy_and_outbox_preserved(self):
        with tempfile.TemporaryDirectory() as root:
            path = os.path.join(root, "state.json")
            policy = SecurityPolicy(require_isolated_execution=True)
            events = []
            b = TriComputeBridge(policy, state_path=path, ledger_sink=events.append,
                                 registration_authority=lambda s: True)
            b.register_isolated_defaults()
            r = b.execute(binary())
            b2 = TriComputeBridge(policy, state_path=path)
            self.assertEqual(b2.execute(binary()).provenance_digest, r.provenance_digest)
            self.assertEqual(len(events), 1)
            with self.assertRaises(SecurityViolation):
                TriComputeBridge(SecurityPolicy(), state_path=path)

    def test_rejects_unsupported_reference_scope_and_worker_digest_change(self):
        b = bridge()
        with self.assertRaises(ExecutionFailed):
            b.execute(ComputeTask("too-large-reference", "quantum", "run", {
                "program": {"n_qubits": 11, "gates": []}}))
        with patch.object(isolated_worker, "implementation_digest", return_value="sha256:changed"):
            with self.assertRaisesRegex(ExecutionFailed, "implementation changed"):
                b.execute(binary("tamper"))
        with self.assertRaises(ExecutionFailed):
            b.execute(ComputeTask("unseeded", "quantum", "run", {
                "program": {"n_qubits": 2, "gates": []}, "shots": 1, "seed": None}))
        self.assertEqual(len(b.history), 0)


if __name__ == "__main__":
    unittest.main()

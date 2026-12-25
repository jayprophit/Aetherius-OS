"""Stage 35 residual TCB regression tests (reopened findings)."""
import dataclasses
import json
import os
import tempfile
import threading
import time
import types
import unittest

from aetherius_kernel.bridge import (
    BackendSpec, BudgetExceeded, ComputeTask, ExecutionFailed, ResourceLimit,
    SecurityPolicy, SecurityViolation, TriComputeBridge, validate_binary_operation,
    validate_quantum_operation, validate_ternary_operation,
)

ALLOW = lambda spec: True


def make_bridge(policy=None, **kwargs):
    p = policy or SecurityPolicy()
    bridge = TriComputeBridge(policy=p, registration_authority=ALLOW, **kwargs)
    bridge.register_backend(BackendSpec("binary.a", "binary", ("dot",), "native_host", cost_units=1.0),
                            lambda t: 1, lambda t, r: True)
    return bridge


class TestBridgeResidual(unittest.TestCase):
    def test_tcb_f006_task_cannot_expand_network_permission(self):
        bridge = TriComputeBridge(policy=SecurityPolicy(allow_network=False), registration_authority=ALLOW)
        bridge.register_backend(BackendSpec("net.a", "binary", ("dot",), "native_host", requires_network=True),
                                lambda t: 1, lambda t, r: True)
        with self.assertRaises(Exception):
            bridge.select_backend(ComputeTask("n1", "binary", "dot", {}, {"allow_network": True}))
        with self.assertRaises(Exception):
            bridge.select_backend(ComputeTask("n2", "binary", "dot", {}, {"allow_network": "yes"}))
        # policy allow + task false narrows
        allowed_bridge = TriComputeBridge(policy=SecurityPolicy(allow_network=True), registration_authority=ALLOW)
        allowed_bridge.register_backend(BackendSpec("net.b", "binary", ("dot",), "native_host", requires_network=True),
                                        lambda t: 1, lambda t, r: True)
        with self.assertRaises(Exception):
            allowed_bridge.select_backend(ComputeTask("n3", "binary", "dot", {}, {"allow_network": False}))
        self.assertEqual(allowed_bridge.select_backend(ComputeTask("n4", "binary", "dot", {}))[0].backend_id, "net.b")

    def test_tcb_f001_policy_immutable(self):
        policy = SecurityPolicy()
        with self.assertRaises((AttributeError, dataclasses.FrozenInstanceError, TypeError)):
            policy.max_tasks = 1
        self.assertFalse(validate_binary_operation(ComputeTask("x", "binary", "linear", {"weights": [[1, 0]], "activations": [1, 0]}), [0.0]))

    def test_tcb_f008_quantum_state_correctness_and_f009_no_fraction_coercion(self):
        program = {"n_qubits": 1, "gates": [{"name": "x", "targets": (0,), "params": ()}]}
        task = ComputeTask("q", "quantum", "run", {"program": program, "shots": 0})
        good = types.SimpleNamespace(n_qubits=1, shots=0, statevector=[0j, 1 + 0j], counts={})
        wrong_same_norm = types.SimpleNamespace(n_qubits=1, shots=0, statevector=[1 + 0j, 0j], counts={})
        self.assertTrue(validate_quantum_operation(task, good))
        self.assertFalse(validate_quantum_operation(task, wrong_same_norm))
        task_shots = ComputeTask("qs", "quantum", "run", {"program": program, "shots": 5})
        good_counts = types.SimpleNamespace(n_qubits=1, shots=5, counts={"1": 5}, statevector=None)
        bad_counts = types.SimpleNamespace(n_qubits=1, shots=5, counts={"0": 5}, statevector=None)
        self.assertTrue(validate_quantum_operation(task_shots, good_counts))
        self.assertFalse(validate_quantum_operation(task_shots, bad_counts))
        t_linear = ComputeTask("tl", "ternary", "linear", {"weights": [[1, -1]], "activations": [1, 1]})
        self.assertTrue(validate_ternary_operation(t_linear, [0]))
        self.assertFalse(validate_ternary_operation(t_linear, [0.0]))
        type_task = ComputeTask("ti", "ternary", "linear", {"weights": [[1, -1]], "activations": [1, 1]})
        self.assertFalse(validate_ternary_operation(type_task, [False]))

    def test_tcb_f010_f011_nested_dataclass_and_restored_result_immutable(self):
        @dataclasses.dataclass
        class Inner:
            values: list
        task = ComputeTask("nested", "binary", "dot", {"inner": Inner([1, 2])})
        self.assertIsInstance(task.payload["inner"], dict)
        with self.assertRaises(TypeError):
            task.payload["inner"]["values"].append(3)
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b = make_bridge(state_path=sp)
            b.execute(ComputeTask("r1", "binary", "dot", {"a": 1}))
            reopened = TriComputeBridge(policy=SecurityPolicy(), state_path=sp)
            receipt = reopened.history[0]
            with self.assertRaises(TypeError):
                receipt.result["x"] = 1

    def test_tcb_f002_f003_ledger_failure_no_double_settlement_and_outbox_retry(self):
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            calls = []
            def flaky(ev):
                calls.append(ev)
                raise RuntimeError("ledger down")
            bridge = make_bridge(state_path=sp, ledger_sink=flaky)
            r = bridge.execute(ComputeTask("l1", "binary", "dot", {}))
            self.assertEqual(bridge.tasks_submitted, 1)
            self.assertEqual(bridge.cost_spent, 1.0)
            self.assertGreaterEqual(len(bridge.budget_report()) , 1)
            self.assertEqual(bridge.budget_report()["tasks_remaining"], bridge.policy.max_tasks - 1)
            # outbox retained and delivered on next execute when sink recovers
            delivered = []
            bridge.ledger_sink = delivered.append
            bridge.execute(ComputeTask("l2", "binary", "dot", {}))
            self.assertGreaterEqual(len(delivered), 2)
            self.assertEqual(bridge.tasks_submitted, 2)

    def test_tcb_f021_inflight_crash_recovery_and_multi_instance_budget(self):
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b = make_bridge(state_path=sp)
            with b._state_tx():
                b._inflight["crashed"] = {"task_id": "crashed", "signature": "sig", "backend_id": "binary.a", "cost_units": 1.0, "scope": "native_host"}
                b.tasks_submitted = 0; b.cost_spent = 0.0
                b._save_locked()
            reopened = TriComputeBridge(policy=SecurityPolicy(), state_path=sp)
            self.assertEqual(reopened.tasks_submitted, 1)
            self.assertEqual(reopened.cost_spent, 1.0)
            self.assertEqual(reopened.budget_report()["in_flight_tasks"], 0)
            # two instances share counters through transactional state
            b2 = make_bridge(state_path=sp)
            b2.execute(ComputeTask("shared-1", "binary", "dot", {}))
            b3 = make_bridge(state_path=sp)
            b3.execute(ComputeTask("shared-2", "binary", "dot", {}))
            reopened2 = TriComputeBridge(policy=SecurityPolicy(), state_path=sp)
            self.assertEqual(reopened2.tasks_submitted, 3)
            self.assertEqual(reopened2.cost_spent, 3.0)
            self.assertEqual(len(reopened2.history), 2)

    def test_tcb_f014_failed_replay_consistent_after_restart(self):
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b = make_bridge(state_path=sp)
            b.register_backend(BackendSpec("binary.fail", "binary", ("boom",), "native_host"),
                               lambda t: (_ for _ in ()).throw(RuntimeError("no")), lambda t, r: True)
            with self.assertRaises(ExecutionFailed):
                b.execute(ComputeTask("fail1", "binary", "boom", {}))
            reopened = make_bridge(state_path=sp)
            reopened.register_backend(BackendSpec("binary.fail", "binary", ("boom",), "native_host"),
                                      lambda t: (_ for _ in ()).throw(RuntimeError("no")), lambda t, r: True)
            with self.assertRaises(ExecutionFailed):
                reopened.execute(ComputeTask("fail1", "binary", "boom", {}))
            self.assertEqual(reopened.tasks_submitted, 2)

    def test_tcb_f013_dependency_provenance_and_f024_history_reservation(self):
        b1 = TriComputeBridge(policy=SecurityPolicy(), registration_authority=ALLOW)
        b2 = TriComputeBridge(policy=SecurityPolicy(), registration_authority=ALLOW)
        b1.register_backend(BackendSpec("b", "binary", ("dot",), "native_host", version="1"), lambda t: 1, lambda t, r: True)
        b2.register_backend(BackendSpec("b", "binary", ("dot",), "native_host", version="2"), lambda t: 1, lambda t, r: True)
        r1 = b1.execute(ComputeTask("p1", "binary", "dot", {}))
        r2 = b2.execute(ComputeTask("p1", "binary", "dot", {}))
        self.assertNotEqual(r1.provenance_digest, r2.provenance_digest)
        self.assertNotEqual(r1.backend_executable_digest, r2.backend_executable_digest)
        con = make_bridge(policy=SecurityPolicy(max_history=1))
        con.register_backend(BackendSpec("binary.slow", "binary", ("slow",), "native_host"), lambda t: (time.sleep(0.05) or 1), lambda t, r: True)
        out = []
        barrier = threading.Barrier(2)
        def w(i):
            barrier.wait(timeout=5)
            try:
                con.execute(ComputeTask("h%d" % i, "binary", "slow", {})); out.append("ok")
            except ResourceLimit:
                out.append("limit")
        ts = [threading.Thread(target=w, args=(i,)) for i in range(2)]
        for th in ts: th.start()
        for th in ts: th.join(timeout=5)
        self.assertEqual(sorted(out), ["limit", "ok"])


if __name__ == "__main__":
    unittest.main()

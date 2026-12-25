"""Tests for the Tri-Compute Middle Bridge v2 (Stage 34; TCB-F001..F025)."""
import threading
import time
import unittest

from aetherius_kernel.bridge import (
    BackendSpec, BudgetExceeded, ComputeTask, DuplicateTask, ExecutionFailed,
    NoEligibleBackend, ResourceLimit, SecurityPolicy, SecurityViolation,
    TriComputeBridge, ValidationError, default_backends, validate_binary_operation,
    validate_ternary_operation, validate_quantum_operation,
)

ALLOW = lambda spec: True


def make_bridge(**policy_kwargs):
    bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(**policy_kwargs))
    def register(spec, executor, validator=None):
        bridge.register_backend(spec, executor, validator or (lambda t, r: r is not None))
    register(BackendSpec("binary.fake", "binary", ("dot", "sum"), "native_host", cost_units=1.0, version="1"),
             lambda t: sum(x * y for x, y in zip(t.payload["weights"], t.payload["activations"])))
    register(BackendSpec("ternary.sim", "ternary", ("dot", "sum"), "simulated", cost_units=1.0),
             lambda t: sum(x * y for x, y in zip(t.payload["weights"], t.payload["activations"])))
    register(BackendSpec("quantum.sim", "quantum", ("run",), "simulated", cost_units=2.0),
             lambda t: {"counts": dict(t.payload.get("counts", {"00": 1})), "shots": 1},
             lambda t, r: isinstance(r, dict) and isinstance(r.get("counts"), dict))
    return bridge


class TestTriComputeBridgeV2(unittest.TestCase):
    # TCB-F001 policy validation
    def test_policy_schema_validation(self):
        for bad in ({"max_tasks": 0}, {"max_tasks": True}, {"max_cost_units": float("nan")},
                    {"max_cost_units": -1}, {"max_history": 0}, {"task_timeout_s": 0},
                    {"allow_network": "yes"}, {"denied_backends": ["x"]}, {"max_payload_bytes": 0}):
            with self.assertRaises(ValidationError, msg=str(bad)):
                SecurityPolicy(**bad)

    # TCB-F004/F005 runtime registration authority and hardware verification
    def test_authenticated_registration_and_hardware_evidence(self):
        no_auth = TriComputeBridge(policy=SecurityPolicy())
        with self.assertRaises(SecurityViolation):
            no_auth.register_backend(BackendSpec("x.binary", "binary", ("dot",), "native_host"), lambda t: 0, lambda t, r: True)
        denied = TriComputeBridge(policy=SecurityPolicy(), registration_authority=lambda s: False)
        with self.assertRaises(SecurityViolation):
            denied.register_backend(BackendSpec("x.binary", "binary", ("dot",), "native_host"), lambda t: 0, lambda t, r: True)
        with self.assertRaises(ValidationError):
            BackendSpec("q.hw", "quantum", ("run",), "hardware", hardware_claim=True)
        spec = BackendSpec("q.hw", "quantum", ("run",), "hardware", available=True, hardware_claim=True,
                           hardware_evidence="sha256:" + "a" * 64)
        unverified_hw = TriComputeBridge(policy=SecurityPolicy(), registration_authority=ALLOW)
        with self.assertRaises(SecurityViolation):
            unverified_hw.register_backend(spec, lambda t: {"counts": {"0": 1}}, lambda t, r: True)
        bridge = TriComputeBridge(policy=SecurityPolicy(), registration_authority=ALLOW,
                                  hardware_verifier=lambda s: s.hardware_evidence == "sha256:" + "a" * 64)
        bridge.register_backend(spec, lambda t: {"counts": {"0": 1}}, lambda t, r: True)
        report = bridge.capability_report()
        self.assertTrue(report["hardware_claims"]["physical_quantum"])

    # TCB-F006/F018/F025 constraints, advisory budget awareness, no hardware preference
    def test_constraints_advisory_budget_and_suitability(self):
        bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_cost_units=3.0),
                                  hardware_verifier=lambda s: True)
        bridge.register_backend(
            BackendSpec("ternary.expensive", "ternary", ("sum",), "simulated", cost_units=2.0),
            lambda t: sum(t.payload["weights"]), lambda t, r: True)
        bridge.register_backend(
            BackendSpec("ternary.hw", "ternary", ("sum",), "hardware", cost_units=100.0,
                        hardware_claim=True, hardware_evidence="sha256:" + "b" * 64),
            lambda t: sum(t.payload["weights"]), lambda t, r: True)
        t = ComputeTask("c1", "ternary", "sum", {"weights": [1, -1]})
        spec, used, rejected = bridge.select_backend(t, advisory_recommendation="ternary.hw")
        self.assertFalse(used)  # expensive hardware unaffordable -> rejected
        self.assertIsNotNone(rejected)
        self.assertEqual(spec.backend_id, "ternary.expensive")
        # explicit constraint honoured
        constrained = ComputeTask("c2", "ternary", "sum", {"weights": [1, -1]}, {"backend_id": "ternary.expensive"})
        self.assertEqual(bridge.select_backend(constrained)[0].backend_id, "ternary.expensive")
        impossible = ComputeTask("c3", "ternary", "sum", {"weights": [1, -1]}, {"backend_id": "nonexistent.backend"})
        with self.assertRaises(NoEligibleBackend):
            bridge.select_backend(impossible)
        # state constraint required_scope
        with self.assertRaises(NoEligibleBackend):
            bridge.select_backend(ComputeTask("c4", "ternary", "sum", {"weights": [1]}, {"required_scope": "emulated"}))

    # TCB-F002 atomic budget under concurrency
    def test_atomic_budget_reservation_under_concurrency(self):
        bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=1, max_cost_units=1.0))
        def slow(t):
            time.sleep(0.05); return 1
        bridge.register_backend(BackendSpec("binary.slow", "binary", ("dot",), "native_host"), slow,
                                lambda t, r: True)
        outcomes = []
        barrier = threading.Barrier(2)
        def worker(i):
            barrier.wait(timeout=5)
            try:
                bridge.execute(ComputeTask("conc-%d" % i, "binary", "dot", {}))
                outcomes.append("ok")
            except BudgetExceeded:
                outcomes.append("budget")
        threads = [threading.Thread(target=worker, args=(i,)) for i in range(2)]
        for th in threads: th.start()
        for th in threads: th.join(timeout=5)
        self.assertEqual(sorted(outcomes), ["budget", "ok"])
        self.assertEqual(bridge.tasks_submitted, 1)

    # TCB-F003/F016 failure charged and sanitised
    def test_failed_execution_charged_and_sanitised(self):
        bridge = make_bridge(max_tasks=2, max_cost_units=5.0)
        def explode(t):
            raise RuntimeError("SECRET-TOKEN-ABC123 inside backend")
        bridge.register_backend(BackendSpec("binary.explode", "binary", ("boom",), "native_host"), explode,
                                lambda t, r: True)
        with self.assertRaises(ExecutionFailed) as ctx:
            bridge.execute(ComputeTask("f1", "binary", "boom", {}))
        self.assertNotIn("SECRET-TOKEN-ABC123", str(ctx.exception))
        self.assertEqual(bridge.tasks_submitted, 1)
        self.assertEqual(bridge.cost_spent, 1.0)
        self.assertEqual(bridge.budget_report()["tasks_remaining"], 1)
        # failure did not poison task id (retry attempt allowed, charged again)
        with self.assertRaises(ExecutionFailed):
            bridge.execute(ComputeTask("f1", "binary", "boom", {}))
        self.assertEqual(bridge.tasks_submitted, 2)

    # TCB-F007/F008/F009/F023 mandatory strict validators and oracle checks
    def test_mandatory_validators_and_strict_oracles(self):
        bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy())
        with self.assertRaises(ValidationError):
            bridge.register_backend(BackendSpec("b", "binary", ("dot",), "native_host"), lambda t: 0, None)
        self.assertTrue(validate_binary_operation(ComputeTask("b1", "binary", "dot", {"weights": [1, 0], "activations": [1, 1]}), 0))
        self.assertFalse(validate_binary_operation(ComputeTask("b2", "binary", "dot", {"weights": [1, 2], "activations": [1, 1]}), 1))
        self.assertFalse(validate_binary_operation(ComputeTask("b3", "binary", "linear", {"weights": [[1, 0]], "activations": [1, 0]}), []))
        self.assertTrue(validate_ternary_operation(ComputeTask("t1", "ternary", "dot", {"weights": [1, -1, 0], "activations": [1, 1, 1]}), 0))
        self.assertFalse(validate_ternary_operation(ComputeTask("t2", "ternary", "dot", {"weights": [2], "activations": [1]}), 2))
        self.assertFalse(validate_ternary_operation(ComputeTask("t3", "ternary", "dot", {"weights": [1, -1], "activations": [1]}), 0))
        # quantum validator rejects missing program / malformed counts
        self.assertFalse(validate_quantum_operation(ComputeTask("q1", "quantum", "run", {"shots": 1}), object()))

    # TCB-F010/F011/F012/F013 immutability and canonical provenance binding
    def test_immutability_and_provenance_binding(self):
        task = ComputeTask("i1", "binary", "dot", {"weights": [1, 0], "activations": [1, 1]})
        with self.assertRaises(TypeError):
            task.payload["weights"] = [1]
        with self.assertRaises(TypeError):
            task.constraints["backend_id"] = "x"
        def fixed_exec(t):
            return 1
        def fixed_val(t, r):
            return True
        b1 = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=5))
        b2 = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=5))
        for b in (b1, b2):
            b.register_backend(BackendSpec("binary.fixed", "binary", ("dot",), "native_host", version="7.1"),
                               fixed_exec, fixed_val)
        r1 = b1.execute(task)
        r2 = b2.execute(ComputeTask("i1", "binary", "dot", {"weights": [1, 0], "activations": [1, 1]}))
        self.assertEqual(r1.provenance_digest, r2.provenance_digest)
        self.assertEqual(r1.backend_version, "7.1")
        self.assertEqual(r1.policy_digest, b1.policy.digest())
        self.assertTrue(r1.backend_executable_digest.startswith("sha256:"))
        with self.assertRaises((AttributeError, TypeError)):
            r1.result = 99
        with self.assertRaises((AttributeError, TypeError)):
            b1.history.append(r1)
        with self.assertRaises(ValidationError):
            ComputeTask("bad", "binary", "dot", {"x": object()})

    # TCB-F014 idempotency
    def test_idempotent_replay_and_duplicate_detection(self):
        bridge = make_bridge(max_tasks=5)
        t = ComputeTask("idem-1", "binary", "dot", {"weights": [1, 0], "activations": [1, 1]})
        r1 = bridge.execute(t)
        r2 = bridge.execute(ComputeTask("idem-1", "binary", "dot", {"weights": [1, 0], "activations": [1, 1]}))
        self.assertEqual(r1.provenance_digest, r2.provenance_digest)
        self.assertEqual(bridge.tasks_submitted, 1)
        with self.assertRaises(DuplicateTask):
            bridge.execute(ComputeTask("idem-1", "binary", "dot", {"weights": [0, 0], "activations": [1, 1]}))

    # TCB-F015/F024 deadlines, cancellation, bounds
    def test_timeouts_cancellation_and_resource_bounds(self):
        bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(task_timeout_s=0.05, max_payload_bytes=80, max_result_bytes=40))
        bridge.register_backend(BackendSpec("binary.slow", "binary", ("dot",), "native_host"),
                                lambda t: (time.sleep(0.3) or 1), lambda t, r: True)
        with self.assertRaises(ExecutionFailed) as ctx:
            bridge.execute(ComputeTask("slow", "binary", "dot", {}))
        self.assertIn("timed out", str(ctx.exception))
        with self.assertRaises(ResourceLimit):
            bridge.execute(ComputeTask("big", "binary", "dot", {"blob": "x" * 200}))
        bridge2 = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_result_bytes=10))
        bridge2.register_backend(BackendSpec("binary.big", "binary", ("dot",), "native_host"),
                                 lambda t: {"data": "y" * 50}, lambda t, r: True)
        with self.assertRaises(ResourceLimit):
            bridge2.execute(ComputeTask("rbig", "binary", "dot", {}))
        bridge3 = make_bridge()
        ev = threading.Event(); ev.set()
        with self.assertRaises(ExecutionFailed):
            bridge3.execute(ComputeTask("cancel", "binary", "dot", {"weights": [1], "activations": [1]}), cancel_event=ev)

    # TCB-F020/F021/F022 health probes, durable state, ledger hook
    def test_health_probe_durable_state_and_ledger(self):
        import tempfile, os
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "bridge-state.json")
            events = []
            bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=5, max_cost_units=5.0), state_path=sp, ledger_sink=events.append)
            healthy = {"v": True}
            bridge.register_backend(BackendSpec("binary.probed", "binary", ("dot",), "native_host"),
                                    lambda t: 1, lambda t, r: True, health_probe=lambda: healthy["v"])
            r = bridge.execute(ComputeTask("hp1", "binary", "dot", {}))
            healthy["v"] = False
            with self.assertRaises(NoEligibleBackend):
                bridge.execute(ComputeTask("hp2", "binary", "dot", {}))
            self.assertEqual(len(events), 1)
            self.assertEqual(events[0]["event"], "executed")
            reopened = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=5, max_cost_units=5.0), state_path=sp)
            self.assertEqual(reopened.tasks_submitted, 1)
            self.assertEqual(reopened.cost_spent, 1.0)
            self.assertEqual(len(reopened.history), 1)
            # durable idempotent replay needs registered backend? duplicate seen check occurs after payload validation only
            self.assertIn("hp1", reopened._seen)
            # policy mismatch refuses state
            with self.assertRaises(SecurityViolation):
                TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=6, max_cost_units=5.0), state_path=sp)

    # default backend integration (requires numpy in CI)
    def test_default_kernels_integration(self):
        try:
            import numpy  # noqa: F401
            from aetherius_kernel.quantum import QuantumProgram
        except Exception:
            self.skipTest("numpy not installed on this worker")
        bridge = TriComputeBridge(registration_authority=ALLOW, policy=SecurityPolicy(max_tasks=10, max_cost_units=20.0))
        for spec, executor, validator in default_backends():
            bridge.register_backend(spec, executor, validator)
        rb = bridge.execute(ComputeTask("i1", "binary", "dot", {"weights": [1, 0, 1], "activations": [1, 1, 0]}))
        self.assertEqual(rb.result, -1)
        self.assertEqual(rb.scope, "native_host")
        rt = bridge.execute(ComputeTask("i2", "ternary", "dot", {"weights": [1, 0, -1], "activations": [1, -1, 0]}))
        self.assertEqual(rt.result, 1)
        self.assertEqual(rt.scope, "simulated")
        prog = QuantumProgram(2).h(0).cnot(0, 1)
        rq = bridge.execute(ComputeTask("i3", "quantum", "run", {"program": prog, "shots": 50, "seed": 7}))
        self.assertEqual(rq.scope, "simulated")
        self.assertEqual(sum(rq.result["counts"].values()), 50)
        # missing program is rejected, not silently replaced with Bell (TCB-F019)
        with self.assertRaises(ExecutionFailed):
            bridge.execute(ComputeTask("i4", "quantum", "run", {"shots": 10}))
        report = bridge.capability_report()
        self.assertFalse(report["hardware_claims"]["physical_ternary"])
        self.assertFalse(report["hardware_claims"]["physical_quantum"])


if __name__ == "__main__":
    unittest.main()

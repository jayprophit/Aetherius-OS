"""Tests for the Tri-Compute Middle Bridge (Stage 33)."""
import unittest

from aetherius_kernel.bridge import (
    BackendSpec, BudgetExceeded, ComputeTask, ExecutionFailed, NoEligibleBackend,
    SecurityPolicy, TriComputeBridge, default_backends,
)


def make_bridge(**policy_kwargs):
    bridge = TriComputeBridge(SecurityPolicy(**policy_kwargs))
    bridge.register_backend(
        BackendSpec("binary.fake", "binary", ("dot",), "native_host", cost_units=1.0),
        lambda t: sum(x * y for x, y in zip(t.payload["weights"], t.payload["activations"])),
        lambda t, r: r == sum(x * y for x, y in zip(t.payload["weights"], t.payload["activations"])),
    )
    bridge.register_backend(
        BackendSpec("ternary.sim", "ternary", ("dot",), "simulated", cost_units=1.0),
        lambda t: sum(x * y for x, y in zip(t.payload["weights"], t.payload["activations"])),
        lambda t, r: isinstance(r, int),
    )
    bridge.register_backend(
        BackendSpec("quantum.sim", "quantum", ("run",), "simulated", cost_units=2.0),
        lambda t: {"counts": dict(t.payload.get("counts", {"00": 1}))},
        lambda t, r: isinstance(r, dict) and "counts" in r,
    )
    bridge.register_backend(
        BackendSpec("quantum.qpu", "quantum", ("run",), "hardware", available=False,
                    hardware_claim=True, requires_network=True, cost_units=5.0),
        lambda t: {"counts": {"00": 1}},
        lambda t, r: True,
    )
    return bridge


class TestTriComputeBridge(unittest.TestCase):
    def test_discovery_and_domain_routing(self):
        bridge = make_bridge()
        domains = {s.domain for s in bridge.discover()}
        self.assertEqual(domains, {"binary", "ternary", "quantum"})
        r = bridge.execute(ComputeTask("t1", "binary", "dot", {"weights": [1, 0, 1], "activations": [1, 1, 0]}))
        self.assertEqual(r.result, 1)
        self.assertTrue(r.validated)
        self.assertEqual(r.scope, "native_host")
        self.assertTrue(r.provenance_digest.startswith("sha256:"))
        rep = bridge.capability_report()
        self.assertFalse(rep["hardware_claims"]["physical_quantum"])
        self.assertFalse(rep["hardware_claims"]["physical_ternary"])

    def test_policy_blocks_hardware_network_and_denied_backends(self):
        bridge = make_bridge(allow_network=False)
        with self.assertRaises(NoEligibleBackend):
            bridge.execute(ComputeTask("q1", "quantum", "run", {})) if False else None
        # hardware qpu requires network and is unavailable -> simulator selected
        r = bridge.execute(ComputeTask("q2", "quantum", "run", {}))
        self.assertEqual(r.backend_id, "quantum.sim")
        restricted = make_bridge(allowed_backends=("binary.fake",))
        with self.assertRaises(NoEligibleBackend):
            restricted.execute(ComputeTask("t2", "ternary", "dot", {"weights": [1], "activations": [-1]}))

    def test_advisory_cannot_override_policy_or_pick_ineligible_backend(self):
        bridge = make_bridge(denied_backends=("binary.fake",))
        bridge.register_backend(
            BackendSpec("binary.alt", "binary", ("dot",), "native_host"),
            lambda t: 7,
            lambda t, r: r == 7,
        )
        r = bridge.execute(ComputeTask("a1", "binary", "dot", {"weights": [1], "activations": [1]}),
                           advisory_recommendation="binary.fake")
        self.assertFalse(r.advisory_used)
        self.assertIsNotNone(r.advisory_rejected_reason)
        self.assertEqual(r.backend_id, "binary.alt")
        allowed_bridge = make_bridge()
        r2 = allowed_bridge.execute(ComputeTask("a2", "binary", "dot", {"weights": [1], "activations": [1]}),
                                    advisory_recommendation="binary.fake")
        self.assertTrue(r2.advisory_used)
        self.assertEqual(r2.backend_id, "binary.fake")

    def test_budget_and_validation_fail_closed(self):
        bridge = make_bridge(max_tasks=1, max_cost_units=1.0)
        bridge.execute(ComputeTask("b1", "binary", "dot", {"weights": [1], "activations": [1]}))
        with self.assertRaises(BudgetExceeded):
            bridge.execute(ComputeTask("b2", "binary", "dot", {"weights": [1], "activations": [1]}))
        cost_bridge = make_bridge(max_cost_units=1.5)
        with self.assertRaises(BudgetExceeded):
            cost_bridge.execute(ComputeTask("q1", "quantum", "run", {}))
        bad = make_bridge()
        bad.register_backend(
            BackendSpec("bad.validator", "ternary", ("badop",), "simulated"),
            lambda t: 999,
            lambda t, r: False,
        )
        with self.assertRaises(ExecutionFailed):
            bad.execute(ComputeTask("bad", "ternary", "badop", {}))
        self.assertEqual(bad.tasks_submitted, 0)

    def test_default_kernels_integration(self):
        try:
            import numpy  # noqa: F401
        except Exception:
            self.skipTest("numpy not installed on this worker")
        bridge = TriComputeBridge()
        for spec, executor, validator in default_backends():
            bridge.register_backend(spec, executor, validator)
        rb = bridge.execute(ComputeTask("i1", "binary", "dot", {"weights": [1, 0, 1], "activations": [1, 1, 0]}))
        self.assertEqual(rb.result, -1)
        rt = bridge.execute(ComputeTask("i2", "ternary", "dot", {"weights": [1, 0, -1], "activations": [1, -1, 0]}))
        self.assertEqual(rt.result, 1)
        self.assertEqual(rt.scope, "simulated")
        rq = bridge.execute(ComputeTask("i3", "quantum", "run", {"shots": 50, "seed": 7}))
        self.assertEqual(rq.scope, "simulated")


if __name__ == "__main__":
    unittest.main()

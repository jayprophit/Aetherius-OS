"""ISA v2 virtual ternary compute worker qualification tests (Aetherius OS)."""
import random
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from services.isa_v2_compute_worker import (
    TernaryIsaV2Worker, ComputeError, DOMAIN_TERNARY, OP_DOT, OP_LINEAR,
    FLAG_DETERMINISTIC, FLAG_PACKED, FLAG_SIMULATED,
    STATE_QUEUED, STATE_RUNNING, STATE_COMPLETED, STATE_CANCELLED,
    pack_ternary, ternary_dot, ternary_linear,
)


def req(task_id=1, owner_id=7, operation=OP_DOT, payload=None, **over):
    base = {"size": 64, "abi_version": 1, "task_id": task_id, "owner_id": owner_id,
            "domain": DOMAIN_TERNARY, "operation": operation, "payload_length": 128,
            "timeout_ms": 1000, "cost_units": 1,
            "flags": FLAG_DETERMINISTIC | FLAG_PACKED | FLAG_SIMULATED,
            "result_capacity": 1024, "payload": payload}
    base.update(over)
    return base


class IsaV2WorkerTests(unittest.TestCase):
    def setUp(self):
        self.w = TernaryIsaV2Worker()

    def test_backend_discovery_is_explicitly_simulated(self):
        d = self.w.discover()[0]
        self.assertEqual(d["domain"], DOMAIN_TERNARY)
        self.assertEqual(d["physicality"], "SIMULATED_SOFTWARE")
        self.assertFalse(d["physical_hardware"])
        self.assertEqual(d["operations_mask"], OP_DOT | OP_LINEAR)
        self.assertEqual(d["abi_version"], 1)

    def test_ternary_dot_linear_correctness_fuzz(self):
        rng = random.Random(71)
        for K in (1, 7, 63, 64, 65, 127, 512):
            for _ in range(10):
                w = [rng.choice([-1, 0, 1]) for _ in range(K)]
                a = [rng.choice([-1, 0, 1]) for _ in range(K)]
                self.assertEqual(ternary_dot(w, a), sum(x * y for x, y in zip(w, a)))
                got = self.w.compute_payload(req(operation=OP_DOT, payload={"weight": w, "activation": a}))[0]["value"]
                self.assertEqual(got, sum(x * y for x, y in zip(w, a)))
        matrix = [[1, -1, 0, 1], [0, 1, 1, -1]]
        vec = [1, 0, -1, 1]
        self.assertEqual(ternary_linear(matrix, vec), [sum(x * y for x, y in zip(r, vec)) for r in matrix])
        with self.assertRaises(ComputeError):
            ternary_dot([2], [1])
        with self.assertRaises(ComputeError):
            ternary_dot([1], [1, 0])

    def test_lifecycle_queued_running_complete_fence_and_duplicate(self):
        c0 = self.w.submit(req(task_id=10, payload={"weight": [1, -1], "activation": [1, 1]}))
        self.assertEqual(c0["state"], STATE_QUEUED)
        self.assertTrue(c0["fence_token"] & 0xA37E000000000000)
        self.assertEqual(self.w.next_task(), 10)
        self.assertEqual(self.w.poll(10)["state"], STATE_RUNNING)
        with self.assertRaises(ComputeError) as cm:
            self.w.complete(10, 1234, STATE_COMPLETED, result_length=1)
        self.assertEqual(cm.exception.code, "EDENIED")
        comp = self.w.complete(10, c0["fence_token"], STATE_COMPLETED, result_length=1)
        self.assertEqual(comp["state"], STATE_COMPLETED)
        with self.assertRaises(ComputeError) as cm2:
            self.w.submit(req(task_id=10))
        self.assertEqual(cm2.exception.code, "EBUSY")
        with self.assertRaises(ComputeError) as cm3:
            self.w.cancel(10, c0["fence_token"])
        self.assertEqual(cm3.exception.code, "EBUSY")

    def test_execute_dot_and_linear_results_and_scope(self):
        out = self.w.execute(req(task_id=20, operation=OP_DOT, payload={"weight": [1, 0, -1], "activation": [1, -1, -1]}))
        self.assertEqual(out["result"]["value"], 2)
        self.assertEqual(out["completion"]["state"], STATE_COMPLETED)
        self.assertEqual(out["scope"], "SIMULATED_SOFTWARE")
        self.assertFalse(out["physical_hardware"])
        out2 = self.w.execute(req(task_id=21, operation=OP_LINEAR, payload={"matrix": [[1, -1], [0, 1]], "vector": [1, 1]}))
        self.assertEqual(out2["result"]["values"], [0, 1])
        self.assertEqual(out2["result"]["execution_kind"], "software_emulation")

    def test_validation_bounds_cancel_recover(self):
        for bad in [req(domain=1), req(operation=4), req(task_id=0), req(owner_id=0),
                    req(payload_length=65537), req(result_capacity=65537), req(timeout_ms=0),
                    req(timeout_ms=3600001), req(cost_units=0), req(cost_units=1000001),
                    req(flags=0x800), req(abi_version=2)]:
            with self.assertRaises(ComputeError):
                self.w.submit(bad)
        c = self.w.submit(req(task_id=30))
        self.assertEqual(self.w.cancel(30, c["fence_token"])["state"], STATE_CANCELLED)
        self.w.submit(req(task_id=31))
        self.assertEqual(self.w.next_task(), 31)
        self.assertEqual(self.w.recover(owner_filter=7), 1)
        self.assertEqual(self.w.poll(31)["state"], 3)
        bad_exec = self.w.execute(req(task_id=32, operation=OP_DOT, payload={"weight": [2], "activation": [1]}))
        self.assertEqual(bad_exec["completion"]["state"], 3)
        self.assertEqual(bad_exec["completion"]["error_code"], -22)


if __name__ == "__main__":
    unittest.main()

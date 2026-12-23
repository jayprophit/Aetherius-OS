import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.resource_fabric import UnifiedResourceFabric, TaskRequest, FabricError


def fabric():
    f = UnifiedResourceFabric({"compute": 8, "memory_mb": 4096, "storage_gb": 100, "energy_wh": 50, "time_min": 240, "budget_practice": 100})
    f.grant_agent("genesis", ["reason", "research"], ["compute.use", "owner"])
    return f


class ResourceFabricTests(unittest.TestCase):
    def test_allocate_and_release_restores_pool(self):
        f = fabric()
        t = f.submit(TaskRequest("t1", "research", {"compute": 2, "memory_mb": 1024, "energy_wh": 5, "time_min": 10, "budget_practice": 20}, ["reason"]))
        f.schedule()
        self.assertEqual(t.status, "allocated")
        self.assertAlmostEqual(f.pool["compute"], 6)
        self.assertAlmostEqual(f.pool["budget_practice"], 80)
        f.complete("t1")
        self.assertAlmostEqual(f.pool["compute"], 8)
        self.assertEqual(t.status, "completed")
        self.assertEqual(f.accounting()["allocated_tasks"], 0)

    def test_blocked_when_resources_insufficient(self):
        f = fabric()
        t = f.submit(TaskRequest("t1", "huge", {"compute": 99}, []))
        f.schedule()
        self.assertEqual(t.status, "blocked_resources")
        self.assertAlmostEqual(f.pool["compute"], 8)

    def test_capability_and_permission_gates(self):
        f = fabric()
        f.grant_agent("limited", ["read"], [])
        t1 = f.submit(TaskRequest("t1", "need-reason", {"compute": 1}, ["reason"], agent_id="limited"))
        t2 = f.submit(TaskRequest("t2", "need-perm", {"compute": 1}, [], agent_id="limited"))
        f.schedule()
        self.assertEqual(t1.status, "denied_capability")
        self.assertEqual(t2.status, "denied_permission")

    def test_priority_and_rollback(self):
        f = fabric()
        f.submit(TaskRequest("low", "low", {"compute": 5}, [], priority=1))
        f.submit(TaskRequest("high", "high", {"compute": 5}, [], priority=9))
        f.snapshot()
        f.schedule()
        self.assertEqual(f.tasks["high"].status, "allocated")
        self.assertEqual(f.tasks["low"].status, "blocked_resources")
        self.assertTrue(f.rollback())
        self.assertAlmostEqual(f.pool["compute"], 8)
        self.assertEqual(f.tasks["high"].status, "queued")

    def test_unknown_resource_and_duplicate_rejected(self):
        f = fabric()
        with self.assertRaises(FabricError):
            f.submit(TaskRequest("x", "x", {"magic": 1}))
        f.submit(TaskRequest("y", "y", {"compute": 1}))
        with self.assertRaises(FabricError):
            f.submit(TaskRequest("y", "dup", {"compute": 1}))
        with self.assertRaises(FabricError):
            f.complete("y")


if __name__ == "__main__":
    unittest.main()

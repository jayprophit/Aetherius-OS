"""Tests for virtual HAL and Genesis Virtual Cloud control plane."""
import shutil
import tempfile
import unittest

from aetherius_kernel.virtual_cloud import (
    ExecutionCell, ProcessCell, VirtualCloud, VirtualCloudError, VirtualHAL, capabilities,
)


class TestVirtualHALAndCloud(unittest.TestCase):
    def test_virtual_hal_devices_quota_leases_fencing_and_snapshot(self):
        hal = VirtualHAL("test-machine")
        devices = hal.create_default_machine(cpu=2, ram_mb=1024, bit_accel_units=2)
        self.assertEqual(set(devices), {"vCPU", "vGPU", "vNPU", "vRAM", "vStorage", "vNetwork", "vBitAccel", "vQuantum"})
        lease = hal.allocate(devices["vCPU"].device_id, 2, owner="worker-1", ttl_s=0.05)
        self.assertEqual(hal.devices[devices["vCPU"].device_id].available(), 0)
        with self.assertRaises(VirtualCloudError):
            hal.allocate(devices["vCPU"].device_id, 1, owner="worker-2")
        snap = hal.snapshot()
        restored = VirtualHAL.restore(snap)
        self.assertEqual(restored.devices[devices["vCPU"].device_id].used, 2)
        self.assertEqual(restored.leases[lease["lease_id"]]["owner"], "worker-1")
        with self.assertRaises(VirtualCloudError):
            restored.release(lease["lease_id"], owner="worker-1", fence_token="wrong")
        self.assertTrue(restored.release(lease["lease_id"], owner="worker-1", fence_token=lease["fence_token"]))
        lease2 = restored.allocate(devices["vCPU"].device_id, 2, owner="worker-3", ttl_s=0.01)
        self.assertEqual(restored.reclaim_expired(now=lease2["expires_at"] + 1), 1)
        tampered = restored.snapshot(); tampered["machine_id"] = "evil"
        with self.assertRaises(VirtualCloudError):
            VirtualHAL.restore(tampered)

    def test_bit_accel_routing_through_vhal(self):
        hal = VirtualHAL()
        hal.add_device("vBitAccel", 2)
        self.assertEqual(hal.execute_bit_accel("binary_dot", weights=[1, -1, 1], activations=[-1, -1, 1]), 1)
        from aetherius_kernel.lowbit_accel import pack_binary
        val = hal.execute_bit_accel("ternary_dot", weights=[1, 0, -1], activations=[1, 1, -1])
        self.assertEqual(val, 2)
        with self.assertRaises(VirtualCloudError):
            hal.execute_bit_accel("unknown")

    def test_cloud_authenticated_workers_simulated_cell_offline_queue_snapshot(self):
        secret = b"0123456789abcdef0123456789abcdef"
        cloud = VirtualCloud("cloud-test", auth_secret=secret)
        cell = ExecutionCell("sim-1", kind="simulated")
        proof = VirtualCloud.worker_proof(secret, "worker-1")
        with self.assertRaises(VirtualCloudError):
            cloud.register_worker("worker-1", "bad-proof", cell=cell)
        reg = cloud.register_worker("worker-1", proof, capabilities=["simulated", "lowbit"], cell=cell)
        self.assertTrue(reg["authenticated"])
        self.assertFalse(cloud.submit(cell.cell_id, {"operation": "echo", "payload": {"x": 1}})["ok"] is False)
        cell.status = "offline"
        queued = cloud.submit(cell.cell_id, {"operation": "lowbit_dot", "weights": [1, -1, 1], "activations": [1, 1, 1]})
        self.assertTrue(queued["queued"])
        self.assertEqual(len(cloud.queue), 1)
        cell.status = "ready"
        drained = cloud.drain()
        self.assertEqual(len(drained), 1)
        self.assertTrue(drained[0]["ok"])
        self.assertEqual(drained[0]["output"], 1)
        self.assertEqual(cloud.queue, [])
        snap = cloud.snapshot()
        restored = VirtualCloud.restore(snap, auth_secret=secret, cells={cell.cell_id: cell})
        self.assertTrue(restored.workers["worker-1"]["authenticated"])
        tampered = cloud.snapshot(); tampered["cloud_id"] = "other"
        with self.assertRaises(VirtualCloudError):
            VirtualCloud.restore(tampered, auth_secret=secret, cells={})
        # lease expiry / reclaim
        lease = cloud.allocate(cell.cell_id, owner="w", ttl_s=0.01)
        self.assertEqual(cloud.reclaim_expired(now=lease["expires_at"] + 1), 1)

    def test_process_cell_real_execution_when_subprocess_available(self):
        try:
            import subprocess
            subprocess.run(["python3", "-c", "pass"], capture_output=True, timeout=5)
        except Exception:
            self.skipTest("subprocess unavailable on this worker")
        with tempfile.TemporaryDirectory() as td:
            cell = ProcessCell("proc-1", work_root=td)
            result = cell.execute({"argv": ["python3", "-c", "print(6*7)"]}, timeout_s=5)
            self.assertTrue(result["ok"])
            self.assertEqual(result["scope"], "process")
            self.assertEqual(result["stdout"].strip(), "42")
            self.assertIn("process", capabilities()["cell_kinds"])
            # timeout path returns bounded failure
            slow = cell.execute({"argv": ["python3", "-c", "import time;time.sleep(2)"]}, timeout_s=0.2)
            self.assertFalse(slow["ok"])
            self.assertEqual(slow["error"], "timeout")
            cell.close()


if __name__ == "__main__":
    unittest.main()

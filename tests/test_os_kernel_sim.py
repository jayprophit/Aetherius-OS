import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.os_kernel_sim import MicroKernelSim, KernelError


class KernelTests(unittest.TestCase):
    def test_capability_gated_syscalls(self):
        k = MicroKernelSim()
        p = k.spawn("app", ["fs.read"])
        k.fs_write(k.spawn("fs", ["fs.write"]).pid, "/a.txt", b"hi")
        self.assertEqual(k.fs_read(p.pid, "/a.txt"), b"hi")
        with self.assertRaises(KernelError):
            k.fs_write(p.pid, "/b.txt", b"no")
        with self.assertRaises(KernelError):
            k.fs_read(p.pid, "/missing")

    def test_paged_memory_limits_and_free(self):
        k = MicroKernelSim()
        p = k.spawn("mem", ["memory.alloc", "memory.free"])
        frames = k.alloc_pages(p.pid, 10)
        self.assertEqual(len(frames), 10)
        self.assertEqual(len(k.frames), 10)
        k.free_pages(p.pid, 4)
        self.assertEqual(len(k.frames), 6)
        with self.assertRaises(KernelError):
            k.alloc_pages(p.pid, 100)
        with self.assertRaises(KernelError):
            k.free_pages(p.pid, 99)

    def test_scheduler_priority_and_termination(self):
        k = MicroKernelSim()
        low = k.spawn("low", [], 1); high = k.spawn("high", ["proc.kill"], 5)
        self.assertEqual(k.schedule(1), [high.pid])
        k.terminate(low.pid)
        self.assertEqual(low.state, "terminated")
        self.assertEqual(k.schedule(1), [high.pid])

    def test_ipc_permissions_and_inbox(self):
        k = MicroKernelSim()
        sender = k.spawn("sender", ["ipc.send"])
        recv = k.spawn("receiver", ["ipc.receive"])
        k.send_ipc(sender.pid, recv.pid, "hello")
        self.assertEqual(k.recv_ipc(recv.pid), "hello")
        with self.assertRaises(KernelError):
            k.send_ipc(sender.pid, sender.pid, "no")
        with self.assertRaises(KernelError):
            k.recv_ipc(recv.pid)

    def test_checkpoint_restore_and_tamper(self):
        k = MicroKernelSim()
        p = k.spawn("svc", ["fs.write", "fs.read"])
        k.fs_write(p.pid, "/state", b"v1")
        cp = k.checkpoint()
        k.fs_write(p.pid, "/state", b"v2")
        restored = MicroKernelSim.restore(cp)
        self.assertEqual(restored.fs_read(p.pid, "/state"), b"v1")
        cp["state"]["files"]["/state"] = b"bad".hex()
        with self.assertRaises(KernelError):
            MicroKernelSim.restore(cp)


if __name__ == "__main__":
    unittest.main()

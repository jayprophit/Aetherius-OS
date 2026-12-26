"""Stage 36 residual transaction, lease, replay, outbox and cancellation regression tests."""
import json
import os
import tempfile
import threading
import time
import unittest

from aetherius_kernel.bridge import (
    BackendSpec, BridgeError, DeduplicatingLedgerSink, EventDeduplicator,
    ExecutionFailed, SecurityPolicy, TriComputeBridge, ValidationError,
    current_execution_control,
)

ALLOW = lambda spec: True


def bridge_for(policy=None, **kw):
    b = TriComputeBridge(policy=policy or SecurityPolicy(), registration_authority=ALLOW, **kw)
    return b


def add_binary(b, name="binary.a", op="dot", executor=None, cost=1.0):
    ex = executor or (lambda t: 1)
    b.register_backend(BackendSpec(name, "binary", (op,), "native_host", cost_units=cost), ex, lambda t, r: True)


class TestStage36BridgeResidual(unittest.TestCase):
    def test_active_reservation_is_not_recovered_by_second_instance(self):
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            started = threading.Event(); release = threading.Event()
            def slow(t):
                started.set(); release.wait(2); return 7
            b1 = bridge_for(state_path=sp, lease_ttl_s=30)
            add_binary(b1, op="slow", executor=slow)
            result = {}; errors = []
            def run1():
                try: result["r"] = b1.execute(__import__("aetherius_kernel.bridge", fromlist=["ComputeTask"]).ComputeTask("active-1", "binary", "slow", {}))
                except Exception as e: errors.append(e)
            th = threading.Thread(target=run1); th.start()
            self.assertTrue(started.wait(2))
            b2 = bridge_for(state_path=sp, lease_ttl_s=30)
            self.assertEqual(b2.tasks_submitted, 0)
            self.assertEqual(b2.budget_report()["in_flight_tasks"], 1)
            add_binary(b2, name="binary.b")
            from aetherius_kernel.bridge import ComputeTask
            b2.execute(ComputeTask("other-2", "binary", "dot", {}))
            self.assertIn("active-1", b2._inflight)
            release.set(); th.join(2)
            self.assertFalse(errors)
            self.assertEqual(result["r"].result, 7)
            reopened = bridge_for(state_path=sp, lease_ttl_s=30)
            self.assertEqual(reopened.tasks_submitted, 2)
            self.assertEqual(len(reopened.history), 2)
            self.assertEqual(reopened._inflight, {})

    def test_expired_lease_recovered_once_and_old_owner_fenced(self):
        from aetherius_kernel.bridge import ComputeTask
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            started = threading.Event(); release = threading.Event()
            def slow(t):
                started.set(); release.wait(2); return 1
            b1 = bridge_for(state_path=sp, lease_ttl_s=30)
            add_binary(b1, op="slow", executor=slow)
            err = []
            def run1():
                try: b1.execute(ComputeTask("fenced-1", "binary", "slow", {}))
                except Exception as e: err.append(e)
            th = threading.Thread(target=run1); th.start(); self.assertTrue(started.wait(2))
            # Force the active reservation lease to look expired while b1 is still executing.
            b2 = bridge_for(state_path=sp, lease_ttl_s=30)
            with b2._state_tx():
                b2._load_locked(recover=False)
                b2._inflight["fenced-1"]["lease_expires_at"] = time.time() - 5
                b2._save_locked()
            add_binary(b2, name="binary.b")
            b2.execute(ComputeTask("new-2", "binary", "dot", {}))
            self.assertEqual(b2.tasks_submitted, 2)
            release.set(); th.join(2)
            self.assertTrue(err and isinstance(err[0], ExecutionFailed))
            reopened = bridge_for(state_path=sp, lease_ttl_s=30)
            self.assertEqual(reopened.tasks_submitted, 2)
            self.assertEqual(len(reopened.history), 1)
            self.assertTrue(any(e.get("event") == "failed_recovered" and e.get("task_id") == "fenced-1" for e in reopened._outbox))

    def test_settlement_persistence_failure_rolls_back_in_memory_state(self):
        from aetherius_kernel.bridge import ComputeTask
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b = bridge_for(state_path=sp)
            add_binary(b)
            original = b._save_locked
            calls = {"n": 0}
            def flaky():
                calls["n"] += 1
                if calls["n"] == 2:
                    raise OSError("disk full")
                return original()
            b._save_locked = flaky
            with self.assertRaises(BridgeError):
                b.execute(ComputeTask("persist-1", "binary", "dot", {}))
            self.assertEqual(b.tasks_submitted, 0)
            self.assertEqual(b.cost_spent, 0.0)
            self.assertEqual(len(b.history), 0)
            self.assertEqual(len(b._outbox), 0)
            self.assertIn("persist-1", b._inflight)
            self.assertEqual(b.budget_report()["in_flight_tasks"], 1)
            # The durable reservation is still present and can be recovered after lease expiry.
            b._save_locked = original
            with b._state_tx():
                b._load_locked(recover=False)
                b._inflight["persist-1"]["lease_expires_at"] = time.time() - 1
                b._save_locked()
            reopened = bridge_for(state_path=sp)
            self.assertEqual(reopened.tasks_submitted, 1)
            self.assertEqual(reopened.cost_spent, 1.0)
            self.assertEqual(reopened._inflight, {})

    def test_successful_receipt_replay_after_restart_at_full_history_capacity(self):
        from aetherius_kernel.bridge import ComputeTask
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b = bridge_for(policy=SecurityPolicy(max_history=1), state_path=sp)
            add_binary(b)
            r1 = b.execute(ComputeTask("full-1", "binary", "dot", {}))
            reopened = bridge_for(policy=SecurityPolicy(max_history=1), state_path=sp)
            add_binary(reopened)
            seen_sig, seen_receipt = reopened._seen["full-1"]
            self.assertIsNotNone(seen_receipt)
            self.assertEqual(seen_receipt.provenance_digest, r1.provenance_digest)
            r2 = reopened.execute(ComputeTask("full-1", "binary", "dot", {}))
            self.assertEqual(r2.provenance_digest, r1.provenance_digest)
            self.assertEqual(reopened.tasks_submitted, 1)
            self.assertEqual(len(reopened.history), 1)

    def test_outbox_unique_ids_receiver_dedup_and_no_stale_resurrection(self):
        from aetherius_kernel.bridge import ComputeTask
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            dedup_path = os.path.join(td, "received.json")
            delivered = []
            b2 = bridge_for(state_path=sp, ledger_sink=delivered.append)  # stale local snapshot empty
            add_binary(b2)
            b1_events = []
            b1 = bridge_for(state_path=sp, ledger_sink=b1_events.append)
            add_binary(b1)
            b1.execute(ComputeTask("outbox-1", "binary", "dot", {}))
            self.assertEqual(len(b1_events), 1)
            # b2 had stale empty in-memory outbox; flush must load authoritative empty outbox, not resurrect.
            b2._flush_ledger()
            self.assertEqual(delivered, [])
            # New event has unique id and receiver-side dedup accepts it only once across restart.
            b2.execute(ComputeTask("outbox-2", "binary", "dot", {}))
            ev = delivered[-1]
            self.assertIsInstance(ev["event_id"], str) and ev["event_id"]
            d1 = EventDeduplicator(dedup_path)
            self.assertTrue(d1.accept(ev))
            self.assertFalse(d1.accept(ev))
            d2 = EventDeduplicator(dedup_path)
            self.assertFalse(d2.accept(ev))
            with self.assertRaises(ValidationError):
                d1.accept({"event": "missing-id"})

    def test_concurrent_outbox_claim_delivers_event_once(self):
        from aetherius_kernel.bridge import ComputeTask
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b = bridge_for(state_path=sp, ledger_sink=lambda ev: (_ for _ in ()).throw(RuntimeError("down")))
            add_binary(b)
            b.execute(ComputeTask("claim-1", "binary", "dot", {}))  # retained pending outbox
            calls = []
            def sink(ev):
                time.sleep(0.05); calls.append(ev["event_id"])
            b1 = bridge_for(state_path=sp, ledger_sink=sink)
            b2 = bridge_for(state_path=sp, ledger_sink=sink)
            barrier = threading.Barrier(2)
            def go(bridge):
                barrier.wait(2); bridge._flush_ledger()
            ts = [threading.Thread(target=go, args=(x,)) for x in (b1, b2)]
            for t in ts: t.start()
            for t in ts: t.join(3)
            self.assertEqual(len(calls), 1)
            reopened = bridge_for(state_path=sp)
            self.assertEqual(reopened._outbox, [])

    def test_cooperative_cancellation_context_stops_executor(self):
        from aetherius_kernel.bridge import ComputeTask
        stopped = threading.Event()
        def cooperative(t):
            ctl = current_execution_control()
            try:
                while True:
                    if ctl is not None:
                        ctl.check()
                    time.sleep(0.005)
            except ExecutionFailed:
                stopped.set()
                raise
        b = bridge_for(policy=SecurityPolicy(task_timeout_s=0.03))
        add_binary(b, op="coop", executor=cooperative)
        with self.assertRaises(ExecutionFailed):
            b.execute(ComputeTask("coop-1", "binary", "coop", {}))
        self.assertTrue(stopped.wait(1.0))

    def test_stale_inflight_records_removed_when_other_process_settles(self):
        from aetherius_kernel.bridge import ComputeTask
        with tempfile.TemporaryDirectory() as td:
            sp = os.path.join(td, "state.json")
            b1 = bridge_for(state_path=sp); b2 = bridge_for(state_path=sp)
            add_binary(b1); add_binary(b2)
            # Inject a stale local inflight record in b2; execute must load authoritative disk state.
            b2._inflight["ghost"] = {"task_id": "ghost", "cost_units": 1.0, "lease_expires_at": time.time() + 99}
            b2._recount_reservations_locked()
            b1.execute(ComputeTask("real-1", "binary", "dot", {}))
            b2.execute(ComputeTask("real-2", "binary", "dot", {}))
            self.assertNotIn("ghost", b2._inflight)
            reopened = bridge_for(state_path=sp)
            self.assertEqual(reopened.tasks_submitted, 2)
            self.assertEqual(set(reopened._inflight), set())


if __name__ == "__main__":
    unittest.main()

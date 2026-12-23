import sys, unittest, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.smart_network import SmartNetworkController, NetworkPath, SmartNetworkError


class SmartNetworkTests(unittest.TestCase):
    def test_realtime_balanced_and_bulk_profiles(self):
        c = SmartNetworkController.default()
        self.assertEqual(c.rank("realtime", 100)[0][0], "wifi")
        self.assertEqual(c.transmit(b"hello", "balanced")["path"], "wifi")
        self.assertEqual(c.rank("bulk", 1000)[0][0], "bluetooth")
        r = c.transmit(b"bulk-data", "bulk")
        self.assertEqual(r["path"], "bluetooth")
        self.assertFalse(r["live"])
        self.assertTrue(c.SIMULATION_ONLY)

    def test_low_power_and_private_trust(self):
        c = SmartNetworkController({
            "wifi": NetworkPath("wifi", latency_ms=10, cost_per_mb=0.1, signal=0.95, battery_cost=8.0),
            "bluetooth": NetworkPath("bluetooth", latency_ms=20, cost_per_mb=0.0, signal=0.65, battery_cost=0.5, max_payload=4096),
            "internet_relay": NetworkPath("internet_relay", latency_ms=80, cost_per_mb=0.1, signal=0.8, battery_cost=9.0, trusted=False),
            "satellite": NetworkPath("satellite", latency_ms=1500, cost_per_mb=10.0, signal=0.5, battery_cost=5.0, max_payload=2048, trusted=True),
        })
        self.assertEqual(c.rank("low_power", 100)[0][0], "bluetooth")
        self.assertIn(c.rank("private", 100)[0][0], ("wifi", "bluetooth"))
        self.assertNotEqual(c.rank("private", 100)[0][0], "internet_relay")
        c.update_metrics("wifi", available=False)
        c.update_metrics("bluetooth", available=False)
        self.assertEqual(c.rank("private", 100)[0][0], "satellite")
        # internet_relay may win ordinary profiles but must never win private.
        self.assertNotEqual(c.rank("private", 100)[0][0], "internet_relay")

    def test_payload_limit_and_ranked_eligibility(self):
        c = SmartNetworkController.default()
        # Bluetooth and satellite can't carry 10KB; mesh/others can.
        self.assertEqual(c.rank("bulk", 10000)[0][0], "wifi")
        top = [k for k, _ in c.rank("balanced", 10000)]
        self.assertNotIn("bluetooth", top)
        self.assertNotIn("satellite", top)
        self.assertEqual(c.transmit(b"x", "balanced")["status"], "sent")

    def test_circuit_breaker_failover_and_offline_flush(self):
        c = SmartNetworkController.default()
        c.report_failure("wifi")
        self.assertTrue(c.paths["wifi"].available)  # one failure still eligible with penalty
        c.report_failure("wifi")
        self.assertFalse(c.paths["wifi"].available)
        self.assertEqual(c.transmit(b"backup path", "balanced")["path"], "internet_relay")
        for kind in c.paths:
            c.update_metrics(kind, available=False)
        q = c.transmit(b"queued", "balanced")
        self.assertEqual(q["status"], "queued_offline")
        self.assertEqual(c.summary()["offline"], 1)
        c.heal("wifi")
        flushed = c.flush_offline()
        self.assertEqual(flushed, {"sent": 1, "remaining": 0})
        self.assertEqual(c.summary()["paths"]["wifi"]["frames_sent"], 1)

    def test_dynamic_metrics_change_selection(self):
        c = SmartNetworkController.default()
        self.assertEqual(c.rank("realtime", 1000)[0][0], "wifi")
        c.update_metrics("wifi", latency_ms=5000, signal=0.2, congestion=0.9)
        ranked = c.rank("realtime", 1000)
        self.assertEqual(ranked[0][0], "internet_relay")
        self.assertNotIn("wifi", [k for k, _ in ranked])  # ineligible for realtime thresholds
        with self.assertRaises(SmartNetworkError):
            c.update_metrics("wifi", bogus=1)
        with self.assertRaises(SmartNetworkError):
            c.rank("unknown")
        with self.assertRaises(SmartNetworkError):
            c.report_failure("missing")

    def test_validation_and_audit_never_log_payload(self):
        c = SmartNetworkController.default()
        payload = b"smart-secret-payload-abc"
        c.transmit(payload, "realtime")
        self.assertNotIn("smart-secret-payload-abc", json.dumps(c.audit))
        self.assertNotIn(payload.hex(), json.dumps(c.audit))
        with self.assertRaises(SmartNetworkError):
            c.transmit("not bytes", "balanced")
        with self.assertRaises(SmartNetworkError):
            c.transmit(b"x", "balanced", max_attempts=0)
        with self.assertRaises(SmartNetworkError):
            NetworkPath("", latency_ms=1).validate()
        with self.assertRaises(SmartNetworkError):
            NetworkPath("wifi", signal=2.0).validate()


if __name__ == "__main__":
    unittest.main()

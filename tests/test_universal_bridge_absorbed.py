import json, tempfile, unittest
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from absorbed.universal_bridge.profile_registry import ProfileRegistry, ProfileRegistryError
class UniversalBridgeProfileTests(unittest.TestCase):
    def setUp(self):
        self.reg = ProfileRegistry(ROOT / "absorbed" / "universal_bridge" / "profiles").load()
    def test_loads_all_absorbed_profiles_and_platforms(self):
        self.assertEqual(self.reg.errors, [])
        s = self.reg.summary()
        self.assertTrue(s["ok"])
        self.assertEqual(s["profile_count"], 7)
        self.assertEqual(s["platform_count"], 7)
        self.assertEqual(len(s["profile_ids"]), 7)
        cub = self.reg.get("steinberg.cubase.windows.reference")
        self.assertTrue(cub["display_name"])
        self.assertTrue(cub["schema_keys"])
    def test_rejects_malformed_and_unknown(self):
        with self.assertRaises(ProfileRegistryError):
            self.reg.get("does-not-exist")
        self.assertTrue(ProfileRegistry.validate_data({"description": "missing"}))
        self.assertTrue(ProfileRegistry.validate_data({"id": "x", "display_name": "X", "status": 4, "schema_version": 1}))
        with tempfile.TemporaryDirectory() as td:
            Path(td, "bad.json").write_text("{not-json")
            reg = ProfileRegistry(td).load()
            self.assertEqual(reg.summary()["profile_count"], 0)
            self.assertTrue(reg.errors)
    def test_licence_notice_preserved(self):
        self.assertTrue((ROOT / "absorbed" / "universal_bridge" / "LICENSE-UNIVERSAL-BRIDGE.txt").exists())
        self.assertTrue((ROOT / "absorbed" / "universal_bridge" / "LICENSE_DECISION.md").exists())
if __name__ == "__main__":
    unittest.main()

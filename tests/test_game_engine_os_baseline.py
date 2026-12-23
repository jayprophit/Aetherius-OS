import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.game_engine_os_baseline import validate, catalog, gap_summary, render_markdown, GE_APPS, ARCH_LAYERS, BENCHMARKS, PHASES, RESOURCES, SETTINGS_CATEGORIES, TARGET_PLATFORMS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class GameEngineBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 32)
        self.assertEqual(v["ge_apps"], 100)
        self.assertEqual(v["arch_layers"], 18)
        self.assertEqual(v["benchmarks"], 35)
        self.assertEqual(v["phases"], 20)
        self.assertEqual(v["resources"], 13)
        self.assertEqual(v["settings_categories"], 7)
        self.assertEqual(v["target_platforms"], 22)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 32)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual(len(GE_APPS), 100)
        self.assertEqual([x.split()[0] for x in GE_APPS], [f"GE-APP-{i:03d}" for i in range(1, 101)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 32)
        self.assertIn("GENG-10", g["proposed_extension"])
        self.assertIn("GENG-09", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_LAYERS), 18)
        self.assertEqual(len(BENCHMARKS), 35)
        self.assertEqual(len(PHASES), 20)
        self.assertEqual(len(RESOURCES), 13)
        self.assertEqual(len(TARGET_PLATFORMS), 22)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No game engine", md)
        for token in ("GENG-01", "GENG-32", "GE-APP-001", "GE-APP-100", "Unreal Engine", "Godot", "OpenUSD", "OpenXR", "Genesis Intelligence", "Phase 19"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Game Engine OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 32)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

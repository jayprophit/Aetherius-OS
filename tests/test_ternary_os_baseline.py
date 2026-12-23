import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.ternary_os_baseline import validate, catalog, gap_summary, render_markdown, HW_COMPONENTS, TERNARY_APPS, ARCH_STACK, TERNARY_SETTINGS, ROADMAP, RESOURCES, FINAL_CAPABILITIES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class TernaryBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 32)
        self.assertEqual(v["hw_components"], 30)
        self.assertEqual(v["ternary_apps"], 45)
        self.assertEqual(v["arch_stack"], 9)
        self.assertEqual(v["ternary_settings"], 33)
        self.assertEqual(v["roadmap"], 18)
        self.assertEqual(v["resources"], 12)
        self.assertEqual(v["final_capabilities"], 5)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 32)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual([x.split()[0] for x in HW_COMPONENTS], [f"HW-{i:03d}" for i in range(1, 31)])
        self.assertEqual([x.split()[0] for x in TERNARY_APPS], [f"TRI-{i:03d}" for i in range(1, 46)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 32)
        self.assertIn("TRN-12", g["proposed_extension"])
        self.assertIn("TRN-07", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_STACK), 9)
        self.assertEqual(len(TERNARY_SETTINGS), 33)
        self.assertEqual(len(ROADMAP), 18)
        self.assertEqual(len(RESOURCES), 12)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No native ternary hardware", md)
        for token in ("TRN-01", "TRN-32", "HW-001", "HW-030", "TRI-001", "TRI-045", "Setun", "BitNet b1.58", "1.58496", "Phase 18", "Balanced ternary processors"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Ternary OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 32)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

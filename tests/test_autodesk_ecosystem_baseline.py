import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.autodesk_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, CORE_ARCHITECTURE, SHARED_ENGINES, IMPLEMENTATION_PHASES, CROSS_DEVICE_REQUIREMENTS, UNIQUE_CAPABILITIES, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class AutodeskBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 52)
        self.assertEqual(v["core_architecture"], 8)
        self.assertEqual(v["shared_engines"], 28)
        self.assertEqual(v["implementation_phases"], 9)
        self.assertEqual(v["cross_device_requirements"], 16)
        self.assertEqual(v["unique_capabilities"], 39)
        self.assertEqual(v["resources"], 13)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 52)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 52)
        self.assertIn("ADK-48", g["proposed_extension"])
        self.assertIn("ADK-26", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(CORE_ARCHITECTURE), 8)
        self.assertEqual(len(SHARED_ENGINES), 28)
        self.assertEqual(len(IMPLEMENTATION_PHASES), 9)
        self.assertEqual(len(CROSS_DEVICE_REQUIREMENTS), 16)
        self.assertEqual(len(UNIQUE_CAPABILITIES), 39)
        self.assertEqual(len(RESOURCES), 13)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Autodesk parity", md)
        for token in ("ADK-01", "ADK-52", "AutoCAD", "Revit", "Fusion", "Maya", "Quantum Engineering Studio", "Open CASCADE", "Geometry Engine", "IDEA → RESEARCH"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Autodesk inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 52)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

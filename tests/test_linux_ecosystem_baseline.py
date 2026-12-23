import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.linux_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, BEYOND_LINUX_EXTENSIONS, RESEARCH_REGISTRIES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class LinuxBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 50)
        self.assertEqual(v["distribution_categories"], 19)
        self.assertEqual(v["beyond_linux_extensions"], 70)
        self.assertEqual(v["architectural_domains"], 12)
        self.assertEqual(v["research_registries"], 22)
        self.assertEqual(len(RESEARCH_REGISTRIES), 22)

    def test_sections_mapping_and_no_implementation_claim(self):
        rows = catalog()
        self.assertEqual(len(rows), 50)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_gap_summary_and_extensions(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 50)
        self.assertIn("LNX-04", g["partial_local_analogue"])
        self.assertIn("LNX-50", g["proposed_extension"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(BEYOND_LINUX_EXTENSIONS, [f"EXT-{i:03d}" for i in range(1, 71)])

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Linux parity", md)
        self.assertIn("EXT-070", md)
        for token in ("LNX-01", "LNX-25", "LNX-50", "native_os", "continuous_improvement"):
            self.assertIn(token, md)

    def test_seeding_as_L0_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Linux inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 50)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.google_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, PLATFORMS, PROPOSED_AOS_G, RESEARCH_SOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class GoogleBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 47)
        self.assertEqual(v["platforms"], 22)
        self.assertEqual(v["aos_g_proposals"], 100)
        self.assertEqual(v["research_sources"], 21)
        self.assertEqual(len(PLATFORMS), 22)
        self.assertEqual(len(RESEARCH_SOURCES), 21)

    def test_all_sections_no_implementation_claim(self):
        rows = catalog()
        self.assertEqual(len(rows), 47)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_gap_summary_statuses_and_variants_mentions(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 47)
        self.assertIn("GOOG-06", g["partial_local_analogue"])
        self.assertIn("GOOG-18", g["partial_local_analogue"])
        self.assertIn("GOOG-41", g["proposed_extension"])
        self.assertIn("not", g["note"].lower())
        md = render_markdown()
        self.assertIn("No Google/ChromeOS/Android parity", md)
        self.assertIn("ChromeOS Flex", md)
        self.assertIn("Fuchsia", md)
        self.assertIn("AOS-G-100", md)

    def test_proposed_ids_are_contiguous(self):
        self.assertEqual(PROPOSED_AOS_G, [f"AOS-G-{i:03d}" for i in range(1, 101)])
        self.assertEqual(len(PROPOSED_AOS_G), len(set(PROPOSED_AOS_G)))

    def test_seeding_as_L0_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Google inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 47)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

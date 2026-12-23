import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.samsung_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, SAM_EXT_PROPOSALS, PLATFORMS, NATIVE_APPS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class SamsungBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 50)
        self.assertEqual(v["platforms"], 18)
        self.assertEqual(v["sam_ext_proposals"], 60)
        self.assertEqual(v["domains"], 12)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 50)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_sam_ext_ids_and_status(self):
        self.assertEqual(len(SAM_EXT_PROPOSALS), 60)
        self.assertTrue(SAM_EXT_PROPOSALS[0].startswith("SAM-EXT-001"))
        self.assertTrue(SAM_EXT_PROPOSALS[-1].startswith("SAM-EXT-060"))
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 50)
        self.assertIn("SAM-48", g["proposed_extension"])
        self.assertIn("SAM-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(PLATFORMS), 18)
        self.assertGreaterEqual(len(NATIVE_APPS), 60)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Samsung parity", md)
        for token in ("SAM-01", "SAM-50", "SAM-EXT-001", "SAM-EXT-060", "Knox", "SmartThings", "Nostr", "not firmware"):
            if token == "not firmware":
                self.assertIn("firmware", md.lower())
            else:
                self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Samsung inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 50)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

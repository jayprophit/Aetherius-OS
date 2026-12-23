import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.microsoft_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, PROPOSED_PREFIXES, BEYOND_MICROSOFT_EXTENSIONS, PLATFORMS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class MicrosoftBaselineTests(unittest.TestCase):
    def test_counts_validate(self):
        v = validate()
        self.assertEqual(v["sections"], 40)
        self.assertEqual(v["platforms"], 29)
        self.assertEqual(v["beyond_microsoft_extensions"], 50)
        self.assertEqual(v["proposed_prefixes"], 58)
        self.assertEqual(len(PLATFORMS), 29)

    def test_sections_map_consistently_and_no_claim(self):
        rows = catalog()
        self.assertEqual(len(rows), 40)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})
            self.assertEqual(r["proposed_owner"], "Aetherius-OS" if r["id"] not in ("MS-12", "MS-18") else r["proposed_owner"])

    def test_partial_analogues_and_gap_summary(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 40)
        self.assertIn("MS-09", g["partial_local_analogue"])
        self.assertIn("MS-18", g["partial_local_analogue"])
        self.assertIn("MS-38", g["proposed_extension"])
        self.assertIn("not", g["note"].lower())

    def test_markdown_and_extensions_prefixes(self):
        md = render_markdown()
        self.assertIn("No Microsoft parity", md)
        self.assertIn("EXT-050", md)
        self.assertIn("AOS-KRN", md)
        self.assertEqual(BEYOND_MICROSOFT_EXTENSIONS[-1], "EXT-050")
        self.assertEqual(len(PROPOSED_PREFIXES), len(set(PROPOSED_PREFIXES)))

    def test_seeding_as_L0_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Microsoft inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 40)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

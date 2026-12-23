import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.apple_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, APP_GROUP_COUNTS, PLATFORMS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord, default_authority_registry


class AppleBaselineTests(unittest.TestCase):
    def test_validate_counts_and_platforms(self):
        v = validate()
        self.assertEqual(v["sections"], 29)
        self.assertEqual(v["platforms"], 11)
        self.assertEqual(v["first_party_app_rows"], 147)
        self.assertEqual(sum(APP_GROUP_COUNTS.values()), 147)
        self.assertIn("visionOS", PLATFORMS)

    def test_all_sections_mapped_to_matching_layer_namespace_and_owner(self):
        authority = default_authority_registry()
        for row in catalog():
            self.assertFalse(row["implementation_claim"])
            self.assertIn(row["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})
            self.assertIn(row["proposed_owner"], {"Aetherius-OS", "Aetherius-One", "Agent-Bridge"})

    def test_gap_summary_does_not_claim_parity(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 29)
        self.assertGreater(len(g["reference_only"]), 20)
        self.assertIn("not", g["note"].lower())
        self.assertIn("APPLE-04", g["partial_local_analogue"])
        self.assertIn("APPLE-27", g["proposed_extension"])

    def test_markdown_has_no_parity_claim_and_lists_sections(self):
        md = render_markdown()
        self.assertIn("No Apple parity", md)
        for i in (1, 15, 29):
            self.assertIn(f"APPLE-{i:02d}", md)
        self.assertIn("not a claim", md.lower())

    def test_seeding_as_L0_reference_requirements_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Apple inventory reference", description=row["section"],
                                      acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 29)
        self.assertEqual(m["independently_verified"], 0)
        gate = reg.release_gate([row["id"] for row in catalog()])
        self.assertFalse(gate["ready"])


if __name__ == "__main__":
    unittest.main()

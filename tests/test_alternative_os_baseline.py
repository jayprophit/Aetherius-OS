import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.alternative_os_baseline import validate, catalog, gap_summary, render_markdown, ARCHITECTURES, CFG_GROUPS, ADVANCED_FEATURES, LAYERS_24, MODES, APP_CATEGORIES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class AlternativeOsBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 15)
        self.assertEqual(v["architectures"], 40)
        self.assertEqual(v["config_groups"], 100)
        self.assertEqual(v["advanced_features"], 60)
        self.assertEqual(v["layers"], 24)
        self.assertEqual(v["modes"], 34)
        self.assertEqual(v["application_categories"], 40)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 15)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual(len(ARCHITECTURES), 40)
        self.assertEqual(len(CFG_GROUPS), 100)
        self.assertEqual(len(ADVANCED_FEATURES), 60)
        self.assertEqual(len(LAYERS_24), 24)
        self.assertEqual(len(MODES), 34)
        self.assertEqual(len(APP_CATEGORIES), 40)
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 15)
        self.assertIn("ALT-11", g["proposed_extension"])
        self.assertIn("ALT-06", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No parity, implementation or verification claim", md)
        for token in ("ALT-01", "ALT-15", "ARC-001", "ARC-040", "CFG-001", "CFG-100", "ADV-001", "ADV-060", "Plan 9", "seL4", "Nostr", "Ternary HDL"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Alternative OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 15)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.microsoft365_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, ALL_APPS, ARCH_LAYERS, EXT_PROPOSALS, REGISTRY_FIELDS, RESOURCES, SHARED_ENGINES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class Microsoft365BaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 41)
        self.assertEqual(v["all_apps"], 120)
        self.assertEqual(v["arch_layers"], 8)
        self.assertEqual(v["ext_proposals"], 40)
        self.assertEqual(v["registry_fields"], 22)
        self.assertEqual(v["resources"], 12)
        self.assertEqual(v["shared_engines"], 12)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 41)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 41)
        self.assertIn("M365-36", g["proposed_extension"])
        self.assertIn("M365-19", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ALL_APPS), 120)
        self.assertEqual(len(ARCH_LAYERS), 8)
        self.assertEqual(len(EXT_PROPOSALS), 40)
        self.assertEqual(len(REGISTRY_FIELDS), 22)
        self.assertEqual(len(RESOURCES), 12)
        self.assertEqual(len(SHARED_ENGINES), 12)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Microsoft parity", md)
        for token in ("M365-01", "M365-41", "MS365-001", "MS365-120", "EXT-040", "Microsoft Word", "Microsoft Teams", "Microsoft Entra", "Nostr"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Microsoft 365 inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 41)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

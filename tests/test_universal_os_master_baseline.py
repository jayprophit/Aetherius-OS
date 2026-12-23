import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.universal_os_master_baseline import validate, catalog, gap_summary, render_markdown, LAYERED_ARCHITECTURE, DEPLOYMENT_MODES, CENTRAL_MANAGEMENT_APPS, REQUIRED_REGISTRIES, COMPLETION_CHECKLIST, SIMILAR_OS, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class UniversalOsMasterBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 60)
        self.assertEqual(v["layered_architecture"], 20)
        self.assertEqual(v["deployment_modes"], 20)
        self.assertEqual(v["central_management_apps"], 25)
        self.assertEqual(v["required_registries"], 25)
        self.assertEqual(v["completion_checklist"], 12)
        self.assertEqual(v["similar_os"], 31)
        self.assertEqual(v["omarchy_alternatives"], 15)
        self.assertEqual(v["priority_projects"], 25)
        self.assertEqual(v["resources"], 28)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 60)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_status_and_lists(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 60)
        self.assertIn("UOS-55", g["proposed_extension"])
        self.assertIn("UOS-35", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(LAYERED_ARCHITECTURE), 20)
        self.assertEqual(len(DEPLOYMENT_MODES), 20)
        self.assertEqual(len(CENTRAL_MANAGEMENT_APPS), 25)
        self.assertEqual(len(REQUIRED_REGISTRIES), 25)
        self.assertEqual(len(COMPLETION_CHECKLIST), 12)
        self.assertEqual(len(SIMILAR_OS), 31)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No implementation or independent verification claim", md)
        for token in ("UOS-01", "UOS-60", "Omarchy", "Aetherius Mission Control", "Nostr", "WebVM", "20 Digital ecosystem", "0/12"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Universal OS master reference inventory", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 60)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

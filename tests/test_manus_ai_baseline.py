import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.manus_ai_baseline import validate, catalog, gap_summary, render_markdown, EXT_ADVANCED_AGENT, ARCHITECTURE_CHECKLIST, IMPLEMENTATION_PRIORITIES, MAPPING, EXECUTION_ENVIRONMENTS, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class ManusAiBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 44)
        self.assertEqual(v["ext_advanced_agent"], 50)
        self.assertEqual(v["architecture_checklist"], 28)
        self.assertEqual(v["implementation_priorities"], 7)
        self.assertEqual(v["execution_environments"], 3)
        self.assertEqual(v["mapping"], 28)
        self.assertEqual(v["resources"], 9)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 44)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ext_ids_and_status(self):
        self.assertEqual(len(EXT_ADVANCED_AGENT), 50)
        self.assertEqual([x.split()[0] for x in EXT_ADVANCED_AGENT], [f"EXT-{i:03d}" for i in range(1, 51)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 44)
        self.assertIn("MNS-40", g["proposed_extension"])
        self.assertIn("MNS-17", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCHITECTURE_CHECKLIST), 28)
        self.assertEqual(len(IMPLEMENTATION_PRIORITIES), 7)
        self.assertEqual(len(MAPPING), 28)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Manus parity", md)
        for token in ("MNS-01", "MNS-44", "EXT-001", "EXT-050", "Wide Research", "Cloud Computer", "Nostr", "not an independent security audit", "620/620"):
            if token == "not an independent security audit":
                self.assertIn("not an independent security audit", md)
            else:
                self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Manus inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 44)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

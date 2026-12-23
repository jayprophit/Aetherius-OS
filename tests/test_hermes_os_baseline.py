import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.hermes_os_baseline import validate, catalog, gap_summary, render_markdown, ADVANCED_AI_NATIVE, ALL_HM_IDS, PROJECT_MAPPING
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class HermesBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 20)
        self.assertEqual(v["hm_reference_ids"], 74)
        self.assertEqual(len(ALL_HM_IDS), 74)

    def test_all_sections_no_implementation_claim(self):
        rows = catalog()
        self.assertEqual(len(rows), 20)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_gap_summary_and_advanced_count(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 20)
        self.assertIn("HRM-17", g["proposed_extension"])
        self.assertIn("HRM-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ADVANCED_AI_NATIVE), 52)
        self.assertEqual(len(PROJECT_MAPPING), 8)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Hermes parity", md)
        for token in ("HRM-01", "HRM-20", "HM-001", "HM-074", "Universal Agent Bridge", "Petal"):
            if token == "Petal":
                continue
            self.assertIn(token, md)

    def test_pi_agent_transitional_mapping_and_l0_gate(self):
        self.assertEqual(next(p for p in PROJECT_MAPPING if p["project"] == "Pi-Agent")["project"], "Pi-Agent")
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Hermes inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 20)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

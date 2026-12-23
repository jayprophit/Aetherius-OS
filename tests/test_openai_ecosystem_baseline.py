import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.openai_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, APPS, OS_GAPS, RECOMMENDED_APPS, SETTINGS_GROUPS, MODES, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class OpenAIEcosystemBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 31)
        self.assertEqual(v["apps"], 37)
        self.assertEqual(v["os_gaps"], 29)
        self.assertEqual(v["recommended_apps"], 43)
        self.assertEqual(v["settings_groups"], 6)
        self.assertEqual(v["modes"], 3)
        self.assertEqual(v["resources"], 11)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 31)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 31)
        self.assertIn("OAI-28", g["proposed_extension"])
        self.assertIn("OAI-05", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(APPS), 37)
        self.assertEqual(len(OS_GAPS), 29)
        self.assertEqual(len(RECOMMENDED_APPS), 43)
        self.assertEqual(len(SETTINGS_GROUPS), 6)
        self.assertEqual(len(MODES), 3)
        self.assertEqual(len(RESOURCES), 11)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No OpenAI parity", md)
        for token in ("OAI-01", "OAI-31", "ChatGPT", "Codex CLI", "Dots", "Deep Research", "MCP", "Free / Local", "Aetherius AI Control Centre", "Bootable operating-system kernel"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="OpenAI ecosystem inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 31)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

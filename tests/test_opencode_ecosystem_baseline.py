import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.opencode_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, OFFICIAL_AGENTS, INTEGRATION_MAPPING, RESOURCES, SPECIALIST_AGENTS, OS_GAPS, APP_FAMILIES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class OpenCodeBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 22)
        self.assertEqual(v["official_agents"], 7)
        self.assertEqual(v["integration_mapping"], 10)
        self.assertEqual(v["resources"], 18)
        self.assertEqual(v["permission_modes"], 3)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 22)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 22)
        self.assertIn("OPC-20", g["proposed_extension"])
        self.assertIn("OPC-05", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(OFFICIAL_AGENTS), 7)
        self.assertGreaterEqual(len(SPECIALIST_AGENTS), 25)
        self.assertEqual(len(INTEGRATION_MAPPING), 10)
        self.assertEqual(len(RESOURCES), 18)
        self.assertGreaterEqual(len(OS_GAPS), 25)
        self.assertGreaterEqual(len(APP_FAMILIES), 30)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No OpenCode parity", md)
        for token in ("OPC-01", "OPC-22", "Build", "Plan", "MCP", "Nostr", "Aetherius-OS", "not kernel-enforced isolation"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="OpenCode inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 22)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

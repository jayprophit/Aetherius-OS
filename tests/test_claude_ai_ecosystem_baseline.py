import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.claude_ai_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, LOGICAL_LAYERS, MODEL_FAMILIES, PERMISSION_MODES, EXT_ADVANCED_INTELLIGENCE, EXT_ADVANCED_EXECUTION, EXT_INTEROPERABILITY, EXT_UNIFIED_PERSONAL, MAPPING
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class ClaudeEcosystemBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 28)
        self.assertEqual(v["logical_layers"], 10)
        self.assertEqual(v["model_families"], 3)
        self.assertEqual(v["permission_modes"], 5)
        self.assertEqual(v["config_scopes"], 5)
        self.assertEqual(v["workforce_roles"], 12)
        self.assertEqual(v["research_domains"], 16)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 28)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_status_and_extensions(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 28)
        self.assertIn("CLD-25", g["proposed_extension"])
        self.assertIn("CLD-09", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(LOGICAL_LAYERS), 10)
        self.assertEqual(len(MODEL_FAMILIES), 3)
        self.assertEqual(len(PERMISSION_MODES), 5)
        self.assertGreaterEqual(len(EXT_ADVANCED_INTELLIGENCE), 18)
        self.assertGreaterEqual(len(EXT_ADVANCED_EXECUTION), 18)
        self.assertGreaterEqual(len(EXT_INTEROPERABILITY), 20)
        self.assertGreaterEqual(len(EXT_UNIFIED_PERSONAL), 18)
        self.assertEqual(len(MAPPING), 22)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No Anthropic parity", md)
        for token in ("CLD-01", "CLD-28", "Claude Code", "Dreams", "MCP", "Nostr", "Claude Constitution"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Claude ecosystem inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 28)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

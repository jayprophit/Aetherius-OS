import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.harmonyos_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, PLATFORM_ENTRIES, LEARN_FROM_HARMONY, BEYOND_HARMONYOS, RESEARCH_RESOURCES, REGISTRY_FIELDS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class HarmonyBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 25)
        self.assertEqual(v["platform_entries"], 13)
        self.assertEqual(v["learn_patterns"], 10)
        self.assertEqual(v["beyond_harmony_capabilities"], 35)
        self.assertEqual(v["research_resources"], 11)
        self.assertEqual(v["registry_fields"], 19)
        self.assertEqual(len(PLATFORM_ENTRIES), 13)

    def test_sections_are_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 25)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_gap_summary_and_terms(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 25)
        self.assertIn("HOS-05", g["partial_local_analogue"])
        self.assertIn("HOS-23", g["proposed_extension"])
        self.assertIn("not", g["note"].lower())
        self.assertIn("distributed_communication_fabric", LEARN_FROM_HARMONY)
        self.assertEqual(len(BEYOND_HARMONYOS), 35)
        self.assertIn("Universal Agent Bridge", BEYOND_HARMONYOS)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No HarmonyOS/OpenHarmony parity", md)
        for token in ("HOS-01", "HOS-25", "ArkUI", "HDF", "Universal marketplace", "Capability ID"):
            self.assertIn(token, md)

    def test_seeding_as_L0_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="HarmonyOS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 25)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

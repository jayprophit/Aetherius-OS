import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.autonomous_systems_os_baseline import validate, catalog, gap_summary, render_markdown, ARCH_LAYERS, AS_APPS, AUTONOMY_LEVELS, LIFECYCLE, ECOSYSTEMS, PROJECT_MAPPING, REQUIREMENT_FIELDS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class AutonomousSystemsBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 30)
        self.assertEqual(v["arch_layers"], 16)
        self.assertEqual(v["as_apps"], 400)
        self.assertEqual(v["autonomy_levels"], 10)
        self.assertEqual(v["lifecycle"], 11)
        self.assertEqual(v["ecosystems"], 52)
        self.assertEqual(v["project_mapping"], 8)
        self.assertEqual(v["requirement_fields"], 23)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 30)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual(len(AS_APPS), 400)
        self.assertEqual([x.split()[0] for x in AS_APPS], [f"AS-{i:03d}" for i in range(1, 401)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 30)
        self.assertIn("ASOS-28", g["proposed_extension"])
        self.assertIn("ASOS-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_LAYERS), 16)
        self.assertEqual(len(AUTONOMY_LEVELS), 10)
        self.assertEqual(len(LIFECYCLE), 11)
        self.assertEqual(len(ECOSYSTEMS), 52)
        self.assertEqual(len(PROJECT_MAPPING), 8)
        self.assertEqual(len(REQUIREMENT_FIELDS), 23)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No autonomous deployment", md)
        for token in ("ASOS-01", "ASOS-30", "AS-001", "AS-400", "Mission Control", "A0 Manual", "A9 Federated autonomy", "PX4", "AETHERIUS OS" if False else "Aetherius OS", "Learn and advance", "Acceptance criteria"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Autonomous Systems OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 30)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

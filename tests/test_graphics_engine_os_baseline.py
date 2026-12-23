import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.graphics_engine_os_baseline import validate, catalog, gap_summary, render_markdown, GFX_APPS, CORE_SERVICES, PHASES, SETTINGS_GROUPS, RESOURCES, APIS, PLUGIN_FAMILIES, PROJECT_MAPPING
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class GraphicsEngineBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 22)
        self.assertEqual(v["gfx_apps"], 200)
        self.assertEqual(v["core_services"], 20)
        self.assertEqual(v["phases"], 12)
        self.assertEqual(v["settings_groups"], 7)
        self.assertEqual(v["resources"], 15)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 22)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual(len(GFX_APPS), 200)
        self.assertEqual([x.split()[0] for x in GFX_APPS], [f"GFX-{i:03d}" for i in range(1, 201)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 22)
        self.assertIn("GFXSEC-20", g["proposed_extension"])
        self.assertIn("GFXSEC-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(CORE_SERVICES), 20)
        self.assertEqual(len(PHASES), 12)
        self.assertEqual(len(SETTINGS_GROUPS), 7)
        self.assertEqual(len(APIS), 22)
        self.assertEqual(len(PLUGIN_FAMILIES), 20)
        self.assertEqual(len(PROJECT_MAPPING), 11)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No GPU, graphics engine", md)
        for token in ("GFXSEC-01", "GFXSEC-22", "GFX-001", "GFX-200", "Vulkan", "WebGPU", "OpenUSD", "OpenColorIO", "Aetherius Render Grid", "Phase 12"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Graphics Engine OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 22)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

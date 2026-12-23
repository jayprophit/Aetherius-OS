import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.video_engine_os_baseline import validate, catalog, gap_summary, render_markdown, CORE_ENGINES, SYSTEM_APPS, SETTINGS_CATEGORIES, INTEGRATION_ENGINES, PHASES, RESOURCES, PLATFORM_INTERFACES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class VideoEngineBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 38)
        self.assertEqual(v["core_engines"], 31)
        self.assertEqual(v["system_apps"], 27)
        self.assertEqual(v["settings_categories"], 48)
        self.assertEqual(v["platform_interfaces"], 13)
        self.assertEqual(v["integration_engines"], 12)
        self.assertEqual(v["phases"], 18)
        self.assertEqual(v["resources"], 11)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 38)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 38)
        self.assertIn("VID-13", g["proposed_extension"])
        self.assertIn("VID-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(CORE_ENGINES), 31)
        self.assertEqual(len(SYSTEM_APPS), 27)
        self.assertEqual(len(SETTINGS_CATEGORIES), 48)
        self.assertEqual(len(PLATFORM_INTERFACES), 13)
        self.assertEqual(len(INTEGRATION_ENGINES), 12)
        self.assertEqual(len(PHASES), 18)
        self.assertEqual(len(RESOURCES), 11)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No video engine", md)
        for token in ("VID-01", "VID-38", "FFmpeg", "GStreamer", "OpenColorIO", "OpenTimelineIO", "C2PA", "Video Engine", "WebGPU", "Phase 18"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Video Engine OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 38)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

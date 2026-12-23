import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.sound_engine_os_baseline import validate, catalog, gap_summary, render_markdown, BENCHMARKS, ASE_MODULES, PHASES, RESOURCES, INTEGRATION, SETTINGS_GROUPS, FIVE_ENVIRONMENTS, NATIVE_SYSTEM_APPS, DAW_APPS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class SoundEngineBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 37)
        self.assertEqual(v["benchmarks"], 31)
        self.assertEqual(v["ase_modules"], 48)
        self.assertEqual(v["phases"], 16)
        self.assertEqual(v["resources"], 14)
        self.assertEqual(v["integration"], 21)
        self.assertEqual(v["settings_groups"], 7)
        self.assertEqual(v["five_environments"], 5)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 37)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 37)
        self.assertIn("SND-34", g["proposed_extension"])
        self.assertIn("SND-26", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(NATIVE_SYSTEM_APPS), 25)
        self.assertEqual(len(DAW_APPS), 25)
        self.assertEqual(len(BENCHMARKS), 31)
        self.assertEqual(len(ASE_MODULES), 48)
        self.assertEqual(len(INTEGRATION), 21)
        self.assertEqual(len(PHASES), 16)
        self.assertEqual(len(RESOURCES), 14)
        self.assertEqual(len(SETTINGS_GROUPS), 7)
        self.assertEqual(len(FIVE_ENVIRONMENTS), 5)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No sound engine", md)
        for token in ("SND-01", "SND-37", "ASE-CORE", "ASE-RESEARCH", "JUCE", "PortAudio", "FMOD", "PipeWire", "System Audio OS", "DAW", "Phase 16"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Sound Engine OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 37)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.iot_robotics_ml_os_baseline import validate, catalog, gap_summary, render_markdown, ARCH_LAYERS, IOT_APPS, ROB_APPS, ML_APPS, SIM_APPS, RESOURCES, APP_FAMILIES, EXECUTION_LOOP
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class IoT_Robotics_ML_BaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 27)
        self.assertEqual(v["arch_layers"], 16)
        self.assertEqual(v["iot_apps"], 60)
        self.assertEqual(v["rob_apps"], 80)
        self.assertEqual(v["ml_apps"], 80)
        self.assertEqual(v["sim_apps"], 30)
        self.assertEqual(v["resources"], 23)
        self.assertEqual(v["app_families"], 25)
        self.assertEqual(v["execution_loop"], 12)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 27)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual([x.split()[0] for x in IOT_APPS], [f"IOT-{i:03d}" for i in range(1, 61)])
        self.assertEqual([x.split()[0] for x in ROB_APPS], [f"ROB-{i:03d}" for i in range(1, 81)])
        self.assertEqual([x.split()[0] for x in ML_APPS], [f"ML-{i:03d}" for i in range(1, 81)])
        self.assertEqual([x.split()[0] for x in SIM_APPS], [f"SIM-{i:03d}" for i in range(1, 31)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 27)
        self.assertIn("IRM-23", g["proposed_extension"])
        self.assertIn("IRM-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_LAYERS), 16)
        self.assertEqual(len(RESOURCES), 23)
        self.assertEqual(len(APP_FAMILIES), 25)
        self.assertEqual(len(EXECUTION_LOOP), 12)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No deployment", md)
        for token in ("IRM-01", "IRM-27", "IOT-001", "IOT-060", "ROB-001", "ROB-080", "ML-001", "ML-080", "SIM-001", "SIM-030", "Aetherius Things", "Learn and improve"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="IoT/Robotics/ML OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 27)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

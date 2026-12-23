import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.cybersecurity_os_baseline import validate, catalog, gap_summary, render_markdown, HW_MECHANISMS, AI_SEC_MECHANISMS, ARCH_STACK, NATIVE_APPS, SECURITY_MODES, DEVELOPMENT_PHASES, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class CybersecurityBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 41)
        self.assertEqual(v["hw_mechanisms"], 30)
        self.assertEqual(v["ai_sec_mechanisms"], 50)
        self.assertEqual(v["arch_stack"], 15)
        self.assertEqual(v["native_apps"], 37)
        self.assertEqual(v["security_modes"], 16)
        self.assertEqual(v["development_phases"], 16)
        self.assertEqual(v["resources"], 21)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 41)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ids_and_status(self):
        self.assertEqual([x.split()[0] for x in HW_MECHANISMS], [f"HW-{i:03d}" for i in range(1, 31)])
        self.assertEqual([x.split()[0] for x in AI_SEC_MECHANISMS], [f"AISEC-{i:03d}" for i in range(1, 51)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 41)
        self.assertIn("CSEC-40", g["proposed_extension"])
        self.assertIn("CSEC-29", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_STACK), 15)
        self.assertEqual(len(NATIVE_APPS), 37)
        self.assertEqual(len(SECURITY_MODES), 16)
        self.assertEqual(len(DEVELOPMENT_PHASES), 16)
        self.assertEqual(len(RESOURCES), 21)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No security certification", md)
        for token in ("CSEC-01", "CSEC-41", "HW-001", "HW-030", "AISEC-001", "AISEC-050", "Qubes OS", "Kali Linux", "NIST CSF 2.0", "Qubes OS"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Cybersecurity OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 41)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

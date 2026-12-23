import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.ibm_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, IBM_CONCEPTS, NATIVE_APPS, ENTERPRISE_OS, PROJECT_MAPPING, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class IbmEcosystemBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 35)
        self.assertEqual(v["ibm_concepts"], 50)
        self.assertEqual(v["native_apps"], 32)
        self.assertEqual(v["enterprise_os"], 16)
        self.assertEqual(v["project_mapping"], 14)
        self.assertEqual(v["resources"], 16)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 35)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_ibm_ids_and_status(self):
        self.assertEqual(len(IBM_CONCEPTS), 50)
        self.assertEqual([x.split()[0] for x in IBM_CONCEPTS], [f"IBM-{i:03d}" for i in range(1, 51)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 35)
        self.assertIn("IBM-30", g["proposed_extension"])
        self.assertIn("IBM-05", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(NATIVE_APPS), 32)
        self.assertEqual(len(ENTERPRISE_OS), 16)
        self.assertEqual(len(PROJECT_MAPPING), 14)
        self.assertEqual(len(RESOURCES), 16)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No IBM parity", md)
        for token in ("IBM-01", "IBM-35", "IBM-001", "IBM-050", "z/OS", "Qiskit", "Nostr", "open-source", "not a mainstream unified consumer OS"):
            if token == "open-source":
                self.assertIn("open-source", md)
            elif token == "not a mainstream unified consumer OS":
                self.assertIn("not a mainstream unified consumer OS", md)
            else:
                self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="IBM inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 35)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

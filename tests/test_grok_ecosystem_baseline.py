import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.grok_ecosystem_baseline import validate, catalog, gap_summary, render_markdown, GB_EXT_ALL, GB_EXT_NATIVE_OS, GB_EXT_ADVANCED_AI, GB_EXT_DEVICE_INTEROP, GB_EXT_DIGITAL_APPS, GB_EXT_EMERGING, MECHANISMS_WORTH_ADOPTING
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class GrokEcosystemBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 20)
        self.assertEqual(v["gb_ext"], 130)
        self.assertEqual(v["gb_ext_native_os"], 20)
        self.assertEqual(v["gb_ext_advanced_ai"], 30)
        self.assertEqual(v["gb_ext_device_interop"], 20)
        self.assertEqual(v["gb_ext_digital_apps"], 45)
        self.assertEqual(v["gb_ext_emerging"], 15)
        self.assertEqual(v["mechanisms_worth_adopting"], 10)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 20)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_gb_ext_ids_and_status(self):
        self.assertEqual(len(GB_EXT_ALL), 130)
        self.assertEqual([x.split()[0] for x in GB_EXT_ALL], [f"GB-EXT-{i:03d}" for i in range(1, 131)])
        self.assertIn("GB-EXT-089 Nostr interoperability", GB_EXT_DIGITAL_APPS)
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 20)
        self.assertIn("GRK-16", g["proposed_extension"])
        self.assertIn("GRK-06", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No xAI parity", md)
        for token in ("GRK-01", "GRK-20", "GB-EXT-001", "GB-EXT-130", "Nostr", "Grok Build", "shared persistent cloud computer", "not xAI proprietary source code"):
            if token == "not xAI proprietary source code":
                self.assertIn("not xAI proprietary source code", md)
            else:
                self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Grok inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 20)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

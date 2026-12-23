import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.nostr_os_baseline import validate, catalog, gap_summary, render_markdown, ARCH_LAYERS, NIPS, LEGACY_NIPS, PHASES, SUBSYSTEM_STRUCTURE, COMPARISON, RESOURCES, FINAL_ARCHITECTURES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class NostrOsBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 35)
        self.assertEqual(v["arch_layers"], 15)
        self.assertEqual(v["phases"], 20)
        self.assertEqual(v["legacy_nips"], 13)
        self.assertEqual(v["subsystem_structure"], 61)
        self.assertEqual(v["comparison"], 22)
        self.assertEqual(v["resources"], 14)
        self.assertEqual(v["final_architectures"], 11)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 35)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 35)
        self.assertIn("NSTR-31", g["proposed_extension"])
        self.assertIn("NSTR-11", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_LAYERS), 15)
        self.assertGreaterEqual(len(NIPS), 80)
        self.assertEqual(len(LEGACY_NIPS), 13)
        self.assertEqual(len(PHASES), 20)
        self.assertEqual(len(SUBSYSTEM_STRUCTURE), 61)
        self.assertEqual(len(COMPARISON), 22)
        self.assertEqual(len(RESOURCES), 14)
        self.assertEqual(len(FINAL_ARCHITECTURES), 11)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No universal Nostr OS", md)
        for token in ("NSTR-01", "NSTR-35", "NIP-01", "NIP-44", "NIP-F4", "NIP-90", "Damus", "Zapstore", "Blossom", "Marmot", "Phase 20", "NIP-7D"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Nostr OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 35)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

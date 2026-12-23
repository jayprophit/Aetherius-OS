import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.bsd_os_baseline import validate, catalog, gap_summary, render_markdown, UNIQUE_TECH, ADOPTION_PRIORITIES, MISSING_CAPABILITIES, OS_FAMILY, ASSESSMENT
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class BsdBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 38)
        self.assertEqual(v["os_family"], 22)
        self.assertEqual(v["arch_layers"], 14)
        self.assertEqual(v["unique_tech"], 22)
        self.assertEqual(v["adoption_priorities"], 24)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 38)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_status_and_priorities(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 38)
        self.assertIn("BSD-36", g["proposed_extension"])
        self.assertIn("BSD-03", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ADOPTION_PRIORITIES), 24)
        self.assertTrue(all(isinstance(p[1], str) for p in ADOPTION_PRIORITIES))
        self.assertTrue(all(1 <= score <= 5 for _, score in ASSESSMENT))

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No BSD parity", md)
        for token in ("BSD-01", "BSD-38", "FreeBSD", "OpenBSD", "Capsicum", "HAMMER2", "Nostr", "not benchmarks"):
            self.assertIn(token, md)
        self.assertNotIn("first", md.lower().split("no bsd parity")[0])

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="BSD inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 38)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

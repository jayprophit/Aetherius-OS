import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.blockchain_os_baseline import validate, catalog, gap_summary, render_markdown, BOS_APPS, PLATFORMS, ARCH_STACK, KERNEL_REQUIREMENTS, OVERLOOKED, RESOURCES
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class BlockchainBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 32)
        self.assertEqual(v["bos_apps"], 450)
        self.assertEqual(v["platforms"], 42)
        self.assertEqual(v["arch_stack"], 13)
        self.assertEqual(v["kernel_requirements"], 28)
        self.assertEqual(v["overlooked_mechanisms"], 25)
        self.assertEqual(v["resources"], 11)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 32)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_bos_ids_and_status(self):
        self.assertEqual(len(BOS_APPS), 450)
        self.assertEqual([x.split()[0] for x in BOS_APPS], [f"BOS-{i:03d}" for i in range(1, 451)])
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 32)
        self.assertIn("BCH-28", g["proposed_extension"])
        self.assertIn("BCH-09", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_STACK), 13)
        self.assertEqual(len(KERNEL_REQUIREMENTS), 28)
        self.assertEqual(len(OVERLOOKED), 25)
        self.assertEqual(len(RESOURCES), 11)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No blockchain deployment", md)
        for token in ("BCH-01", "BCH-32", "BOS-001", "BOS-450", "Bitcoin", "Ethereum", "Nostr", "IPFS", "Blockchain-Optional Operating Mode", "Where data"):
            if token == "Where data":
                self.assertIn("Data and computation placement", md)
            else:
                self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Blockchain OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 32)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

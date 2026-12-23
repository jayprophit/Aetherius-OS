import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.quantum_os_baseline import validate, catalog, gap_summary, render_markdown, ARCH_LAYERS, PLATFORMS, UNIFIED_ENGINES, ROADMAP, PROJECT_MAPPING, RESOURCES, DESKTOP_APPS
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


class QuantumOsBaselineTests(unittest.TestCase):
    def test_validate_counts(self):
        v = validate()
        self.assertEqual(v["sections"], 30)
        self.assertEqual(v["arch_layers"], 16)
        self.assertEqual(v["unified_engines"], 15)
        self.assertEqual(v["roadmap"], 18)
        self.assertEqual(v["project_mapping"], 8)
        self.assertEqual(v["resources"], 20)

    def test_sections_reference_only(self):
        rows = catalog()
        self.assertEqual(len(rows), 30)
        for r in rows:
            self.assertFalse(r["implementation_claim"])
            self.assertIn(r["status"], {"REFERENCE_BASELINE_ONLY", "PARTIAL_LOCAL_ANALOGUE", "PROPOSED_EXTENSION"})

    def test_families_and_status(self):
        g = gap_summary()
        self.assertEqual(sum(g["by_status"].values()), 30)
        self.assertIn("QOS-26", g["proposed_extension"])
        self.assertIn("QOS-15", g["partial_local_analogue"])
        self.assertIn("not", g["note"].lower())
        self.assertEqual(len(ARCH_LAYERS), 16)
        self.assertEqual(len(PLATFORMS), 38)
        self.assertEqual(len(UNIFIED_ENGINES), 15)
        self.assertEqual(len(ROADMAP), 18)
        self.assertEqual(len(PROJECT_MAPPING), 8)
        self.assertEqual(len(RESOURCES), 20)
        self.assertGreaterEqual(len(DESKTOP_APPS), 50)

    def test_markdown_markers(self):
        md = render_markdown()
        self.assertIn("No quantum advantage", md)
        for token in ("QOS-01", "QOS-30", "QNodeOS", "Qiskit", "CUDA-Q", "LLVM IR", "NIST Post-Quantum Cryptography", "Unified Engine" if False else "Binary Engine", "Phase 18"):
            self.assertIn(token, md)

    def test_l0_seeding_blocks_release(self):
        reg = RequirementRegistry()
        for row in catalog():
            reg.add(RequirementRecord(id=row["id"], source="Quantum OS inventory reference", description=row["section"], acceptance_criteria=["to be specified"], owner=row["proposed_owner"], maturity="L0"))
        m = reg.metrics()
        self.assertEqual(m["total_requirements"], 30)
        self.assertEqual(m["independently_verified"], 0)
        self.assertFalse(reg.release_gate([r["id"] for r in catalog()])["ready"])


if __name__ == "__main__":
    unittest.main()

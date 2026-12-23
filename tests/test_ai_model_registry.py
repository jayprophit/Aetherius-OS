import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.ai_model_registry import (validate_registry, coverage_summary, get_model_type, get_paradigm,
                                     model_types, learning_paradigms, AMBIGUOUS_OWNER_TERMS, RegistryError)


class AIModelRegistryTests(unittest.TestCase):
    def test_registry_validates_and_is_broad(self):
        report = validate_registry()
        self.assertEqual(report["problems"], [])
        self.assertGreaterEqual(report["model_types"], 55)
        self.assertGreaterEqual(report["learning_paradigms"], 40)
        self.assertEqual(report["ambiguous_owner_terms"], 2)

    def test_families_cover_scope_neural_quantum_bio_agentic(self):
        summary = coverage_summary()
        for fam in ("scope", "neural", "generative", "quantum", "bio_inspired", "agentic", "systems", "perception"):
            self.assertIn(fam, summary["by_family"])
        self.assertEqual(sum(summary["by_family"].values()), summary["model_types"])
        self.assertEqual(sum(summary["by_status"].values()), summary["model_types"])
        self.assertEqual(get_model_type("narrow_ai").family, "scope")
        self.assertEqual(get_model_type("quantum_ai").status, "spec_required")
        self.assertEqual(get_model_type("general_ai").status, "spec_required")
        self.assertEqual(get_model_type("lowbit_ai").status, "simulated_mechanism")
        self.assertEqual(get_model_type("cad_gen").status, "simulated_mechanism")

    def test_learning_paradigms_and_references_resolve(self):
        p = learning_paradigms()
        for pid in ("supervised", "unsupervised", "self_supervised", "reinforcement", "active", "federated",
                    "quantization_aware", "rlhf", "quantum_variational", "neuromorphic_learning"):
            self.assertIn(pid, p)
            self.assertTrue(get_paradigm(pid).description)
        known = set(p)
        for m in model_types().values():
            for ref in m.learning:
                self.assertIn(ref, known)

    def test_ambiguous_owner_terms_are_not_invented(self):
        self.assertIn("vial learning", AMBIGUOUS_OWNER_TERMS)
        self.assertIn("no content learning", AMBIGUOUS_OWNER_TERMS)
        for item in AMBIGUOUS_OWNER_TERMS.values():
            self.assertEqual(item["status"], "SPEC_REQUIRED")
            self.assertIn("meaning", item["note"].lower())

    def test_unknown_identifiers_raise(self):
        with self.assertRaises(RegistryError):
            get_model_type("not-a-model")
        with self.assertRaises(RegistryError):
            get_paradigm("not-a-paradigm")


if __name__ == "__main__":
    unittest.main()

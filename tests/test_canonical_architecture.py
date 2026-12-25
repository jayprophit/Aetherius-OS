import copy
import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools import canonical_architecture as CA  # noqa: E402
REGISTRY_PATH = os.path.join(ROOT, "docs", "architecture", "canonical-architecture.v1.json")


class TestCanonicalArchitecture(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(REGISTRY_PATH, encoding="utf-8") as f:
            cls.base = json.load(f)

    def validate(self, doc):
        return CA.validate_registry(doc)

    def test_repository_registry_is_valid(self):
        self.assertEqual(self.validate(self.base), [])
        self.assertEqual(CA.validate_file(REGISTRY_PATH), [])

    def test_canonical_project_set_enforced_and_historical_names_not_projects(self):
        bad = copy.deepcopy(self.base)
        bad["canonical_projects"]["Poietek"] = {"responsibility": "x", "owned_components": ["x"], "depends_on": []}
        self.assertTrue(any("historical/transitional name" in e or "canonical projects must be exactly" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        del bad2["canonical_projects"]["MAT"]
        self.assertTrue(any("canonical projects must be exactly" in e for e in self.validate(bad2)))

    def test_duplicate_component_ownership_rejected(self):
        bad = copy.deepcopy(self.base)
        bad["canonical_projects"]["Agent-Bridge"]["owned_components"].append("kernel")
        self.assertTrue(any("owned by both" in e for e in self.validate(bad)))

    def test_dependency_cycle_and_unknown_dependency_rejected(self):
        bad = copy.deepcopy(self.base)
        bad["canonical_projects"]["MAT"]["depends_on"] = ["Aetherius-OS"]
        self.assertTrue(any("cycle" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["canonical_projects"]["Genesis"]["depends_on"].append("NonCanonical")
        self.assertTrue(any("depends_on must reference canonical" in e for e in self.validate(bad2)))

    def test_missing_alias_or_misplaced_owner_rejected(self):
        bad = copy.deepcopy(self.base)
        bad["historical_aliases"] = [a for a in bad["historical_aliases"] if a["historical_name"] != "Poietek"]
        self.assertTrue(any("required historical alias missing: Poietek" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        for a in bad2["historical_aliases"]:
            if a["historical_name"] == "Genesis-Model":
                a["canonical_owner"] = "MAT"
        self.assertTrue(any("component owner mismatch" in e for e in self.validate(bad2)))

    def test_all_17_legacy_layers_must_be_preserved(self):
        bad = copy.deepcopy(self.base)
        del bad["legacy_17_layer_crosswalk"]["kernel"]
        self.assertTrue(any("legacy crosswalk must preserve all 17" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["layers"] = bad2["layers"][:19]
        self.assertTrue(any("exactly 20" in e for e in self.validate(bad2)))

    def test_deployment_profiles_and_legacy_mapping_validated(self):
        bad = copy.deepcopy(self.base)
        bad["deployment_profiles"]["legacy_9"] = bad["deployment_profiles"]["legacy_9"][:-1]
        self.assertTrue(any("legacy_9 deployment profiles" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["deployment_profiles"]["legacy_to_expanded"]["mobile"] = "missing-profile"
        self.assertTrue(any("maps to unknown expanded" in e for e in self.validate(bad2)))

    def test_release_hierarchy_required(self):
        bad = copy.deepcopy(self.base)
        del bad["release_hierarchy"]["grandchild"]
        self.assertTrue(any("release_hierarchy" in e for e in self.validate(bad)))

    def test_kernel_decision_preserves_native_primary(self):
        bad = copy.deepcopy(self.base)
        bad["kernel_strategy"]["primary"] = "Linux kernel"
        self.assertTrue(any("owner-original native kernel" in e for e in self.validate(bad)))

    def test_maturity_authority_separation_and_findings(self):
        bad = copy.deepcopy(self.base)
        bad["maturity_reconciliation"]["innovation_maturity_I0_I15"] = bad["maturity_reconciliation"]["innovation_maturity_I0_I15"][:-1]
        self.assertTrue(any("I0..I15" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["findings"] = bad2["findings"][:-1]
        self.assertTrue(any("ARC-F001..ARC-F036" in e for e in self.validate(bad2)))

    def test_decentralised_fabric_is_internal_optional_and_non_mandatory(self):
        self.assertEqual(self.base["decentralised_fabric"]["canonical_owner"], "Aetherius-OS")
        self.assertFalse(self.base["decentralised_fabric"]["blockchain_mandatory"])
        bad = copy.deepcopy(self.base)
        bad["decentralised_fabric"]["blockchain_mandatory"] = True
        self.assertTrue(any("blockchain must not be mandatory" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["decentralised_fabric"]["canonical_owner"] = "Agent-Bridge"
        self.assertTrue(any("owned by Aetherius-OS" in e for e in self.validate(bad2)))

    def test_stage20_findings_layer_extensions_and_contracts(self):
        self.assertEqual(len(self.base["findings"]), 36)
        self.assertIn("L10", self.base["layer_scope_extensions"])
        self.assertEqual(len(self.base["stage20_shared_contracts"]), 12)
        bad = copy.deepcopy(self.base)
        bad["layer_scope_extensions"]["L99"] = ["invalid"]
        self.assertTrue(any("unknown layer L99" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["stage20_shared_contracts"] = bad2["stage20_shared_contracts"][:-1]
        self.assertTrue(any("stage20_shared_contracts" in e for e in self.validate(bad2)))

    def test_namespaces_and_shared_contracts_preserved(self):
        bad = copy.deepcopy(self.base)
        bad["namespaces_preserved"].remove("INF")
        self.assertTrue(any("namespaces_preserved" in e for e in self.validate(bad)))
        bad2 = copy.deepcopy(self.base)
        bad2["shared_contracts"].remove("identity")
        self.assertTrue(any("shared_contracts" in e for e in self.validate(bad2)))


if __name__ == "__main__":
    unittest.main()

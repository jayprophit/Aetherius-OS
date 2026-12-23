import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.architecture_registry import (
    ArchitectureRegistryError, validate_catalog, namespace_of, ArchitectureCrosswalk,
    LAYERS, DEPLOYMENT_PROFILES, NAMESPACE_LAYERS,
)
from tools.ecosystem_governance import RequirementRegistry, RequirementRecord


def rec(rid, maturity="L3", **kw):
    base = dict(id=rid, source="architecture", description="desc", acceptance_criteria=["ok"], owner="Aetherius-OS",
                maturity=maturity, implementation_files=["a.py"], commit_sha="abc", test_evidence=["t"])
    base.update(kw)
    return RequirementRecord(**base)


class ArchitectureRegistryTests(unittest.TestCase):
    def test_catalog_counts_and_validation(self):
        c = validate_catalog()
        self.assertEqual(c, {"layers": 17, "profiles": 9, "namespaces": 29})
        self.assertEqual(len(LAYERS), 17)
        self.assertEqual(len(DEPLOYMENT_PROFILES), 9)
        self.assertIn("authority", "authority")

    def test_namespace_to_layer_and_unknown_rejected(self):
        self.assertEqual(namespace_of("KRN-001"), "KRN")
        self.assertEqual(NAMESPACE_LAYERS["BRG"], "agent_bridge_interoperability")
        with self.assertRaises(ArchitectureRegistryError):
            namespace_of("ZZZ-001")

    def test_crosswalk_and_coverage_separate_evidence(self):
        reg = RequirementRegistry()
        reg.add(rec("KRN-001", "L3"))
        reg.add(rec("SEC-001", "L4", independent_verification=["review"]))
        reg.add(rec("GEN-001", "L5", independent_verification=["review"], integration_evidence=["int"]))
        x = ArchitectureCrosswalk(reg)
        rows = x.build()
        self.assertEqual(len(rows), 3)
        self.assertEqual(x.coverage_by_namespace()["KRN"]["verified"], 0)
        self.assertEqual(x.coverage_by_namespace()["SEC"]["verified"], 1)
        self.assertEqual(x.coverage_by_layer()["genesis_persistent_intelligence"]["verified"], 1)
        self.assertEqual(x.coverage_by_layer()["ui_ux"]["total"], 0)

    def test_uncovered_namespaces_are_explicit_and_honest(self):
        reg = RequirementRegistry()
        x = ArchitectureCrosswalk(reg)
        self.assertEqual(len(x.uncovered_namespaces()), 29)
        reg.add(rec("AI-001", "L4", independent_verification=["iv"]))
        self.assertEqual(len(x.uncovered_namespaces()), 28)
        gap = x.gaps()
        self.assertEqual(gap["registered_requirements"], 1)
        self.assertIn("not a claim", gap["note"])

    def test_owner_membership_flag(self):
        reg = RequirementRegistry()
        reg.add(rec("APP-001", owner="MysteryProject"))
        row = ArchitectureCrosswalk(reg).build()[0]
        self.assertFalse(row["owner_registered_in_authority_map"])
        self.assertEqual(row["layer"], "store_and_application_ecosystem")


if __name__ == "__main__":
    unittest.main()

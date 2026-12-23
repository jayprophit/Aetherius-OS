import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.ecosystem_governance import (
    GovernanceError, RequirementRecord, RequirementRegistry, CanonicalAuthorityRegistry,
    default_authority_registry,
)


def rec(rid="INF-001", maturity="L0", **kw):
    base = dict(id=rid, source="owner audit", description="test requirement", acceptance_criteria=["criterion"], owner="Aetherius-OS", maturity=maturity)
    base.update(kw)
    return RequirementRecord(**base)


class EcosystemGovernanceTests(unittest.TestCase):
    def test_record_ids_and_fields_required(self):
        r = RequirementRegistry({"Aetherius-OS"})
        r.add(rec())
        with self.assertRaises(GovernanceError):
            r.add(rec())
        with self.assertRaises(GovernanceError):
            r.add(rec("INF-002", description=""))
        with self.assertRaises(GovernanceError):
            r.add(rec("INF-003", acceptance_criteria=[]))
        with self.assertRaises(GovernanceError):
            r.add(rec("INF-004", owner="Unknown"))

    def test_maturity_requires_matching_evidence(self):
        r = RequirementRegistry()
        r.add(rec("L2-bad", "L2"))
        r.add(rec("L4-bad", "L4", implementation_files=["a.py"], commit_sha="abc", test_evidence=["t"]))
        r.add(rec("L5-bad", "L5", implementation_files=["a.py"], commit_sha="abc", test_evidence=["t"], independent_verification=["v"]))
        problems = r.validate()
        self.assertTrue(any("L2-bad" in p and "implementation" in p for p in problems))
        self.assertTrue(any("L4-bad" in p and "independent verification" in p for p in problems))
        self.assertTrue(any("L5-bad" in p and "integration evidence" in p for p in problems))

    def test_metrics_are_never_conflated(self):
        r = RequirementRegistry()
        r.add(rec("INF-001", "L2", implementation_files=["a.py"], commit_sha="abc"))
        r.add(rec("INF-002", "L3", implementation_files=["b.py"], commit_sha="def", test_evidence=["t.log"]))
        r.add(rec("INF-003", "L4", implementation_files=["c.py"], commit_sha="123", test_evidence=["t2.log"], independent_verification=["review"]))
        m = r.metrics()
        self.assertEqual(m["total_requirements"], 3)
        self.assertEqual(m["specified"], 3)
        self.assertEqual(m["implemented"], 3)
        self.assertEqual(m["tested"], 2)
        self.assertEqual(m["independently_verified"], 1)
        self.assertEqual(m["integrated"], 0)
        self.assertAlmostEqual(m["completion_ratio"], 1/3)
        self.assertEqual(r.validate(), [])

    def test_dependency_validation(self):
        r = RequirementRegistry()
        r.add(rec("INF-001", dependencies=["INF-999"]))
        r.add(rec("INF-002", dependencies=["INF-002"]))
        problems = r.validate()
        self.assertTrue(any("missing dependency INF-999" in p for p in problems))
        self.assertTrue(any("self dependency" in p for p in problems))

    def test_release_gate_refuses_unverified_requirements(self):
        r = RequirementRegistry()
        r.add(rec("INF-001", "L3", implementation_files=["a.py"], commit_sha="abc", test_evidence=["t"]))
        gate = r.release_gate(["INF-001", "INF-404"])
        self.assertFalse(gate["ready"])
        self.assertTrue(any("below L4" in b for b in gate["blockers"]))
        self.assertTrue(any("not registered" in b for b in gate["blockers"]))
        self.assertFalse(r.release_gate([])["ready"])
        r2 = RequirementRegistry()
        r2.add(rec("INF-010", "L4", implementation_files=["a.py"], commit_sha="abc", test_evidence=["t"], independent_verification=["v"]))
        self.assertTrue(r2.release_gate(["INF-010"])["ready"])

    def test_canonical_authority_single_owner_and_conflicts(self):
        a = default_authority_registry()
        self.assertTrue(a.authorize("Agent-Bridge", "external_actions_permissions"))
        self.assertFalse(a.authorize("Genesis-Organism", "external_actions_permissions"))
        with self.assertRaises(PermissionError):
            a.require_owner("Genesis-Organism", "external_actions_permissions")
        with self.assertRaises(GovernanceError):
            a.assign("external_actions_permissions", "Genesis-Organism")
        self.assertEqual(a.conflicts({"external_actions_permissions": "Genesis-Organism"}), ["external_actions_permissions: Agent-Bridge vs Genesis-Organism"])
        self.assertEqual(a.conflicts({"new_capability": "MAT"}), [])

    def test_invalid_maturity_and_status(self):
        r = RequirementRegistry()
        with self.assertRaises(GovernanceError):
            r.add(rec(maturity="L99"))
        with self.assertRaises(GovernanceError):
            r.add(rec(status="done"))
        with self.assertRaises(GovernanceError):
            RequirementRegistry().release_gate([], "L99")


if __name__ == "__main__":
    unittest.main()

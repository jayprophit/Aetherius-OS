"""Execution classification: domain, mechanism, qualification and authorisation
are separate facts, and hardware classifications fail closed without evidence.
"""

import json
from pathlib import Path

from aetherius_kernel import (
    COMPUTATIONAL_DOMAINS,
    EXECUTION_CLASSES,
    execution_report,
    taxonomy,
    validate_backend_record,
)
from aetherius_kernel.capabilities import capability_report
from aetherius_kernel.execution import (
    AUTHORISATION_STATES,
    LEGACY_EXECUTION_CLASSES,
    QUALIFICATION_STATUSES,
    rationalise,
)


def test_vocabulary_covers_every_proposed_classification():
    for name in (
        "NATIVE_HARDWARE",
        "SIMULATED",
        "EMULATED",
        "VIRTUALISED",
        "SOFTWARE_ACCELERATED",
        "HARDWARE_ACCELERATED",
        "REMOTE_HARDWARE",
        "DISTRIBUTED",
        "HYBRID",
        "BLOCKED_DEPENDENCY",
    ):
        assert name in EXECUTION_CLASSES
    for domain in ("BINARY", "TERNARY", "QUANTUM", "HYBRID", "LOW_BIT", "NEUROMORPHIC", "DISTRIBUTED"):
        assert domain in COMPUTATIONAL_DOMAINS
    assert "HARDWARE_QUALIFIED" in QUALIFICATION_STATUSES
    assert "INDEPENDENTLY_ACCEPTED" in QUALIFICATION_STATUSES
    assert "OWNER_AUTHORISED" in AUTHORISATION_STATES
    assert "NATIVE_HOST" in LEGACY_EXECUTION_CLASSES
    assert rationalise("NATIVE_HOST") == "SOFTWARE_ACCELERATED"
    assert rationalise("SIMULATED") == "SIMULATED"


def test_every_reported_backend_validates_cleanly():
    report = capability_report()
    assert report["execution_validation"]["valid"] is True
    assert report["execution_validation"]["problems"] == {}
    for backend in report["backends"]:
        assert validate_backend_record(backend) == [], backend["backend_id"]


def test_domain_mechanism_qualification_and_authorisation_are_separate():
    by_id = {b["backend_id"]: b for b in capability_report()["backends"]}

    remote = by_id["aetherius.quantum.remote-qpu"]
    assert remote["domain"] == "QUANTUM"
    assert remote["mechanism"] == "REMOTE_HARDWARE"
    assert remote["classification"] == "BLOCKED_DEPENDENCY"
    assert remote["qualification"] == "BLOCKED"
    assert remote["authorisation"] == "DISABLED"
    assert remote["available"] is False
    assert remote["hardware_claim"] is False

    ternary = by_id["aetherius.ternary.dual-mask"]
    assert ternary["domain"] == "TERNARY"
    assert ternary["mechanism"] == "SIMULATED"
    assert ternary["classification"] == "SIMULATED"
    assert ternary["qualification"] == "SIMULATED_TESTED"

    quantum = by_id["aetherius.quantum.statevector"]
    assert quantum["classification"] == "SIMULATED"

    binary = by_id["aetherius.binary.packed-u64"]
    assert binary["classification"] == "SOFTWARE_ACCELERATED"
    assert binary["hardware_claim"] is False

    native = by_id["aetherius.native.x86_64"]
    assert native["domain"] == "OS_KERNEL"
    assert native["classification"] == "NATIVE_HARDWARE"
    assert native["qualification"] == "HOST_TESTED"


def _future_hardware(**overrides):
    record = {
        "backend_id": "future.ternary.cpu",
        "domain": "TERNARY",
        "execution_class": "NATIVE_HARDWARE",
        "classification": "NATIVE_HARDWARE",
        "mechanism": "NATIVE_HARDWARE",
        "qualification": "HARDWARE_QUALIFIED",
        "authorisation": "OWNER_AUTHORISED",
        "hardware_claim": True,
        "available": True,
        "evidence": ["measured on named board"],
    }
    record.update(overrides)
    return record


def test_the_schema_allows_future_hardware_once_qualified():
    # The architecture is not restricted to simulation: a qualified native
    # ternary CPU or local QPU is a first-class record.
    assert validate_backend_record(_future_hardware()) == []
    local_qpu = _future_hardware(
        backend_id="future.quantum.qpu",
        domain="QUANTUM",
        classification="NATIVE_HARDWARE",
        mechanism="NATIVE_HARDWARE",
    )
    assert validate_backend_record(local_qpu) == []
    emulated = _future_hardware(
        backend_id="future.ternary.emulated",
        execution_class="EMULATED",
        classification="EMULATED",
        mechanism="EMULATED",
        qualification="EMULATED_TESTED",
        hardware_claim=False,
    )
    assert validate_backend_record(emulated) == []


def test_hardware_classifications_fail_closed_without_evidence():
    no_claim = validate_backend_record(_future_hardware(hardware_claim=False))
    assert any("without a hardware claim" in p for p in no_claim)

    not_qualified = validate_backend_record(_future_hardware(qualification="HOST_TESTED"))
    assert any("required qualification" in p for p in not_qualified)

    no_evidence = validate_backend_record(_future_hardware(evidence=[]))
    assert any("without evidence" in p for p in no_evidence)

    claimed_simulation = validate_backend_record(
        _future_hardware(
            execution_class="SIMULATED",
            classification="SIMULATED",
            mechanism="SIMULATED",
            qualification="SIMULATED_TESTED",
        )
    )
    assert any("non-hardware classification" in p for p in claimed_simulation)

    disabled_available = validate_backend_record(_future_hardware(authorisation="DISABLED"))
    assert any("cannot be available" in p for p in disabled_available)

    blocked_available = validate_backend_record(
        _future_hardware(
            execution_class="BLOCKED_DEPENDENCY",
            classification="BLOCKED_DEPENDENCY",
            qualification="BLOCKED",
            hardware_claim=False,
            available=True,
        )
    )
    assert any("BLOCKED_DEPENDENCY" in p for p in blocked_available)

    unknown_domain = validate_backend_record(_future_hardware(domain="ANALOG"))
    assert any("unknown computational domain" in p for p in unknown_domain)


def test_legacy_native_host_identifier_remains_valid():
    legacy = {
        "backend_id": "legacy.kernel",
        "domain": "BINARY",
        "execution_class": "NATIVE_HOST",
        "classification": "SOFTWARE_ACCELERATED",
        "mechanism": "SOFTWARE_ACCELERATED",
        "qualification": "HOST_TESTED",
        "authorisation": "DEFAULT",
        "hardware_claim": False,
        "available": True,
        "evidence": ["host test"],
    }
    assert validate_backend_record(legacy) == []


def test_manifest_records_the_same_separated_facts_and_taxonomy():
    manifest = json.loads((Path(__file__).resolve().parents[1] / "manifest.json").read_text())
    backends = manifest["backends"]
    assert backends["ternary"]["classification"] == "SIMULATED"
    assert backends["quantum"]["classification"] == "SIMULATED"
    assert backends["remote_qpu"]["mechanism"] == "REMOTE_HARDWARE"
    assert backends["remote_qpu"]["classification"] == "BLOCKED_DEPENDENCY"
    assert backends["remote_qpu"]["authorisation"] == "DISABLED"
    assert backends["remote_qpu"]["available"] is False
    assert manifest["execution_taxonomy"] == taxonomy()
    for name, backend in backends.items():
        assert validate_backend_record(backend) == [], name


def test_execution_report_summarises_problems_without_raising():
    report = execution_report(capability_report()["backends"])
    assert report["valid"] is True
    assert report["problems"] == {}
    broken = execution_report([{"backend_id": "x", "domain": "BINARY"}])
    assert broken["valid"] is False
    assert "x" in broken["problems"]

"""Orthogonal execution attributes (directive §2, §4).

A single classification cannot express a computation that is simultaneously
remote, distributed, hardware-accelerated and hybrid. These tests prove the
attributes are recorded independently, validated fail-closed, and that the
OS kernel scaffold distinguishes its intended native mechanism from a
demonstrated boot.
"""

import json
from pathlib import Path

from aetherius_kernel import (
    ACCELERATION_MODES,
    AVAILABILITY_STATES,
    EXECUTION_LOCATIONS,
    EXECUTION_TOPOLOGIES,
    HARDWARE_TARGETS,
    NUMERICAL_REPRESENTATIONS,
    validate_backend_record,
)
from aetherius_kernel.capabilities import capability_report
from aetherius_kernel.execution import taxonomy


def _by_id():
    return {b["backend_id"]: b for b in capability_report()["backends"]}


def test_attribute_vocabularies_cover_the_proposed_dimensions():
    for value in ("BINARY", "BALANCED_TERNARY", "INT8", "FP32", "COMPLEX_AMPLITUDE"):
        assert value in NUMERICAL_REPRESENTATIONS
    for value in ("NONE", "SOFTWARE", "HARDWARE", "HYBRID"):
        assert value in ACCELERATION_MODES
    for value in ("LOCAL", "REMOTE", "EDGE", "CLOUD", "DISTRIBUTED"):
        assert value in EXECUTION_LOCATIONS
    for value in ("INDIVIDUAL", "PARALLEL", "DISTRIBUTED", "HYBRID"):
        assert value in EXECUTION_TOPOLOGIES
    for value in ("NONE", "CPU", "GPU", "NPU", "FPGA", "QPU", "MIXED"):
        assert value in HARDWARE_TARGETS
    for value in ("AVAILABLE", "UNAVAILABLE", "BLOCKED"):
        assert value in AVAILABILITY_STATES
    attributes = taxonomy()["attributes"]
    for key in (
        "domain",
        "representation",
        "mechanism",
        "acceleration",
        "location",
        "topology",
        "hardware_target",
        "availability",
        "qualification",
        "authorisation",
    ):
        assert key in attributes


def test_every_reported_backend_records_all_attributes_and_validates():
    report = capability_report()
    assert report["execution_validation"]["valid"] is True
    for backend in report["backends"]:
        assert validate_backend_record(backend) == [], backend["backend_id"]
        for field in ("representation", "acceleration", "location", "topology", "hardware_target", "availability"):
            assert backend[field], (backend["backend_id"], field)


def test_remote_quantum_combines_orthogonal_attributes():
    remote = _by_id()["aetherius.quantum.remote-qpu"]
    assert remote["domain"] == "QUANTUM"
    assert remote["representation"] == "COMPLEX_AMPLITUDE"
    assert remote["mechanism"] == "REMOTE_HARDWARE"
    assert remote["acceleration"] == "HARDWARE"
    assert remote["location"] == "REMOTE"
    assert remote["topology"] == "DISTRIBUTED"
    assert remote["hardware_target"] == "QPU"
    assert remote["availability"] == "BLOCKED"
    assert remote["classification"] == "BLOCKED_DEPENDENCY"
    assert remote["authorisation"] == "DISABLED"


def test_simultaneous_remote_distributed_hardware_hybrid_record_is_representable():
    record = {
        "backend_id": "future.hybrid.mesh",
        "domain": "HYBRID",
        "representation": "FP16",
        "execution_class": "REMOTE_HARDWARE",
        "classification": "REMOTE_HARDWARE",
        "mechanism": "HYBRID",
        "acceleration": "HYBRID",
        "location": "DISTRIBUTED",
        "topology": "HYBRID",
        "hardware_target": "MIXED",
        "availability": "AVAILABLE",
        "qualification": "HARDWARE_QUALIFIED",
        "authorisation": "OWNER_AUTHORISED",
        "hardware_claim": True,
        "available": True,
        "evidence": ["measured workload on named nodes"],
    }
    assert validate_backend_record(record) == []


def test_unknown_attribute_values_are_rejected():
    base = {
        "backend_id": "x",
        "domain": "BINARY",
        "classification": "SIMULATED",
        "mechanism": "SIMULATED",
        "qualification": "SIMULATED_TESTED",
        "authorisation": "DEFAULT",
        "hardware_claim": False,
        "available": True,
        "evidence": ["test"],
    }
    for field, bad in (
        ("representation", "FLOAT128"),
        ("acceleration", "TURBO"),
        ("location", "MOON"),
        ("topology", "RING"),
        ("hardware_target", "WARP_CORE"),
        ("availability", "MAYBE"),
    ):
        record = dict(base)
        record[field] = bad
        problems = validate_backend_record(record)
        assert any(field in p for p in problems), (field, problems)


def test_availability_attribute_must_agree_with_available_flag():
    base = {
        "backend_id": "x",
        "domain": "BINARY",
        "classification": "SIMULATED",
        "mechanism": "SIMULATED",
        "qualification": "SIMULATED_TESTED",
        "authorisation": "DEFAULT",
        "hardware_claim": False,
        "evidence": ["test"],
    }
    assert validate_backend_record({**base, "available": True, "availability": "AVAILABLE"}) == []
    assert any("disagrees" in p for p in validate_backend_record({**base, "available": False, "availability": "AVAILABLE"}))
    assert any("disagrees" in p for p in validate_backend_record({**base, "available": True, "availability": "BLOCKED"}))


def test_kernel_scaffold_separates_intended_native_from_demonstrated_boot():
    native = _by_id()["aetherius.native.x86_64"]
    assert native["domain"] == "OS_KERNEL"
    assert native["mechanism"] == "NATIVE_HARDWARE"      # intended native mechanism
    assert native["hardware_target"] == "CPU"
    assert native["boot_qualified"] is False              # not a demonstrated boot
    assert native["qualification"] == "HOST_TESTED"
    claims = capability_report()["claims"]
    assert claims["bootable_general_purpose_os"] is False

    kernel = {
        "backend_id": "k",
        "domain": "OS_KERNEL",
        "classification": "NATIVE_HARDWARE",
        "mechanism": "NATIVE_HARDWARE",
        "hardware_target": "CPU",
        "availability": "AVAILABLE",
        "authorisation": "DEFAULT",
        "hardware_claim": True,
        "available": True,
        "evidence": ["host tests"],
    }
    # Missing boot_qualified fails closed.
    assert any("boot_qualified" in p for p in validate_backend_record({**kernel, "qualification": "HOST_TESTED"}))
    # Claiming a boot qualification while boot_qualified is false fails closed.
    assert any(
        "boot qualification is recorded" in p
        for p in validate_backend_record({**kernel, "qualification": "VM_BOOT_QUALIFIED", "boot_qualified": False})
    )
    # Claiming boot_qualified true without a boot qualification fails closed.
    assert any(
        "requires a boot or hardware qualification" in p
        for p in validate_backend_record({**kernel, "qualification": "HOST_TESTED", "boot_qualified": True})
    )
    # A demonstrated VM boot under QEMU is representable with its evidence.
    vm_boot = {
        **kernel,
        "execution_class": "VIRTUALISED",
        "classification": "VIRTUALISED",
        "hardware_claim": False,
        "qualification": "VM_BOOT_QUALIFIED",
        "boot_qualified": True,
        "evidence": ["qemu serial log + artifact sha256"],
    }
    assert validate_backend_record(vm_boot) == []


def test_manifest_records_attributes_for_every_backend():
    manifest = json.loads((Path(__file__).resolve().parents[1] / "manifest.json").read_text())
    assert manifest["execution_taxonomy"] == taxonomy()
    for name, backend in manifest["backends"].items():
        assert validate_backend_record(backend) == [], name
        for field in ("representation", "acceleration", "location", "topology", "hardware_target", "availability"):
            assert backend[field], (name, field)
    assert manifest["backends"]["native_kernel"]["boot_qualified"] is False

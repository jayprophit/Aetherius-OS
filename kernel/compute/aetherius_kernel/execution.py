"""Execution classification schema for the Aetherius compute kernel.

Four separate facts are recorded per backend, because they are not the same
thing and must never be conflated:

* ``domain``          - the computational domain (BINARY, TERNARY, QUANTUM, ...)
* ``mechanism``       - how execution is achieved (SIMULATED, NATIVE_HARDWARE, ...)
* ``qualification``   - what has actually been measured
* ``authorisation``   - whether the owner has enabled it

``execution_class`` keeps its historical meaning for compatibility; the
rationalised ``classification`` sits beside it. A legacy identifier such as
``NATIVE_HOST`` remains valid input and is mapped, never silently rewritten.

Classification is fail-closed: a hardware classification is rejected unless
the record carries a hardware claim, evidence and the qualification that goes
with it. Simulation and emulation are first-class outcomes, not a limit on the
architecture: a future native ternary CPU or local QPU joins the same schema
with ``classification="NATIVE_HARDWARE"`` and ``qualification="HARDWARE_QUALIFIED"``.
"""

from __future__ import annotations

from typing import Any, Mapping

EXECUTION_CLASSES = (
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
)

# Identifiers already written in existing manifests before this vocabulary
# existed. They stay valid on input and are mapped for reporting only.
LEGACY_EXECUTION_CLASSES = ("NATIVE_HOST",)

LEGACY_CLASSIFICATION_MAP = {
    "NATIVE_HOST": "SOFTWARE_ACCELERATED",
}

HARDWARE_CLASSES = ("NATIVE_HARDWARE", "HARDWARE_ACCELERATED", "REMOTE_HARDWARE")

COMPUTATIONAL_DOMAINS = (
    "BINARY",
    "TERNARY",
    "QUANTUM",
    "HYBRID",
    "LOW_BIT",
    "NEUROMORPHIC",
    "DISTRIBUTED",
    "OS_KERNEL",
)

QUALIFICATION_STATUSES = (
    "UNQUALIFIED",
    "HOST_TESTED",
    "SIMULATED_TESTED",
    "EMULATED_TESTED",
    "VM_BOOT_QUALIFIED",
    "HARDWARE_QUALIFIED",
    "INDEPENDENTLY_ACCEPTED",
    "BLOCKED",
)

AUTHORISATION_STATES = ("DEFAULT", "OWNER_AUTHORISED", "DISABLED", "BLOCKED")

# Orthogonal execution attributes. A single classification cannot express that
# a computation is, for example, remote + distributed + hardware-accelerated
# + hybrid at the same time; these dimensions can coexist independently.
NUMERICAL_REPRESENTATIONS = (
    "BINARY",
    "BALANCED_TERNARY",
    "INT8",
    "INT4",
    "INT2",
    "FP32",
    "FP16",
    "COMPLEX_AMPLITUDE",
    "SPIKING_EVENT",
)

ACCELERATION_MODES = ("NONE", "SOFTWARE", "HARDWARE", "HYBRID")

EXECUTION_LOCATIONS = ("LOCAL", "REMOTE", "EDGE", "CLOUD", "DISTRIBUTED")

EXECUTION_TOPOLOGIES = ("INDIVIDUAL", "PARALLEL", "DISTRIBUTED", "HYBRID")

HARDWARE_TARGETS = ("NONE", "CPU", "GPU", "NPU", "FPGA", "QPU", "MIXED")

AVAILABILITY_STATES = ("AVAILABLE", "UNAVAILABLE", "BLOCKED")

BOOT_QUALIFICATIONS = ("VM_BOOT_QUALIFIED", "HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED")

# Qualification required before a hardware classification may be recorded.
REQUIRED_QUALIFICATION = {
    "NATIVE_HARDWARE": ("HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED"),
    "HARDWARE_ACCELERATED": ("HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED"),
    "REMOTE_HARDWARE": ("HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED"),
}

# Demonstrated mechanism describes what has actually been executed: a kernel
# artifact whose host tests ran has demonstrated host-side testing, not a
# boot, and a future native ternary CPU demonstrates hardware execution only
# when it has actually run there.
DEMONSTRATED_MECHANISMS = (
    "NONE",
    "HOST_TEST_EXECUTION",
    "SIMULATION_EXECUTION",
    "EMULATION_EXECUTION",
    "VM_BOOT_EXECUTION",
    "HARDWARE_EXECUTION",
    "REMOTE_EXECUTION",
    "DISTRIBUTED_EXECUTION",
)

# Qualification lifecycle, in order. HOST_TEST_ONLY is deliberately below
# VM_BOOT_QUALIFIED: artifact availability is not execution readiness.
EXECUTION_READINESS = (
    "NOT_READY",
    "HOST_TEST_ONLY",
    "BUILD_QUALIFIED",
    "VM_BOOT_QUALIFIED",
    "VM_OPERATIONALLY_QUALIFIED",
    "HARDWARE_BOOT_QUALIFIED",
    "INDEPENDENTLY_ACCEPTED",
)


def rationalise(execution_class: str) -> str:
    """Map a legacy execution identifier onto the current vocabulary."""
    if execution_class in EXECUTION_CLASSES:
        return execution_class
    return LEGACY_CLASSIFICATION_MAP.get(execution_class, execution_class)


def taxonomy() -> dict[str, Any]:
    return {
        "schema_version": "1.1.0",
        "execution_classes": list(EXECUTION_CLASSES),
        "legacy_execution_classes": list(LEGACY_EXECUTION_CLASSES),
        "domains": list(COMPUTATIONAL_DOMAINS),
        "qualification": list(QUALIFICATION_STATUSES),
        "authorisation": list(AUTHORISATION_STATES),
        "hardware_classes": list(HARDWARE_CLASSES),
        "hardware_required_qualification": {
            key: list(value) for key, value in REQUIRED_QUALIFICATION.items()
        },
        "demonstrated_mechanisms": list(DEMONSTRATED_MECHANISMS),
        "execution_readiness": list(EXECUTION_READINESS),
        "attributes": {
            "domain": list(COMPUTATIONAL_DOMAINS),
            "representation": list(NUMERICAL_REPRESENTATIONS),
            "mechanism": list(EXECUTION_CLASSES),
            "intended_mechanism": list(EXECUTION_CLASSES),
            "demonstrated_mechanism": list(DEMONSTRATED_MECHANISMS),
            "acceleration": list(ACCELERATION_MODES),
            "location": list(EXECUTION_LOCATIONS),
            "topology": list(EXECUTION_TOPOLOGIES),
            "hardware_target": list(HARDWARE_TARGETS),
            "availability": list(AVAILABILITY_STATES),
            "qualification": list(QUALIFICATION_STATUSES),
            "authorisation": list(AUTHORISATION_STATES),
            "execution_readiness": list(EXECUTION_READINESS),
        },
    }


def validate_backend_record(record: Mapping[str, Any]) -> list[str]:
    """Return the schema problems for one backend record; ``[]`` means valid."""
    problems: list[str] = []
    domain = record.get("domain")
    if domain not in COMPUTATIONAL_DOMAINS:
        problems.append(f"unknown computational domain: {domain!r}")

    # ``execution_class`` is a legacy identifier and is OPTIONAL: records
    # written after taxonomy 1.0 may rely on ``classification`` alone. When it
    # is present it must be a known class or a known legacy class.
    legacy = record.get("execution_class")
    if legacy is not None and legacy not in EXECUTION_CLASSES and legacy not in LEGACY_EXECUTION_CLASSES:
        problems.append(f"unknown execution_class: {legacy!r}")

    classification = record.get("classification")
    if classification not in EXECUTION_CLASSES:
        problems.append(f"unknown classification: {classification!r}")

    mechanism = record.get("mechanism")
    if mechanism not in EXECUTION_CLASSES:
        problems.append(f"unknown mechanism: {mechanism!r}")

    qualification = record.get("qualification")
    if qualification not in QUALIFICATION_STATUSES:
        problems.append(f"unknown qualification: {qualification!r}")

    authorisation = record.get("authorisation")
    if authorisation not in AUTHORISATION_STATES:
        problems.append(f"unknown authorisation: {authorisation!r}")

    available = bool(record.get("available"))
    hardware_claim = bool(record.get("hardware_claim", False))
    evidence = record.get("evidence") or []

    # A host-tested OS kernel scaffold has an *intended* native mechanism and
    # a host-test-only demonstrated mechanism. It is not a hardware claim and
    # not a boot, so the generic hardware-qualification rule does not apply;
    # boot_qualified must be explicitly false (checked below for OS_KERNEL).
    unqualified_kernel_scaffold = (
        domain == "OS_KERNEL"
        and classification == "NATIVE_HARDWARE"
        and hardware_claim is False
        and record.get("boot_qualified") is False
        and qualification == "HOST_TESTED"
    )
    if classification in HARDWARE_CLASSES and not unqualified_kernel_scaffold:
        if not hardware_claim:
            problems.append(f"hardware classification {classification} recorded without a hardware claim")
        allowed = REQUIRED_QUALIFICATION.get(classification, ())
        if qualification not in allowed:
            problems.append(f"hardware classification {classification} without required qualification")
        if not evidence:
            problems.append(f"hardware classification {classification} recorded without evidence")

    if classification == "BLOCKED_DEPENDENCY" and available:
        problems.append("a BLOCKED_DEPENDENCY backend cannot be available")

    if authorisation in ("DISABLED", "BLOCKED"):
        if available:
            problems.append(f"an {authorisation} backend cannot be available")
        if classification in HARDWARE_CLASSES:
            problems.append(f"an {authorisation} backend cannot claim hardware classification")

    if hardware_claim and classification not in HARDWARE_CLASSES:
        problems.append(f"hardware claim recorded for a non-hardware classification {classification}")

    # Orthogonal attributes: optional on legacy records, validated when present.
    for field, allowed in (
        ("representation", NUMERICAL_REPRESENTATIONS),
        ("acceleration", ACCELERATION_MODES),
        ("location", EXECUTION_LOCATIONS),
        ("topology", EXECUTION_TOPOLOGIES),
        ("hardware_target", HARDWARE_TARGETS),
        ("availability", AVAILABILITY_STATES),
    ):
        value = record.get(field)
        if value is not None and value not in allowed:
            problems.append(f"unknown {field}: {value!r}")

    intended = record.get("intended_mechanism")
    if intended and intended not in EXECUTION_CLASSES:
        problems.append(f"unknown intended_mechanism: {intended!r}")
    demonstrated = record.get("demonstrated_mechanism")
    if demonstrated and demonstrated not in DEMONSTRATED_MECHANISMS:
        problems.append(f"unknown demonstrated_mechanism: {demonstrated!r}")
    readiness = record.get("execution_readiness")
    if readiness and readiness not in EXECUTION_READINESS:
        problems.append(f"unknown execution_readiness: {readiness!r}")
    artifact_available = record.get("artifact_available")
    if artifact_available is not None and not isinstance(artifact_available, bool):
        problems.append("artifact_available must be a boolean")

    availability = record.get("availability")
    if availability == "AVAILABLE" and not available:
        problems.append("availability AVAILABLE disagrees with available=False")
    if availability in ("UNAVAILABLE", "BLOCKED") and available:
        problems.append(f"availability {availability} disagrees with available=True")

    # An OS kernel record distinguishes its intended native mechanism from a
    # demonstrated boot: host-tested scaffolding is boot_qualified=False.
    if domain == "OS_KERNEL":
        boot_qualified = record.get("boot_qualified")
        if not isinstance(boot_qualified, bool):
            problems.append("an OS_KERNEL record must state boot_qualified true or false")
        elif boot_qualified:
            if qualification not in BOOT_QUALIFICATIONS:
                problems.append("boot_qualified requires a boot or hardware qualification")
            if not evidence:
                problems.append("boot_qualified requires boot evidence")
        elif qualification in BOOT_QUALIFICATIONS:
            problems.append("boot_qualified is false but a boot qualification is recorded")

    return problems


def execution_report(records: list[Mapping[str, Any]]) -> dict[str, Any]:
    """Validate every record and summarise the taxonomy. Never raises."""
    problems = {
        str(record.get("backend_id", f"backend_{index}")): validate_backend_record(record)
        for index, record in enumerate(records)
    }
    invalid = {key: value for key, value in problems.items() if value}
    return {
        "schema_version": "1.0.0",
        "valid": not invalid,
        "problems": invalid,
        "taxonomy": taxonomy(),
    }

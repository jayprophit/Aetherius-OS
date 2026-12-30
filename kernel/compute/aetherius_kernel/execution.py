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

# Qualification required before a hardware classification may be recorded.
REQUIRED_QUALIFICATION = {
    "NATIVE_HARDWARE": ("HOST_TESTED", "HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED"),
    "HARDWARE_ACCELERATED": ("HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED"),
    "REMOTE_HARDWARE": ("HARDWARE_QUALIFIED", "INDEPENDENTLY_ACCEPTED"),
}


def rationalise(execution_class: str) -> str:
    """Map a legacy execution identifier onto the current vocabulary."""
    if execution_class in EXECUTION_CLASSES:
        return execution_class
    return LEGACY_CLASSIFICATION_MAP.get(execution_class, execution_class)


def taxonomy() -> dict[str, Any]:
    return {
        "schema_version": "1.0.0",
        "execution_classes": list(EXECUTION_CLASSES),
        "legacy_execution_classes": list(LEGACY_EXECUTION_CLASSES),
        "domains": list(COMPUTATIONAL_DOMAINS),
        "qualification": list(QUALIFICATION_STATUSES),
        "authorisation": list(AUTHORISATION_STATES),
        "hardware_classes": list(HARDWARE_CLASSES),
        "hardware_required_qualification": {
            key: list(value) for key, value in REQUIRED_QUALIFICATION.items()
        },
    }


def validate_backend_record(record: Mapping[str, Any]) -> list[str]:
    """Return the schema problems for one backend record; ``[]`` means valid."""
    problems: list[str] = []
    domain = record.get("domain")
    if domain not in COMPUTATIONAL_DOMAINS:
        problems.append(f"unknown computational domain: {domain!r}")

    legacy = record.get("execution_class")
    if legacy not in EXECUTION_CLASSES and legacy not in LEGACY_EXECUTION_CLASSES:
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

    if classification in HARDWARE_CLASSES:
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

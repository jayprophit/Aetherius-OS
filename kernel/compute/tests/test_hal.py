from aetherius_kernel.capabilities import capability_report
from aetherius_kernel.hal import backend_status, platform_preflight


def test_no_phantom_hardware_claims():
    report = platform_preflight()
    claims = report["hardware_claims"]
    assert report["no_phantom_hardware"] is True
    assert claims["ternary_hardware"] is False
    assert claims["quantum_hardware"] is False
    assert claims["binary_custom_isa"] is False
    assert claims["gpu_accelerator"] is False
    assert claims["npu"] is False


def test_every_reported_backend_matches_capability_report():
    report = platform_preflight()
    caps = {b["backend_id"] for b in capability_report()["backends"]}
    available = set(report["available_backends"])
    blocked = set(report["blocked_backends"])
    assert available | blocked == caps
    assert available & blocked == set()
    assert "aetherius.quantum.remote-qpu" in blocked
    assert "aetherius.binary.packed-u64" in available


def test_architecture_preflight_labels_without_device_claims():
    arm = platform_preflight(architecture="aarch64", system="Linux")
    assert arm["host"]["architecture"] == "aarch64"
    assert arm["architecture_supported"] is True
    assert arm["no_phantom_hardware"] is True
    unknown = platform_preflight(architecture="mystery-cpu", system="None")
    assert unknown["architecture_supported"] is False
    assert unknown["no_phantom_hardware"] is True


def test_backend_lookup_and_unknown_rejected():
    status = backend_status("aetherius.ternary.dual-mask")
    assert status["execution_class"] == "SIMULATED"
    assert status["available"] is True
    try:
        backend_status("aetherius.phantom.npu")
    except KeyError as exc:
        assert "unknown backend" in str(exc)
    else:
        raise AssertionError("unknown backend must fail closed")

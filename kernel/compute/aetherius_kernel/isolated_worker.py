"""Bounded Linux subprocess execution for trusted, built-in compute kernels.

No arbitrary commands, dynamically supplied Python, network providers or plugin
imports. The worker uses the same installed kernel and its reference validators.
Process isolation here means a separately killable process with OS resource
limits, not a privilege, filesystem or hostile-code sandbox.
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import time

SCHEMA = "aetherius.compute-worker/v1"
# The IDs are internal fixed dispatch targets, not caller-selected executables.
BACKENDS = {
    "binary.isolated-linux": ("binary.generic-host", "binary", ("dot", "linear"), "native_host"),
    "ternary.isolated-linux": ("ternary.simulated-bitpack", "ternary", ("dot", "linear"), "simulated"),
    "quantum.isolated-linux": ("quantum.local-statevector", "quantum", ("run",), "simulated"),
}
CODE_FILES = ("isolated_worker.py", "bridge.py", "dispatch.py", "binary.py", "ternary.py",
              "quantum.py", "capabilities.py", "__init__.py")
MAX_ENVELOPE_OVERHEAD = 512


def available():
    if sys.platform != "linux":
        return False
    try:
        import resource
        return all(hasattr(resource, attr) for attr in
                   ("RLIMIT_AS", "RLIMIT_CPU", "RLIMIT_FSIZE", "RLIMIT_CORE"))
    except ImportError:
        return False


def implementation_digest():
    """Bind the worker and its built-in executor/validator module bytes."""
    base = Path(__file__).resolve().parent
    h = hashlib.sha256()
    for name in CODE_FILES:
        raw = (base / name).read_bytes()
        h.update(name.encode("ascii") + b"\0" + hashlib.sha256(raw).digest())
    return "sha256:" + h.hexdigest()


def _json_bytes(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=False, allow_nan=False).encode("utf-8")


def _decode(raw):
    def unique_pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("duplicate object key")
            result[key] = value
        return result

    def reject_constant(_):
        raise ValueError("nonfinite JSON number")

    return json.loads(raw, object_pairs_hook=unique_pairs, parse_constant=reject_constant)


def _kill_and_reap(proc):
    # The fixed worker has no subprocess operations. Kill its process group
    # defensively as well, then reap the direct process before returning.
    try:
        os.killpg(proc.pid, signal.SIGKILL)
    except ProcessLookupError:
        pass
    proc.wait()


def execute(task, backend_id, *, timeout_s, memory_bytes, max_result_bytes,
            max_payload_bytes, cancel_event=None, expected_digest=None):
    """Execute only a fixed local backend; never silently fall back to a thread."""
    from .bridge import ExecutionFailed, ResourceLimit, _canonical
    deadline = time.monotonic() + timeout_s
    if not available() or backend_id not in BACKENDS:
        raise ExecutionFailed("bounded worker unavailable")
    if expected_digest != implementation_digest():
        raise ExecutionFailed("bounded worker implementation changed")
    request = _canonical({"schema": SCHEMA, "backend_id": backend_id,
                          "task": {"task_id": task.task_id, "domain": task.domain,
                                   "operation": task.operation, "payload": task.payload,
                                   "constraints": task.constraints}})
    # Bound the whole wire request, not only the task payload. A task can also
    # contain a long identifier or long constraint list.
    if len(request) > max_payload_bytes + 4096:
        raise ResourceLimit("bounded worker request exceeds wire limit")
    request_digest = hashlib.sha256(request).hexdigest()
    output_limit = max_result_bytes + MAX_ENVELOPE_OVERHEAD
    with tempfile.TemporaryDirectory(prefix="aetherius-compute-") as temp:
        root = Path(temp)
        request_file, response_file = root / "request.json", root / "response.json"
        request_file.write_bytes(request)
        # Do not inherit service credentials or Python injection variables.
        # Restrict NumPy/BLAS to one thread before importing it in the worker.
        env = {
            "OPENBLAS_NUM_THREADS": "1", "OMP_NUM_THREADS": "1",
            "MKL_NUM_THREADS": "1", "BLIS_NUM_THREADS": "1",
            "NUMEXPR_NUM_THREADS": "1", "LC_ALL": "C.UTF-8",
        }
        if cancel_event is not None and cancel_event.is_set():
            raise ExecutionFailed("bounded worker execution cancelled")
        if time.monotonic() >= deadline:
            raise ExecutionFailed("bounded worker execution timed out")
        try:
            proc = subprocess.Popen(
                [sys.executable, "-I", str(Path(__file__).resolve()),
                 str(request_file), str(response_file), str(memory_bytes),
                 str(max_result_bytes), str(max_payload_bytes + 4096),
                 str(max(1, math.ceil(timeout_s)))],
                cwd=temp, env=env, stdin=subprocess.DEVNULL,
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                close_fds=True, start_new_session=True,
            )
        except (OSError, ValueError):
            raise ExecutionFailed("bounded worker launch failed") from None
        try:
            while proc.poll() is None:
                if cancel_event is not None and cancel_event.is_set():
                    raise ExecutionFailed("bounded worker execution cancelled")
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise ExecutionFailed("bounded worker execution timed out")
                try:
                    proc.wait(timeout=min(remaining, 0.02))
                except subprocess.TimeoutExpired:
                    continue
            # Late exit/result never overrides a deadline or cancellation.
            if cancel_event is not None and cancel_event.is_set():
                raise ExecutionFailed("bounded worker execution cancelled")
            if time.monotonic() >= deadline:
                raise ExecutionFailed("bounded worker execution timed out")
            if proc.returncode == 3 or proc.returncode in (-signal.SIGXFSZ, -signal.SIGXCPU):
                raise ResourceLimit("bounded worker resource ceiling reached")
            if proc.returncode != 0:
                raise ExecutionFailed("bounded worker failed")
            try:
                with response_file.open("rb") as stream:
                    response = stream.read(output_limit + 1)
                if len(response) > output_limit:
                    raise ResourceLimit("bounded worker output exceeds wire limit")
                envelope = _decode(response)
                if (not isinstance(envelope, dict)
                        or set(envelope) != {"schema", "request_sha256", "result"}
                        or envelope["schema"] != SCHEMA
                        or envelope["request_sha256"] != request_digest):
                    raise ValueError("bad response binding")
                if len(_json_bytes(envelope["result"])) > max_result_bytes:
                    raise ResourceLimit("bounded worker result exceeds limit")
                if expected_digest != implementation_digest():
                    raise ValueError("worker implementation changed")
                if time.monotonic() >= deadline:
                    raise ExecutionFailed("bounded worker execution timed out")
                if cancel_event is not None and cancel_event.is_set():
                    raise ExecutionFailed("bounded worker execution cancelled")
                return envelope["result"]
            except (ValueError, OSError, RecursionError, TypeError):
                raise ExecutionFailed("bounded worker invalid response") from None
        finally:
            if proc.poll() is None:
                _kill_and_reap(proc)


def _set_limits(memory_bytes, result_bytes, cpu_seconds):
    import resource
    # Do not loosen a stricter inherited hard limit. Failure to apply any
    # limit prevents all backend imports and execution.
    for kind, requested in (
        (resource.RLIMIT_AS, memory_bytes),
        (resource.RLIMIT_FSIZE, result_bytes + MAX_ENVELOPE_OVERHEAD),
        (resource.RLIMIT_CPU, cpu_seconds),
        (resource.RLIMIT_CORE, 0),
    ):
        _, hard = resource.getrlimit(kind)
        limit = requested if hard == resource.RLIM_INFINITY else min(requested, hard)
        resource.setrlimit(kind, (limit, limit))


def _child_main(argv):
    if len(argv) != 6 or not available():
        return 2
    try:
        request_path, response_path = Path(argv[0]), Path(argv[1])
        memory_bytes, result_bytes, request_bytes, cpu_seconds = map(int, argv[2:])
        if min(memory_bytes, result_bytes, request_bytes, cpu_seconds) <= 0:
            return 2
        _set_limits(memory_bytes, result_bytes, cpu_seconds)
        with request_path.open("rb") as stream:
            raw = stream.read(request_bytes + 1)
        if len(raw) > request_bytes:
            return 3
        doc = _decode(raw)
        if set(doc) != {"schema", "backend_id", "task"} or doc["schema"] != SCHEMA:
            return 2
        backend = BACKENDS.get(doc["backend_id"])
        if backend is None:
            return 2
        # -I prevents user-site/PYTHONPATH injection; only the fixed package
        # location is added. Resource limits precede numpy and kernel imports.
        sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
        from aetherius_kernel.bridge import ComputeTask, default_backends, _json_value
        task = ComputeTask(**doc["task"])
        original_id, domain, operations, _ = backend
        if task.domain != domain or task.operation not in operations:
            return 2
        if domain == "quantum":
            # Reference validator is explicitly bounded to ten qubits.
            program = task.payload.get("program")
            if not isinstance(program, dict) or not isinstance(program.get("n_qubits"), int) or not 1 <= program["n_qubits"] <= 10:
                return 2
            # The fixed backend advertises deterministic seeded simulation.
            if task.payload.get("shots", 0) and task.payload.get("seed", 85) is None:
                return 2
        for spec, executor, validator in default_backends():
            if spec.backend_id == original_id:
                result = executor(task)
                if validator(task, result) is not True:
                    return 2
                result = _json_value(result)
                if len(_json_bytes(result)) > result_bytes:
                    return 3
                response = _json_bytes({"schema": SCHEMA,
                                        "request_sha256": hashlib.sha256(raw).hexdigest(),
                                        "result": result})
                if len(response) > result_bytes + MAX_ENVELOPE_OVERHEAD:
                    return 3
                with response_path.open("xb") as stream:
                    stream.write(response)
                return 0
        return 2
    except (MemoryError, OverflowError):
        return 3
    except Exception:
        return 2


if __name__ == "__main__":
    sys.exit(_child_main(sys.argv[1:]))

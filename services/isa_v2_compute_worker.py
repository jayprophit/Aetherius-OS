"""Aetherius OS ISA v2 virtual ternary compute worker (stdlib, software emulation).

Connects the ISA v2 ternary execution surface to Aetherius OS compute-worker
request/completion contracts while preserving execution categories:
this backend is explicitly SIMULATED / software emulation, never physical
ternary hardware.

Contract fields mirror native/kernel/include/aether/compute.h:
ABI version 1, task/owner IDs, domains, operations, states, fencing tokens,
sequence numbers, payload/result limits, cancellation and crash recovery.
"""
from __future__ import annotations

import random

ABI_VERSION = 1
MAX_TASKS = 16
MAX_PAYLOAD = 65536
MAX_RESULT = 65536
MAX_COST = 1_000_000
MAX_TIMEOUT_MS = 3_600_000
MAX_DEVICES = 3

DOMAIN_BINARY = 1
DOMAIN_TERNARY = 2
DOMAIN_QUANTUM = 3

OP_DOT = 0x1
OP_LINEAR = 0x2
OP_RUN = 0x4

FLAG_DETERMINISTIC = 0x1
FLAG_PACKED = 0x2
FLAG_SIMULATED = 0x4
KNOWN_FLAGS = FLAG_DETERMINISTIC | FLAG_PACKED | FLAG_SIMULATED

STATE_QUEUED = 0
STATE_RUNNING = 1
STATE_COMPLETED = 2
STATE_FAILED = 3
STATE_CANCELLED = 4

SCOPE_NATIVE_HOST = 1
SCOPE_SIMULATED = 2

ERROR_CODES = {
    "EDENIED": -13, "EFAULT": -14, "EINVAL": -22, "ENOTSUP": -95,
    "EOVERFLOW": -75, "EBUSY": -16, "ENOSPC": -28, "ENOENT": -2,
    "EIO": -5, "EAGAIN": -11, "EPROTO": -71,
}


class ComputeError(ValueError):
    def __init__(self, message, code="EINVAL"):
        super().__init__(message)
        self.code = code
        self.errno = ERROR_CODES.get(code, ERROR_CODES["EINVAL"])


def validate_ternary(vec):
    out = []
    for t in vec:
        if not isinstance(t, int) or isinstance(t, bool) or t not in (-1, 0, 1):
            raise ComputeError("ternary domain is {-1, 0, +1}")
        out.append(t)
    return out


def pack_ternary(vec):
    """Pack [-1,0,+1] vector into (pos_int, neg_int, K)."""
    vals = validate_ternary(vec)
    pos = neg = 0
    for i, t in enumerate(vals):
        if t == 1:
            pos |= 1 << i
        elif t == -1:
            neg |= 1 << i
    if pos & neg:
        raise ComputeError("pos & neg overlap")
    return pos, neg, len(vals)


def ternary_dot_packed(wp: int, wn: int, ap: int, an: int, K: int) -> int:
    if wp & wn or ap & an:
        raise ComputeError("pos & neg overlap")
    mask = (1 << K) - 1 if K > 0 else 0
    wp &= mask; wn &= mask; ap &= mask; an &= mask
    return ((wp & ap).bit_count() + (wn & an).bit_count()
            - (wp & an).bit_count() - (wn & ap).bit_count())


def ternary_dot(w, a) -> int:
    wp, wn, K = pack_ternary(w)
    ap, an, Ka = pack_ternary(a)
    if K != Ka:
        raise ComputeError("vector length mismatch")
    return ternary_dot_packed(wp, wn, ap, an, K)


def ternary_linear(matrix, vector) -> list:
    if not isinstance(matrix, list) or not matrix:
        raise ComputeError("matrix must be non-empty list")
    return [ternary_dot(row, vector) for row in matrix]


class TernaryIsaV2Worker:
    """Software-defined ISA v2 ternary compute worker with kernel-style lifecycle."""

    def __init__(self, backend_id="ternary_isa_v2_worker0"):
        self.backend_id = backend_id
        self.slots = {}
        self.next_sequence = 1

    def backend_descriptor(self):
        return {
            "size": 64, "abi_version": ABI_VERSION,
            "backend_id": self.backend_id,
            "domain": DOMAIN_TERNARY,
            "operations_mask": OP_DOT | OP_LINEAR,
            "scope": SCOPE_SIMULATED,
            "flags": FLAG_DETERMINISTIC | FLAG_PACKED | FLAG_SIMULATED,
            "max_payload_bytes": MAX_PAYLOAD, "cost_units": 1,
            "physicality": "SIMULATED_SOFTWARE",
            "physical_hardware": False,
            "execution_kind": "software_emulation",
            "isa": "ISA-v2-ternary-virtual-worker",
        }

    def discover(self):
        return [self.backend_descriptor()]

    def _validate_request(self, request):
        if not isinstance(request, dict):
            raise ComputeError("request must be object", "EPROTO")
        if request.get("abi_version", ABI_VERSION) != ABI_VERSION:
            raise ComputeError("unsupported ABI version", "EPROTO")
        size = request.get("size", 64)
        if size != 64:
            raise ComputeError("invalid request size", "EPROTO")
        task_id = request.get("task_id")
        owner_id = request.get("owner_id")
        if not isinstance(task_id, int) or task_id <= 0 or not isinstance(owner_id, int) or owner_id <= 0:
            raise ComputeError("task_id and owner_id must be positive integers")
        if request.get("domain") != DOMAIN_TERNARY:
            raise ComputeError("worker supports TERNARY domain only", "ENOTSUP")
        if request.get("operation") not in (OP_DOT, OP_LINEAR):
            raise ComputeError("unsupported ternary operation", "ENOTSUP")
        payload_length = request.get("payload_length", 0)
        result_capacity = request.get("result_capacity", 0)
        if not isinstance(payload_length, int) or payload_length < 0 or payload_length > MAX_PAYLOAD:
            raise ComputeError("payload_length out of bounds", "EOVERFLOW")
        if not isinstance(result_capacity, int) or result_capacity < 0 or result_capacity > MAX_RESULT:
            raise ComputeError("result_capacity out of bounds", "EOVERFLOW")
        timeout_ms = request.get("timeout_ms", 1000)
        if not isinstance(timeout_ms, int) or not (0 < timeout_ms <= MAX_TIMEOUT_MS):
            raise ComputeError("timeout_ms invalid")
        cost = request.get("cost_units", 1)
        if not isinstance(cost, int) or not (0 < cost <= MAX_COST):
            raise ComputeError("cost_units invalid")
        flags = request.get("flags", 0)
        if not isinstance(flags, int) or (flags & ~KNOWN_FLAGS) != 0:
            raise ComputeError("unknown flags")
        return request

    def submit(self, request):
        req = self._validate_request(request)
        task_id = req["task_id"]
        if task_id in self.slots:
            raise ComputeError("duplicate task_id", "EBUSY")
        if len(self.slots) >= MAX_TASKS:
            raise ComputeError("compute slot limit reached", "ENOSPC")
        seq = self.next_sequence
        self.next_sequence += 1
        fence = 0xA37E000000000000 | seq
        completion = {
            "size": 64, "abi_version": ABI_VERSION,
            "task_id": task_id, "owner_id": req["owner_id"],
            "domain": req["domain"], "operation": req["operation"],
            "state": STATE_QUEUED, "error_code": 0,
            "fence_token": fence, "sequence": seq, "result_length": 0,
        }
        self.slots[task_id] = {"request": req, "completion": completion, "result": None}
        return dict(completion)

    def poll(self, task_id):
        if task_id not in self.slots:
            raise ComputeError("unknown task_id", "ENOENT")
        return dict(self.slots[task_id]["completion"])

    def next_task(self):
        queued = [(s["completion"]["sequence"], tid) for tid, s in self.slots.items()
                  if s["completion"]["state"] == STATE_QUEUED]
        if not queued:
            return None
        _, tid = min(queued)
        self.slots[tid]["completion"]["state"] = STATE_RUNNING
        return tid

    def complete(self, task_id, fence_token, target_state, result_length=0, error_code=0, result=None):
        if task_id not in self.slots:
            raise ComputeError("unknown task_id", "ENOENT")
        comp = self.slots[task_id]["completion"]
        if comp["fence_token"] != fence_token:
            raise ComputeError("fence token mismatch", "EDENIED")
        if comp["state"] != STATE_RUNNING:
            raise ComputeError("task is not running", "EBUSY")
        if target_state not in (STATE_COMPLETED, STATE_FAILED):
            raise ComputeError("invalid completion state")
        if not (0 <= result_length <= MAX_RESULT):
            raise ComputeError("result length overflow", "EOVERFLOW")
        if target_state == STATE_COMPLETED and error_code != 0:
            raise ComputeError("completed task cannot carry error_code")
        if target_state == STATE_FAILED and error_code == 0:
            raise ComputeError("failed task requires error_code")
        comp["state"] = target_state
        comp["error_code"] = error_code
        comp["result_length"] = result_length
        self.slots[task_id]["result"] = result
        return dict(comp)

    def cancel(self, task_id, fence_token):
        if task_id not in self.slots:
            raise ComputeError("unknown task_id", "ENOENT")
        comp = self.slots[task_id]["completion"]
        if comp["fence_token"] != fence_token:
            raise ComputeError("fence token mismatch", "EDENIED")
        if comp["state"] == STATE_CANCELLED:
            return dict(comp)
        if comp["state"] not in (STATE_QUEUED, STATE_RUNNING):
            raise ComputeError("cannot cancel completed/failed task", "EBUSY")
        comp["state"] = STATE_CANCELLED
        comp["error_code"] = 0
        comp["result_length"] = 0
        return dict(comp)

    def recover(self, owner_filter=0):
        recovered = 0
        for slot in self.slots.values():
            comp = slot["completion"]
            if comp["state"] == STATE_RUNNING and (owner_filter == 0 or comp["owner_id"] == owner_filter):
                comp["state"] = STATE_FAILED
                comp["error_code"] = ERROR_CODES["EIO"]
                comp["result_length"] = 0
                recovered += 1
        return recovered

    def compute_payload(self, request):
        payload = request.get("payload")
        if not isinstance(payload, dict):
            raise ComputeError("payload object required")
        op = request["operation"]
        if op == OP_DOT:
            if "weight_pos" in payload:
                K = payload.get("K")
                wp = payload["weight_pos"]; wn = payload["weight_neg"]
                ap = payload["act_pos"]; an = payload["act_neg"]
                if not all(isinstance(x, int) and x >= 0 for x in (wp, wn, ap, an)) or not isinstance(K, int) or K < 0:
                    raise ComputeError("packed masks require non-negative ints and K")
                value = ternary_dot_packed(wp, wn, ap, an, K)
            else:
                value = ternary_dot(payload.get("weight"), payload.get("activation"))
            return {"value": value}, False
        if op == OP_LINEAR:
            matrix = payload.get("matrix")
            vector = payload.get("vector")
            if not isinstance(matrix, list) or not matrix or len(matrix) > 4096:
                raise ComputeError("matrix required (max 4096 rows)")
            if any(any(not isinstance(t, int) or isinstance(t, bool) or t not in (-1, 0, 1) for t in row) for row in matrix):
                raise ComputeError("ternary domain is {-1, 0, +1}")
            values = ternary_linear(matrix, vector)
            packed = any("weight_pos" in request for _ in [0])
            return {"values": values}, packed
        raise ComputeError("unsupported operation", "ENOTSUP")

    def execute(self, request):
        """Submit, dequeue, compute in software emulation, complete and return evidence."""
        comp0 = self.submit(request)
        tid = self.next_task()
        if tid != request["task_id"]:
            assert tid is not None
            self.cancel(tid, self.poll(tid)["fence_token"])
            tid = request["task_id"]
        comp = self.poll(tid)
        try:
            result, packed = self.compute_payload(request)
            result["execution_kind"] = "software_emulation"
            result["physical_hardware"] = False
            result["isa"] = "ISA-v2-ternary-virtual-worker"
            result_len = len(str(result)) % (MAX_RESULT + 1)
            done = self.complete(tid, comp["fence_token"], STATE_COMPLETED,
                                 result_length=result_len, result=result)
            return {"completion": done, "result": result,
                    "scope": "SIMULATED_SOFTWARE", "physical_hardware": False}
        except ComputeError as e:
            done = self.complete(tid, comp["fence_token"], STATE_FAILED,
                                 error_code=e.errno, result_length=0)
            return {"completion": done, "result": None, "error": str(e),
                    "scope": "SIMULATED_SOFTWARE", "physical_hardware": False}

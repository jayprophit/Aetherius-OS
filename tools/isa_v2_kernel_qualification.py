#!/usr/bin/env python3
"""Qualify native kernel compute syscalls bridged to the ISA v2 ternary worker.

Runs a compiled host harness around the real native kernel compute.c/syscall.c.
The ternary payload executes in the Python software-emulated ISA v2 worker;
no physical ternary/quantum hardware is claimed.
"""
from __future__ import annotations
import argparse, json, subprocess, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from services.isa_v2_compute_worker import (TernaryIsaV2Worker, DOMAIN_TERNARY, OP_DOT,
    FLAG_DETERMINISTIC, STATE_QUEUED, STATE_RUNNING, STATE_COMPLETED, STATE_FAILED,
    STATE_CANCELLED, ERROR_CODES)

KERNEL_EIO = -8  # native/kernel/include/aether/syscall.h AETHER_EIO

class Bridge:
    def __init__(self, binary):
        self.p = subprocess.Popen([str(binary)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, text=True, bufsize=1)
    def cmd(self, line):
        self.p.stdin.write(line + "\n"); self.p.stdin.flush()
        out = self.p.stdout.readline().strip()
        if not out:
            raise RuntimeError("bridge closed: " + self.p.stderr.read()[:300])
        return out, out.split()
    def close(self):
        try: self.cmd("QUIT")
        finally:
            self.p.terminate()
            try: self.p.wait(timeout=3)
            except Exception: self.p.kill()

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--bridge", required=True); ap.add_argument("--out", required=True)
    args = ap.parse_args(); checks = {}; steps = []; polls = {}
    b = Bridge(args.bridge)
    b.close()
    b = Bridge(args.bridge)
    try:
        b.p.stdin.write("DISCOVER\n"); b.p.stdin.flush()
        head = b.p.stdout.readline().split()
        checks["discover_kernel_backends"] = head[:2] == ["DISCOVER", "3"]
        descs = []
        for _ in range(3):
            d = b.p.stdout.readline().split()
            descs.append(d[1:])
        ternary = [d for d in descs if d and int(d[0]) == DOMAIN_TERNARY]
        checks["ternary_descriptor_simulated"] = bool(ternary and int(ternary[0][2]) == 2 and (int(ternary[0][3]) & 4))
        # 1) Ternary task: kernel submit -> next -> ISA v2 worker compute -> kernel complete -> poll
        _, t = b.cmd("SUBMIT 501 7 2 1 1000 1")
        checks["kernel_submit_queued"] = t[0] == "SUBMIT_OK" and int(t[4]) == STATE_QUEUED
        fence = int(t[2])
        _, t = b.cmd("NEXT")
        checks["kernel_scheduled_running"] = t[0] == "NEXT_OK" and int(t[1]) == 501 and int(t[3]) == STATE_RUNNING
        worker = TernaryIsaV2Worker()
        wreq = {"size":64,"abi_version":1,"task_id":501,"owner_id":7,"domain":DOMAIN_TERNARY,
                "operation":OP_DOT,"payload_length":16,"timeout_ms":1000,"cost_units":1,
                "flags":FLAG_DETERMINISTIC,"result_capacity":64,
                "payload":{"weight":[1,-1,0,1],"activation":[1,1,-1,1]}}
        wout = worker.execute(wreq)
        checks["worker_ternary_executed"] = wout["result"] == {"value": 1, "execution_kind": "software_emulation", "physical_hardware": False, "isa": "ISA-v2-ternary-virtual-worker"}
        _, t = b.cmd(f"COMPLETE 501 {fence} 2 16 0")
        checks["kernel_complete_accepted"] = t[0] == "OK"
        _, t = b.cmd("POLL 501")
        checks["kernel_poll_completed"] = t[0] == "POLL_OK" and int(t[2]) == STATE_COMPLETED and int(t[4]) == 16 and int(t[4+1]) == 0
        # 2) Stale fencing rejected
        _, t = b.cmd("SUBMIT 502 7 2 1 1000 1"); f2 = int(t[2]); b.cmd("NEXT")
        _, t = b.cmd(f"COMPLETE 502 {f2 + 1} 2 8 0")
        checks["stale_fence_rejected"] = t[0] == "ERR" and int(t[1]) == ERROR_CODES["EDENIED"]
        # 3) Cancellation
        _, t = b.cmd(f"CANCEL 502 {f2}")
        checks["cancel_accepted"] = t[0] == "OK"
        _, t = b.cmd("POLL 502")
        checks["cancel_polled"] = t[0] == "POLL_OK" and int(t[2]) == STATE_CANCELLED
        # 4) Worker crash recovery
        _, t = b.cmd("SUBMIT 503 7 2 1 1000 1"); b.cmd("NEXT")
        _, t = b.cmd("RECOVER 7")
        checks["recover_running_failed"] = t[0] == "RECOVER_OK" and int(t[1]) == 1
        _, t = b.cmd("POLL 503")
        polls["recover_poll"] = t
        eio_raw = int(t[5])
        checks["recover_polled_eio"] = t[0] == "POLL_OK" and int(t[2]) == STATE_FAILED and eio_raw in (KERNEL_EIO, (1 << 64) + KERNEL_EIO)
        # 5) Binary + quantum hybrid scheduling via kernel with explicit simulated scope
        _, t = b.cmd("SUBMIT 504 7 1 1 1000 1"); f4 = int(t[2])
        _, t = b.cmd("SUBMIT 505 7 3 4 1000 1")
        _, t = b.cmd("NEXT"); checks["hybrid_first_is_binary"] = t[0] == "NEXT_OK" and int(t[1]) == 504
        b.cmd(f"COMPLETE 504 {f4} 2 8 0")
        _, t = b.cmd("NEXT"); checks["hybrid_second_is_quantum"] = t[0] == "NEXT_OK" and int(t[1]) == 505
        _, t = b.cmd("POLL 505"); f5 = int(t[3])
        b.cmd(f"COMPLETE 505 {f5} 2 4 0")
        _, t = b.cmd("POLL 505"); checks["quantum_simulated_completed"] = t[0] == "POLL_OK" and int(t[2]) == STATE_COMPLETED
    finally:
        b.close()
    report = {"schema":"aetherius.isa-v2-kernel-qualification/v1",
              "classification":"NATIVE_KERNEL_HOST_HARNESS_WITH_SOFTWARE_TERNARY_WORKER",
              "physical_ternary_hardware":False,"physical_quantum_hardware":False,
              "kernel_sources":["native/kernel/kernel/compute.c","native/kernel/kernel/syscall.c","native/kernel/kernel/sched.c"],
              "worker":"services/isa_v2_compute_worker.py","kernel_error_codes":{"AETHER_EIO":-8,"AETHER_EDENIED":-13},
              "checks":checks,"polls":polls,"ok":all(checks.values()),
              "timestamp":time.strftime("%Y-%m-%dT%H:%M:%SZ",time.gmtime())}
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    Path(args.out).write_text(json.dumps(report,indent=1,sort_keys=True)+"\n")
    print(json.dumps({"ok":report["ok"],"checks":checks},sort_keys=True))
    return 0 if report["ok"] else 1

if __name__ == "__main__":
    raise SystemExit(main())

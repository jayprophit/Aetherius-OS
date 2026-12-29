"""Boot the C Stage-0 firmware application in QEMU; not a kernel smoke test."""
import argparse
import pathlib
import re
import subprocess
import time

parser = argparse.ArgumentParser()
parser.add_argument("esp", type=pathlib.Path)
parser.add_argument("serial", type=pathlib.Path)
parser.add_argument("--ovmf", required=True)
parser.add_argument("--qemu", default="qemu-system-x86_64")
args = parser.parse_args()
args.serial.unlink(missing_ok=True)
cmd = [
    args.qemu, "-nodefaults", "-display", "none", "-vga", "std",
    "-machine", "q35,accel=tcg", "-cpu", "qemu64", "-m", "512",
    "-drive", f"if=pflash,format=raw,readonly=on,file={args.ovmf}",
    "-drive", f"file={args.esp},format=raw,if=ide",
    "-serial", f"file:{args.serial}", "-no-reboot",
]
with subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) as proc:
    deadline = time.monotonic() + 60
    serial = ""
    try:
        while time.monotonic() < deadline:
            if args.serial.exists():
                serial = args.serial.read_text(errors="replace")
            if "C-STAGE0-RETURN:" in serial or "C-STAGE0-FAIL:" in serial:
                # Capture any firmware output after the application's return.
                time.sleep(2)
                serial = args.serial.read_text(errors="replace")
                break
            if proc.poll() is not None:
                break
            time.sleep(0.25)
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait()
print(serial)
match = re.search(r"C-STAGE0-MEMMAP: descriptors=(\d+) conventional_pages=(\d+)", serial)
if ("AETHERIUS-C-UEFI-STAGE0" not in serial or "C-STAGE0-FAIL:" in serial
        or not match or min(map(int, match.groups())) <= 0
        or "C-STAGE0-RETURN: firmware services retained" not in serial):
    raise SystemExit("C Stage-0 QEMU qualification failed")
print("C Stage-0 firmware snapshot and controlled-return marker qualified")

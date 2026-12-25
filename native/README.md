# Aetherius native kernel / UEFI boot track

This directory contains the owner-original native bootstrap work:

- `aether-boot/` — freestanding `x86_64-unknown-uefi` boot kernel: UEFI entry,
  serial/console evidence, GOP framebuffer report and top-band write proof,
  firmware memory-map enumeration, frame allocator proof, IDT/PIC/PIT
  interrupt bring-up, round-robin scheduler demonstration and controlled halt.
- `aether-boot-logic/` — host-testable `no_std` boot logic and provider modules
  (memory map, frame allocator, policy, settings, storage, MAT query, provider,
  identity, search, notifications, app registry, plugins, media, comms).
- `kernel/` — C11 host-testable GDT/IDT/scheduler/syscall reference layer with
  `make test`. Its historical `uefi` Makefile target references source files
  that are not present in this revision and is therefore not used by CI.
- `scripts/mkesp.py` — creates a FAT16 EFI System Partition image containing
  `EFI/BOOT/BOOTX64.EFI`.
- `scripts/qemu_smoke.py` — boots the ESP under OVMF in QEMU and asserts serial
  boot markers.

## Reproducible build and QEMU serial qualification

Requires Rust with target `x86_64-unknown-uefi`, Python 3, QEMU x86_64 and OVMF.

```sh
rustup target add x86_64-unknown-uefi
cargo test --manifest-path native/Cargo.toml -p aether-boot-logic --locked
cargo build --manifest-path native/Cargo.toml -p aether-boot \
  --target x86_64-unknown-uefi --release --locked
EFI=native/target/x86_64-unknown-uefi/release/aether-boot.efi
python3 native/scripts/mkesp.py "$EFI" native/esp.img
OVMF_CODE=/usr/share/OVMF/OVMF_CODE_4M.fd \
  python3 native/scripts/qemu_smoke.py native/esp.img native/serial.log \
  --qemu qemu-system-x86_64
sha256sum "$EFI" native/esp.img native/serial.log
```

C host tests:

```sh
make -C native/kernel test
```

## Qualification boundary

The boot proof is currently **QEMU/OVMF virtual hardware only**. It demonstrates
that the native boot path produces an EFI binary, builds a FAT16 ESP, boots under
firmware, reports memory/framebuffer/allocator state, handles INT3 and timer
interrupts, schedules demonstration tasks and reaches a controlled halt.

It does **not** establish:

- physical x86-64 / ARM64 / RISC-V hardware qualification;
- a full userspace, graphical compositor, window manager or desktop shell;
- storage/network drivers, persistent filesystem, package manager or installer;
- Parent/Child/Grandchild OS build artifacts;
- secure boot signing or production release readiness;
- application ecosystem completeness.

See `.github/workflows/native-kernel-boot.yml` for the automated build/boot
qualification job and uploaded artifacts (`aether-boot.efi`, `esp.img`,
`serial.log`, checksums).

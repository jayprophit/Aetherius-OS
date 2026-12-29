# C UEFI Stage-0 firmware application
A separately bootable freestanding C diagnostic precursor, not the historical unfinished C kernel target, and not the separate Rust kernel. Uses GNU-EFI startup, linker script and PE/COFF conversion; requests and bounds a firmware memory map, checks descriptor shape, alignment and representable byte ranges, sums conventional pages, frees the pool and returns to firmware. No page ownership, ExitBootServices, kernel interrupt installation, syscall, scheduling, userspace, device or physical hardware qualification. Does not infer overlap-free memory ownership from the diagnostic counts.

Build: install GNU-EFI and run `make -C native/kernel/stage0` (override EFI_LIB or EFI_PREFIX for alternate package paths). QEMU acceptance is the independent workflow; failure cannot be treated as a boot. No deployment.

The original `native/kernel/Makefile` uefi target remains blocked by missing io.c, gdt_install.c, idt_install.c, isr.c, print.c, main.c, mm/memmap.c, entry.S and linker script. Existing C syscall policy also requires its pending hardening before exposing a user boundary.

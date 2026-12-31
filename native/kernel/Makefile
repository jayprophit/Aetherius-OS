# Aetherius kernel build (Unix / GNU make).
#
# Two products from one source tree:
#
#   make test    - the host test suite. Ordinary compiler, no kernel, no
#                  emulator. Covers the arithmetic and policy of the
#                  kernel: GDT/TSS/STAR encoding, IDT gates, PIC/PIT, the
#                  scheduling policy, and syscall dispatch.
#
#   make uefi    - the UEFI kernel image. Freestanding C11, built with the
#                  UEFI calling convention.
#
# The host tests are the fast gate and run on every change. The UEFI image
# is verified separately by the QEMU boot harness, because booting is the
# only honest way to prove an interrupt handler works.
#
# On Windows, use build.ps1 instead: GNU make's process spawning does not
# work reliably under PowerShell, and the Windows script does the same
# steps with Windows-correct directory handling.

CC       ?= gcc
BUILD    ?= build
INCLUDE  := -Iinclude

# Freestanding: no hosted runtime, no libc.
CFLAGS   := -std=c11 -ffreestanding -fno-builtin -fno-stack-protector \
            -Wall -Wextra -Werror -Wpedantic -Wshadow -Wconversion \
            -Wno-unused-parameter -O2 -g $(INCLUDE)

# The host tests do link libc, because they are ordinary programs.
HOST_CFLAGS := -std=c11 -Wall -Wextra -Werror -Wpedantic -Wshadow \
               -Wno-unused-parameter -O1 -g $(INCLUDE)

# Freestanding code may not use these; catching it at compile time is
# cheaper than finding it on a crashed machine.
FREESTANDING_WARN := -Wmissing-prototypes -Wstrict-prototypes -Wold-style-definition

.PHONY: all test kernel-bridge uefi clean check

all: test

# ---------------------------------------------------------------------------
# Host tests
# ---------------------------------------------------------------------------
HOST_SRC := \
  tests/test_kernel.c \
  arch/x86_64/gdt.c \
  arch/x86_64/idt.c \
  kernel/sched.c \
  kernel/syscall.c \
  kernel/compute.c

HOST_OBJ := $(patsubst %.c,$(BUILD)/host/%.o,$(HOST_SRC))
HOST_BIN := $(BUILD)/host/test_kernel

test: $(HOST_BIN)
	@$(HOST_BIN)

# Kernel compute host bridge (line protocol over actual kernel syscall/compute.c)
BRIDGE_SRC := \
  tests/kernel_compute_bridge.c \
  arch/x86_64/gdt.c \
  arch/x86_64/idt.c \
  kernel/sched.c \
  kernel/syscall.c \
  kernel/compute.c
BRIDGE_OBJ := $(patsubst %.c,$(BUILD)/host-bridge/%.o,$(BRIDGE_SRC))
BRIDGE_BIN := $(BUILD)/host-bridge/kernel_compute_bridge
kernel-bridge: $(BRIDGE_BIN)
$(BUILD)/host-bridge/%.o: %.c
	@mkdir -p $(dir $@)
	$(CC) $(HOST_CFLAGS) -c $< -o $@
$(BRIDGE_BIN): $(BRIDGE_OBJ)
	@mkdir -p $(dir $@)
	$(CC) $(BRIDGE_OBJ) -o $@

$(BUILD)/host/%.o: %.c
	@mkdir -p $(dir $@)
	$(CC) $(HOST_CFLAGS) -c $< -o $@

$(HOST_BIN): $(HOST_OBJ)
	@mkdir -p $(dir $@)
	$(CC) $(HOST_OBJ) -o $@

# ---------------------------------------------------------------------------
# UEFI kernel
# ---------------------------------------------------------------------------
# The kernel image links against gnu-efi when it is available, because
# the UEFI boot services are how a kernel gets its memory map, its
# framebuffer and its exit path. Without it the kernel cannot be built,
# and that is stated rather than worked around.
# gnu-efi's headers use old-style declarations; -isystem keeps their
# diagnostics out of the kernel's -Werror while our own code stays strict.
UEFI_CFLAGS := $(CFLAGS) $(FREESTANDING_WARN) -isystem /usr/include/efi \
               -isystem /usr/include/efi/x86_64 -fshort-wchar -mno-red-zone -fPIC -DGNU_EFI_USE_MS_ABI -mgeneral-regs-only

# Use the distribution GNU-EFI startup and linker layout. The startup
# supplies the PE relocation section and applies ELF dynamic relocations
# before calling the System V efi_main. Keep the kernel ISR assembly.
EFI_LIBDIR ?= /usr/lib
EFI_CRT := $(EFI_LIBDIR)/crt0-efi-x86_64.o
EFI_LDS := $(EFI_LIBDIR)/elf_x86_64_efi.lds
# A build-local copy of the distribution linker script in which the ImageBase
# symbol is hidden (non-preemptible). crt0-efi-x86_64.o carries an
# R_X86_64_PC32 relocation against ImageBase; as a default-visibility symbol
# in a shared object the linker rejects it, as a hidden one it resolves to the
# script value. The system file is never modified.
EFI_LDS_LOCAL := $(BUILD)/uefi/gnuefi.lds
UEFI_LDFLAGS := -nostdlib -nostartfiles -nodefaultlibs -znocombreloc -T $(EFI_LDS_LOCAL) -shared -Bsymbolic \
                -Wl,--no-eh-frame-hdr -Wl,--entry,_start -Wl,--defsym,efi_main=aether_efi_main

UEFI_SRC := \
  arch/x86_64/gdt.c \
  arch/x86_64/idt.c \
  arch/x86_64/io.c \
  arch/x86_64/gdt_install.c \
  arch/x86_64/idt_install.c \
  arch/x86_64/isr.c \
  kernel/sched.c \
  kernel/syscall.c \
  kernel/compute.c \
  kernel/print.c \
  kernel/main.c \
  mm/memmap.c

UEFI_OBJ := $(patsubst %.c,$(BUILD)/uefi/%.o,$(UEFI_SRC))
UEFI_ASM := $(BUILD)/uefi/arch/x86_64/entry.o
UEFI_ELF := $(BUILD)/uefi/aether-boot.so
UEFI_BIN := $(BUILD)/uefi/aether-boot.efi

uefi: $(UEFI_BIN)

$(BUILD)/uefi/%.o: %.c
	@mkdir -p $(dir $@)
	$(CC) $(UEFI_CFLAGS) -c $< -o $@

$(BUILD)/uefi/%.o: %.S
	@mkdir -p $(dir $@)
	$(CC) $(CFLAGS) -c $< -o $@
	objcopy --redefine-sym _start=aether_legacy_start $@

$(EFI_LDS_LOCAL): $(EFI_LDS)
	@mkdir -p $(dir $@)
	sed -E 's/^([[:space:]]*)([A-Za-z_][A-Za-z0-9_]*) = \.;/\1HIDDEN(\2 = .);/' $(EFI_LDS) > $@
	@grep -q 'HIDDEN(ImageBase' $@ || { echo 'gnu-efi linker script did not contain ImageBase = .; :' >&2; cat $@ >&2; exit 1; }

$(UEFI_ELF): $(UEFI_OBJ) $(UEFI_ASM) $(EFI_LDS_LOCAL) $(EFI_CRT) Makefile
	@mkdir -p $(dir $@)
	$(CC) $(UEFI_LDFLAGS) $(EFI_CRT) $(UEFI_OBJ) $(UEFI_ASM) -L$(EFI_LIBDIR) -lefi -lgnuefi -o $@

$(UEFI_BIN): $(UEFI_ELF)
	@mkdir -p $(dir $@)
	readelf -h -S -r -W $< > $(BUILD)/uefi/elf-layout.txt
	objdump -d --disassemble=_start $< > $(BUILD)/uefi/entry-disassembly.txt
	objcopy -j .text -j .sdata -j .data -j .rodata -j .dynamic -j .dynsym \
	        -j .rel -j .rela -j .rel.* -j .rela.* -j .reloc -j .bss \
	        --input-target=elf64-x86-64 --output-target=efi-app-x86_64 \
	        --subsystem=10 $< $@
	objdump -p $@ > $(BUILD)/uefi/pe-layout.txt

# ---------------------------------------------------------------------------
# Gates
# ---------------------------------------------------------------------------
check: test

clean:
	rm -rf $(BUILD)

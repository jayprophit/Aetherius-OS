# GNU-EFI firmware application only, deliberately separate from the unfinished C kernel.
EFI_PREFIX ?= /usr
EFI_LIB ?= $(EFI_PREFIX)/lib
EFI_INC ?= $(EFI_PREFIX)/include/efi
CC ?= gcc
LD ?= ld
OBJCOPY ?= objcopy
BUILD ?= build

.PHONY: all
all: $(BUILD)/aether-c-stage0.efi

$(BUILD)/stage0.o: stage0.c
	mkdir -p $(BUILD)
	$(CC) -std=c11 -ffreestanding -fpic -fshort-wchar -mno-red-zone -fno-stack-protector -Wall -Wextra -Werror -DEFI_FUNCTION_WRAPPER -I$(EFI_INC) -I$(EFI_INC)/x86_64 -c $< -o $@

$(BUILD)/stage0.so: $(BUILD)/stage0.o
	$(LD) -nostdlib -znocombreloc -T $(EFI_LIB)/elf_x86_64_efi.lds -shared -Bsymbolic $(EFI_LIB)/crt0-efi-x86_64.o $< -L$(EFI_LIB) -lefi -lgnuefi -o $@

$(BUILD)/aether-c-stage0.efi: $(BUILD)/stage0.so
	$(OBJCOPY) -j .text -j .sdata -j .data -j .rodata -j .dynstr -j .dynamic -j .dynsym -j .rel -j .rela -j .reloc -I elf64-x86-64 -O pei-x86-64 --subsystem 10 $< $@

/*
 * Aetherius x86-64 UEFI linker layout.
 *
 * Every PE section handed to objcopy is page aligned: the firmware's PE
 * loader rejects images whose section VirtualAddress is not a multiple of
 * SectionAlignment (EFI_UNSUPPORTED). The kernel is linked as a
 * position-independent ELF shared object; objcopy converts it to the PE32+
 * EFI application (--target efi-app-x86_64 --subsystem=10).
 */

OUTPUT_FORMAT("elf64-x86-64")
OUTPUT_ARCH(i386:x86-64)
ENTRY(_start)

SECTIONS
{
    . = 0;
    ImageBase = .;

    . = ALIGN(4096);
    .hash : { *(.hash) }
    .gnu.hash : { *(.gnu.hash) }

    . = ALIGN(4096);
    .dynsym : { *(.dynsym) }

    . = ALIGN(4096);
    .dynstr : { *(.dynstr) }

    . = ALIGN(4096);
    .rel : { *(.rel) *(.rel.*) }

    . = ALIGN(4096);
    .rela : { *(.rela) *(.rela.*) }

    . = ALIGN(4096);
    .text : { *(.text) *(.text.*) }

    . = ALIGN(4096);
    .rodata : { *(.rodata) *(.rodata.*) }

    . = ALIGN(4096);
    .data : { *(.data) *(.data.*) *(.sdata) *(.sdata.*) }

    . = ALIGN(4096);
    .dynamic : { *(.dynamic) }

    . = ALIGN(4096);
    .got : { *(.got) *(.got.plt) }
    .reloc : { *(.reloc) }

    . = ALIGN(4096);
    .bss : { *(.bss) *(.bss.*) *(COMMON) }

    /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) *(.gnu.attributes) }
}

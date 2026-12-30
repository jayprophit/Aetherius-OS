/*
 * Aetherius x86-64 UEFI linker layout.
 *
 * The kernel is linked as a position-independent shared object so the
 * firmware can relocate it; gnu-objcopy then converts this ELF image into
 * a PE32+ EFI application (--target efi-app-x86_64 --subsystem=10) keeping
 * the sections listed in the Makefile. Keep .rela.* and .reloc: they become
 * the PE base relocation table.
 */

OUTPUT_FORMAT("elf64-x86-64")
OUTPUT_ARCH(i386:x86-64)
ENTRY(_start)

SECTIONS
{
    . = 0;
    ImageBase = .;

    .hash : { *(.hash) }
    .gnu.hash : { *(.gnu.hash) }
    .dynsym : { *(.dynsym) }
    .dynstr : { *(.dynstr) }
    .rel : { *(.rel) *(.rel.*) }
    .rela : { *(.rela) *(.rela.*) }

    . = ALIGN(4096);
    .text : { *(.text) *(.text.*) }

    . = ALIGN(4096);
    .rodata : { *(.rodata) *(.rodata.*) }

    . = ALIGN(4096);
    .data : { *(.data) *(.data.*) *(.sdata) *(.sdata.*) }

    .dynamic : { *(.dynamic) }
    .got : { *(.got) *(.got.plt) }
    .reloc : { *(.reloc) }

    . = ALIGN(4096);
    .bss : { *(.bss) *(.bss.*) *(COMMON) }

    /DISCARD/ : { *(.comment) *(.note*) *(.eh_frame*) *(.gnu.attributes) }
}

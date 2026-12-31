/*
 * Aetherius kernel: machine-level contracts shared by the x86-64 modules.
 *
 * The pure logic (gdt.c, idt.c, sched.c, syscall.c, compute.c) is host
 * tested. The functions declared here touch the CPU, the CMOS/COM ports or
 * the UEFI firmware, so they are exercised by the hosted QEMU qualification
 * rather than the host test suite.
 */

#ifndef AETHER_MACHINE_H
#define AETHER_MACHINE_H

#include "aether/types.h"

#ifndef EFIAPI
#if defined(_MSC_VER)
#define EFIAPI __cdecl
#else
#define EFIAPI __attribute__((ms_abi))
#endif
#endif

#ifdef __cplusplus
extern "C" {
#endif

/* EFIAPI calling convention for UEFI firmware interfaces (Microsoft x64 ABI). */

/* --- io.c --------------------------------------------------------------- */
uint8_t aether_inb(uint16_t port);
void aether_outb(uint16_t port, uint8_t value);
uint64_t aether_rdmsr(uint32_t msr);
void aether_wrmsr(uint32_t msr, uint64_t value);

/* --- print.c ------------------------------------------------------------ */
/* Program COM1 for 115200 8N1 once; aether_serial_putc calls it lazily. */
void aether_serial_init(void);

/* --- gdt_install.c ------------------------------------------------------ */
/* Build the GDT described by gdt.c, load it with lgdt and reload the
 * segment registers and TR. Returns 0 on success. */
int aether_gdt_install(void);

/* --- idt_install.c ------------------------------------------------------ */
/* Fill all 256 gates, point the exception vectors at the ISR stubs from
 * entry.S and load the table with lidt. Returns 0 on success. */
int aether_idt_install(void);

/* --- isr.c -------------------------------------------------------------- */
typedef struct aether_interrupt_frame {
    uint64_t r15, r14, r13, r12, r11, r10, r9, r8;
    uint64_t rbp, rdi, rsi, rdx, rcx, rbx, rax;
    uint64_t vector;
    uint64_t error_code;
    uint64_t rip, cs, rflags, rsp, ss;
} aether_interrupt_frame;

void aether_isr_handler(aether_interrupt_frame *frame);
uint64_t aether_isr_breakpoint_hits(void);

/* --- memmap.c ----------------------------------------------------------- */
/* Read the UEFI memory map into a static buffer and report its shape.
 * Returns 0 on success, negative on a firmware error. */
int aether_memmap_snapshot(void *system_table, uint64_t *regions, uint64_t *descriptor_size);

/* --- main.c ------------------------------------------------------------- */
/* Called from crt0 with the firmware arguments in Microsoft x64 ABI. */
int64_t EFIAPI aether_efi_main(void *image_handle, void *system_table);

#ifdef __cplusplus
}
#endif

#endif /* AETHER_MACHINE_H */

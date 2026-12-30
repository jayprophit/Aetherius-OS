/*
 * Aetherius kernel: GDT, TSS and SYSCALL setup on x86-64.
 *
 * The descriptor encodings come from gdt.c, which is host tested. This file
 * only places them in memory, loads the table with lgdt, reloads CS through
 * a far return and the data segment registers through the new selectors,
 * loads TR with the TSS selector, and programs the STAR MSR for SYSCALL.
 */

#include "aether/gdt.h"
#include "aether/machine.h"

typedef struct aether_gdtr {
    uint16_t limit;
    uint64_t base;
} __attribute__((packed)) aether_gdtr;

/* null, kernel code, kernel data, user data, user code, TSS (two words). */
static uint64_t aether_gdt[7] __attribute__((aligned(16)));
static uint8_t aether_tss[AETHER_TSS_SIZE] __attribute__((aligned(16)));

int aether_gdt_install(void)
{
    uint64_t tss_pair[2];
    aether_gdtr gdtr;

    aether_gdt[0] = 0u;
    aether_gdt[1] = aether_segment_descriptor(1, 0u);
    aether_gdt[2] = aether_segment_descriptor(0, 0u);
    aether_gdt[3] = aether_segment_descriptor(0, 3u);
    aether_gdt[4] = aether_segment_descriptor(1, 3u);
    aether_tss_descriptor((uint64_t)(uintptr_t)aether_tss, (uint32_t)(AETHER_TSS_SIZE - 1u), tss_pair);
    aether_gdt[5] = tss_pair[0];
    aether_gdt[6] = tss_pair[1];

    gdtr.limit = (uint16_t)(sizeof(aether_gdt) - 1u);
    gdtr.base = (uint64_t)(uintptr_t)&aether_gdt[0];

    __asm__ volatile(
        "lgdt %0\n\t"
        "pushq $0x08\n\t"
        "leaq 1f(%%rip), %%rax\n\t"
        "pushq %%rax\n\t"
        "lretq\n\t"
        "1:\n\t"
        "movw $0x10, %%ax\n\t"
        "movw %%ax, %%ds\n\t"
        "movw %%ax, %%es\n\t"
        "movw %%ax, %%fs\n\t"
        "movw %%ax, %%gs\n\t"
        "movw %%ax, %%ss\n\t"
        "movw $0x28, %%ax\n\t"
        "ltr %%ax\n\t"
        : : "m"(gdtr) : "rax", "memory");

    aether_wrmsr(0xC0000081u, aether_star_value());
    return 0;
}

/*
 * Aetherius kernel: IDT installation on x86-64.
 *
 * The gate encoding comes from idt.c (host tested). Vectors 0..31 point at
 * the per-vector stubs from entry.S; the remaining vectors share the default
 * stub. Interrupts are left disabled while the table is loaded, because the
 * Stage-0 kernel does not yet own a PIC/PIT handler for hardware IRQs.
 */

#include "aether/gdt.h"
#include "aether/idt.h"
#include "aether/machine.h"

typedef void (*aether_isr_stub_fn)(void);
extern const aether_isr_stub_fn aether_isr_stub_table[33];

typedef struct aether_idtr {
    uint16_t limit;
    uint64_t base;
} __attribute__((packed)) aether_idtr;

static aether_gate_desc aether_idt[AETHER_IDT_ENTRY_COUNT] __attribute__((aligned(16)));

int aether_idt_install(void)
{
    uint32_t vector;

    for (vector = 0u; vector < AETHER_IDT_ENTRY_COUNT; vector++) {
        uint64_t handler;
        if (vector < 32u) {
            handler = (uint64_t)(uintptr_t)aether_isr_stub_table[vector];
        } else {
            handler = (uint64_t)(uintptr_t)aether_isr_stub_table[32];
        }
        aether_idt[vector] = aether_gate_new(handler,
                                             (uint16_t)AETHER_SEL_KCODE,
                                             (uint8_t)AETHER_GATE_INTERRUPT,
                                             0u,
                                             1);
    }

    aether_idtr idtr;
    idtr.limit = (uint16_t)(sizeof(aether_idt) - 1u);
    idtr.base = (uint64_t)(uintptr_t)&aether_idt[0];
    __asm__ volatile("lidt %0" : : "m"(idtr) : "memory");
    return 0;
}

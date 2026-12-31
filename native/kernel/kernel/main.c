/*
 * Aetherius kernel: Stage-0 UEFI entry and boot sequence.
 *
 * This is the first code the Aetherius kernel itself runs. It proves the
 * kernel's own modules execute on real (virtual) hardware under OVMF:
 *
 *   1. serial diagnostics up (COM1, direct port I/O)
 *   2. GDT, TSS and STAR installed from the host-tested encoders
 *   3. IDT installed and a controlled #BP proves the CPU uses it
 *   4. the scheduler policy runs a two-task round robin
 *   5. the compute dispatcher registers its syscalls
 *   6. the firmware memory map is read
 *
 * "KERNEL: boot OK" is printed only when every step succeeded. The markers
 * are the evidence the hosted qualification harness checks; it never
 * reports physical hardware qualification from this QEMU run.
 */

#include "aether/machine.h"
#include "aether/print.h"
#include "aether/sched.h"
#include "aether/syscall.h"
#include "aether/compute.h"

#include <efi.h>

static int aether_breakpoint_self_test(void) __attribute__((unused))
{
    uint64_t before = aether_isr_breakpoint_hits();
    __asm__ volatile("int3" : : : "memory");
    return (aether_isr_breakpoint_hits() == before + 1u) ? 0 : -1;
}

static int aether_scheduler_self_test(void) __attribute__((unused))
{
    aether_scheduler scheduler;
    int32_t first_task;
    int32_t second_task;

    aether_scheduler_init(&scheduler);
    first_task = aether_scheduler_spawn(&scheduler);
    second_task = aether_scheduler_spawn(&scheduler);
    if (first_task < 0 || second_task < 0) {
        return -1;
    }
    if (aether_scheduler_pick_next(&scheduler) != first_task) {
        return -2;
    }
    if (aether_scheduler_pick_next(&scheduler) != second_task) {
        return -3;
    }
    aether_scheduler_finish(&scheduler, (size_t)first_task);
    aether_scheduler_finish(&scheduler, (size_t)second_task);
    if (aether_scheduler_remaining(&scheduler) != 0u) {
        return -4;
    }
    return 0;
}

int64_t aether_efi_main(void *image_handle, void *system_table) EFIAPI
{
    uint64_t saved_flags = 0;
    uint64_t regions = 0;
    uint64_t descriptor_size = 0;
    int ok = 1;
    int step;

    (void)image_handle;

    __asm__ volatile("pushfq\n\tpopq %0" : "=r"(saved_flags));
    __asm__ volatile("cli" : : : "memory");

    aether_serial_puts("AETHERIUS-KERNEL v0.1.0 (C UEFI Stage-0)\r\n");

    step = aether_gdt_install();
    if (step == 0) {
        aether_serial_puts("KERNEL: gdt installed, star programmed\r\n");
    } else {
        ok = 0;
    }

    step = aether_idt_install();
    if (step == 0) {
        aether_serial_puts("KERNEL: idt installed (256 gates)\r\n");
    } else {
        ok = 0;
    }

    step = aether_breakpoint_self_test();
    if (step == 0) {
        aether_serial_puts("KERNEL: exception handling OK\r\n");
    } else {
        ok = 0;
    }

    step = aether_scheduler_self_test();
    if (step == 0) {
        aether_serial_puts("KERNEL: scheduler policy OK\r\n");
    } else {
        ok = 0;
    }

    aether_compute_init();
    step = aether_compute_register_syscalls();
    if (step == 0) {
        aether_serial_puts("KERNEL: compute dispatch registered\r\n");
    } else {
        ok = 0;
    }

    step = aether_memmap_snapshot(system_table, &regions, &descriptor_size);
    if (step == 0) {
        aether_serial_puts("KERNEL: memmap regions=");
        aether_serial_put_u64(regions);
        aether_serial_puts(" descriptor_size=");
        aether_serial_put_u64(descriptor_size);
        aether_serial_putnl();
    } else {
        aether_serial_puts("KERNEL: memmap FAILED step=");
        aether_serial_put_u32((uint32_t)(-step));
        aether_serial_putnl();
        ok = 0;
    }

    if (ok) {
        aether_serial_puts("KERNEL: boot OK\r\n");
    } else {
        aether_serial_puts("KERNEL: boot FAILED\r\n");
    }

    __asm__ volatile("pushq %0\n\tpopfq" : : "r"(saved_flags) : "memory");
    return (int64_t)(ok ? EFI_SUCCESS : EFI_ABORTED);
}

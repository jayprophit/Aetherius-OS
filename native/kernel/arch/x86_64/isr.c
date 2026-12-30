/*
 * Aetherius kernel: exception dispatch.
 *
 * entry.S has already saved every general register and normalised the
 * frame, so the handler receives an exact aether_interrupt_frame. The one
 * exception the Stage-0 kernel deliberately exercises is #BP (vector 3),
 * triggered by the boot self-test to prove the installed IDT is the table
 * the CPU actually uses. Every other exception is reported and halts.
 */

#include "aether/machine.h"
#include "aether/print.h"

static uint64_t aether_bp_hits = 0u;

void aether_isr_handler(aether_interrupt_frame *frame)
{
    if (frame == (aether_interrupt_frame *)0) {
        return;
    }
    if (frame->vector == 3u) {
        aether_bp_hits++;
        aether_serial_puts("KERNEL: exception 3 breakpoint handled\r\n");
        return;
    }
    aether_serial_puts("KERNEL: unhandled exception vector=");
    aether_serial_put_u64(frame->vector);
    aether_serial_puts(" error=");
    aether_serial_put_hex64(frame->error_code);
    aether_serial_puts(" rip=");
    aether_serial_put_hex64(frame->rip);
    aether_serial_putnl();
    aether_halt();
}

uint64_t aether_isr_breakpoint_hits(void)
{
    return aether_bp_hits;
}

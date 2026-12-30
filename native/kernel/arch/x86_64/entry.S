/*
 * Aetherius x86-64 UEFI entry point and interrupt stubs.
 *
 * The firmware enters a PE32+ EFI application with the Microsoft x64 ABI:
 * RCX = ImageHandle, RDX = SystemTable. The C code is System V, so _start
 * moves the arguments into RDI/RSI, aligns the stack and calls
 * aether_efi_main, restoring the firmware stack pointer before returning.
 *
 * Every exception stub pushes a dummy error code when the CPU does not
 * push one, then the vector number, and joins the common path. The common
 * path saves all general registers so the C handler receives an exact
 * aether_interrupt_frame and iretq resumes cleanly.
 */

    .text
    .globl _start
    .type _start, @function
_start:
    movq %rsp, %rbx
    andq $-16, %rsp
    movq %rcx, %rdi
    movq %rdx, %rsi
    call aether_efi_main
    movq %rbx, %rsp
    ret
    .size _start, .-_start

    .macro AETHER_ISR_NOERR n
    .globl isr_stub_\n
    .type isr_stub_\n, @function
isr_stub_\n:
    pushq $0
    pushq $\n
    jmp aether_isr_common
    .size isr_stub_\n, .-isr_stub_\n
    .endm

    .macro AETHER_ISR_ERR n
    .globl isr_stub_\n
    .type isr_stub_\n, @function
isr_stub_\n:
    pushq $\n
    jmp aether_isr_common
    .size isr_stub_\n, .-isr_stub_\n
    .endm

    AETHER_ISR_NOERR 0
    AETHER_ISR_NOERR 1
    AETHER_ISR_NOERR 2
    AETHER_ISR_NOERR 3
    AETHER_ISR_NOERR 4
    AETHER_ISR_NOERR 5
    AETHER_ISR_NOERR 6
    AETHER_ISR_NOERR 7
    AETHER_ISR_ERR 8
    AETHER_ISR_NOERR 9
    AETHER_ISR_ERR 10
    AETHER_ISR_ERR 11
    AETHER_ISR_ERR 12
    AETHER_ISR_ERR 13
    AETHER_ISR_ERR 14
    AETHER_ISR_NOERR 15
    AETHER_ISR_NOERR 16
    AETHER_ISR_ERR 17
    AETHER_ISR_NOERR 18
    AETHER_ISR_NOERR 19
    AETHER_ISR_NOERR 20
    AETHER_ISR_ERR 21
    AETHER_ISR_NOERR 22
    AETHER_ISR_NOERR 23
    AETHER_ISR_NOERR 24
    AETHER_ISR_NOERR 25
    AETHER_ISR_NOERR 26
    AETHER_ISR_NOERR 27
    AETHER_ISR_NOERR 28
    AETHER_ISR_ERR 29
    AETHER_ISR_ERR 30
    AETHER_ISR_NOERR 31

    .globl isr_stub_default
    .type isr_stub_default, @function
isr_stub_default:
    pushq $0
    pushq $255
    jmp aether_isr_common
    .size isr_stub_default, .-isr_stub_default

    .globl aether_isr_common
    .type aether_isr_common, @function
aether_isr_common:
    pushq %rax
    pushq %rbx
    pushq %rcx
    pushq %rdx
    pushq %rsi
    pushq %rdi
    pushq %rbp
    pushq %r8
    pushq %r9
    pushq %r10
    pushq %r11
    pushq %r12
    pushq %r13
    pushq %r14
    pushq %r15
    movq %rsp, %rbp
    movq %rsp, %rdi
    andq $-16, %rsp
    cld
    call aether_isr_handler
    movq %rbp, %rsp
    popq %r15
    popq %r14
    popq %r13
    popq %r12
    popq %r11
    popq %r10
    popq %r9
    popq %r8
    popq %rbp
    popq %rdi
    popq %rsi
    popq %rdx
    popq %rcx
    popq %rbx
    popq %rax
    addq $16, %rsp
    iretq
    .size aether_isr_common, .-aether_isr_common

    .section .data
    .align 8
    .globl aether_isr_stub_table
    .type aether_isr_stub_table, @object
aether_isr_stub_table:
    .quad isr_stub_0
    .quad isr_stub_1
    .quad isr_stub_2
    .quad isr_stub_3
    .quad isr_stub_4
    .quad isr_stub_5
    .quad isr_stub_6
    .quad isr_stub_7
    .quad isr_stub_8
    .quad isr_stub_9
    .quad isr_stub_10
    .quad isr_stub_11
    .quad isr_stub_12
    .quad isr_stub_13
    .quad isr_stub_14
    .quad isr_stub_15
    .quad isr_stub_16
    .quad isr_stub_17
    .quad isr_stub_18
    .quad isr_stub_19
    .quad isr_stub_20
    .quad isr_stub_21
    .quad isr_stub_22
    .quad isr_stub_23
    .quad isr_stub_24
    .quad isr_stub_25
    .quad isr_stub_26
    .quad isr_stub_27
    .quad isr_stub_28
    .quad isr_stub_29
    .quad isr_stub_30
    .quad isr_stub_31
    .quad isr_stub_default
    .size aether_isr_stub_table, .-aether_isr_stub_table

    .section .note.GNU-stack,"",@progbits

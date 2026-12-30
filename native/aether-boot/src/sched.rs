//! Cooperative scheduler machine layer (P11-SCHED).
//!
//! Round-robin policy comes from aether_boot_logic::sched; this module owns
//! stacks, FPU areas, and the register switch (GPRs + FXSAVE area). Tasks
//! are integer-only by contract until userspace brings xsave management.

use core::arch::asm;
use core::sync::atomic::{AtomicUsize, Ordering};

use aether_boot_logic::sched::Scheduler;

pub const MAX_TASKS: usize = 2;
pub const STACK_SIZE: usize = 4096;
const MAIN_SLOT: usize = 2;
const FXSAVE_SIZE: usize = 512;

#[repr(align(16))]
#[derive(Clone, Copy)]
struct AlignedStack([u8; STACK_SIZE]);

#[repr(align(16))]
#[derive(Clone, Copy)]
struct FxArea([u8; FXSAVE_SIZE]);

static mut STACKS: [AlignedStack; MAX_TASKS] =
    [AlignedStack([0; STACK_SIZE]), AlignedStack([0; STACK_SIZE])];
static mut FXAREAS: [FxArea; MAX_TASKS + 1] = [FxArea([0; FXSAVE_SIZE]); MAX_TASKS + 1];
static mut CONTEXTS: [u64; MAX_TASKS + 1] = [0; MAX_TASKS + 1];
static mut CURRENT: usize = MAIN_SLOT;
static mut SCHEDULER: Option<Scheduler> = None;
static mut SWITCHES: u64 = 0;

extern "C" fn task_exit() -> ! {
    unsafe {
        if let Some(scheduler) = SCHEDULER.as_mut() {
            let current = CURRENT;
            scheduler.finish(current);
            if let Some(next) = scheduler.pick_next() {
                switch_to(next);
            } else {
                switch_to(MAIN_SLOT);
            }
        }
        // Unreachable: we always switch away above.
        core::hint::unreachable_unchecked()
    }
}

/// Raw context switch: saves GPRs + FPU area of the outgoing context,
/// restores the incoming context, returns into it.
#[unsafe(naked)]
unsafe extern "C" fn context_switch(old_rsp: *mut u64, new_rsp: u64, old_fx: *mut u8, new_fx: *const u8) {
    unsafe {
        core::arch::naked_asm!(
                "push rax", "push rcx", "push rdx", "push rbx",
                "push rbp", "push rsi", "push rdi",
                "push r8", "push r9", "push r10", "push r11",
                "push r12", "push r13", "push r14", "push r15",
                // Win64 order: rcx=old_rsp, rdx=new_rsp, r8=old_fx, r9=new_fx.
                // Save FPU state of the outgoing task.
                "mov rax, r8",
                "fxsave64 [rax]",
                // Publish outgoing RSP, adopt incoming RSP.
                "mov [rcx], rsp",
                "mov rsp, rdx",
                // Restore incoming FPU state.
                "mov rax, r9",
                "fxrstor64 [rax]",
            "pop r15", "pop r14", "pop r13", "pop r12",
            "pop r11", "pop r10", "pop r9", "pop r8",
            "pop rdi", "pop rsi", "pop rbp", "pop rbx",
            "pop rdx", "pop rcx", "pop rax",
            "ret",
        );
    }
}

fn switch_to(next: usize) {
    unsafe {
        let previous = CURRENT;
        // A cooperative yield can select the same task after all other
        // tasks have finished. It is already executing with the correct
        // register/stack state. Passing its earlier saved RSP back into
        // context_switch would restore a stale frame (and falsely record
        // a machine switch). Keep execution in place.
        if previous == next {
            return;
        }
        CURRENT = next;
        SWITCHES += 1;
        context_switch(
            core::ptr::addr_of_mut!(CONTEXTS[previous]),
            CONTEXTS[next],
            core::ptr::addr_of_mut!(FXAREAS[previous].0).cast(),
            core::ptr::addr_of!(FXAREAS[next].0).cast(),
        );
    }
}

/// Yield the current task: mark ready, run the next READY task, or return
/// to main when none remain.
pub fn sched_yield() {
    unsafe {
        let current = CURRENT;
        if let Some(scheduler) = SCHEDULER.as_mut() {
            scheduler.yield_back(current);
            if let Some(next) = scheduler.pick_next() {
                switch_to(next);
                return;
            }
        }
        switch_to(MAIN_SLOT);
    }
}

/// Enable SSE/FXSR save support (kernels own CR4; firmware may leave it clear).
unsafe fn enable_fpu() {
    unsafe {
        let mut cr4: u64;
        core::arch::asm!("mov {}, cr4", out(reg) cr4, options(nomem, nostack, preserves_flags));
        cr4 |= (1 << 9) | (1 << 10);
        core::arch::asm!("mov cr4, {}", in(reg) cr4, options(nostack, preserves_flags));
    }
}

/// Spawn two tasks and run until both finish. Returns (switches, all_done).
fn run_tasks(task_a: extern "C" fn(), task_b: extern "C" fn()) -> (u64, bool) {
    unsafe {
        enable_fpu();
        SCHEDULER = Some(Scheduler::new());
        let scheduler = SCHEDULER.as_mut().unwrap();
        let a = scheduler.spawn().expect("task a");
        let b = scheduler.spawn().expect("task b");
        debug_assert_eq!((a, b), (0, 1));
        for (index, entry) in [(0usize, task_a), (1usize, task_b)] {
            let top = STACKS[index].0.as_mut_ptr() as u64 + STACK_SIZE as u64;
            // 15 dummy regs + entry address; rsp ≡ 8 (mod 16) so the entry
            // observes standard function-entry alignment after ret.
            let rsp = top - 136;
            core::ptr::write_bytes(rsp as *mut u8, 0, 15 * 8 + 8);
            core::ptr::write((rsp + 15 * 8) as *mut u64, entry as usize as u64);
            CONTEXTS[index] = rsp;
        }
        SWITCHES = 0;
        // Enter the first task; control returns here when none are READY.
        if let Some(first) = SCHEDULER.as_mut().unwrap().pick_next() {
            switch_to(first);
        }
        let switches = SWITCHES;
        let done = SCHEDULER.as_ref().unwrap().remaining() == 0;
        (switches, done)
    }
}

// Actual machine-layer regression: the short task finishes while the
// long task still has three yields. Each remaining yield must resume
// the same task without a raw context switch or replayed progress.
static SHORT_STEPS: AtomicUsize = AtomicUsize::new(0);
static LONG_STEPS: AtomicUsize = AtomicUsize::new(0);

extern "C" fn probe_short() {
    SHORT_STEPS.fetch_add(1, Ordering::Relaxed);
    crate::idt::serial_emit("SCHED-PROBE: short before yield\n");
    sched_yield();
    SHORT_STEPS.fetch_add(1, Ordering::Relaxed);
    crate::idt::serial_emit("SCHED-PROBE: short finished\n");
    task_done();
}

extern "C" fn probe_long() {
    for round in 0..4u32 {
        if LONG_STEPS.fetch_add(1, Ordering::Relaxed) >= 8 {
            crate::idt::serial_emit("SCHED-PROBE: long replay detected\n");
            task_done();
        }
        crate::idt::serial_emit("SCHED-PROBE: long before yield ");
        crate::idt::serial_emit_u32(round);
        crate::idt::serial_emit("\n");
        sched_yield();
        if LONG_STEPS.fetch_add(1, Ordering::Relaxed) >= 8 {
            crate::idt::serial_emit("SCHED-PROBE: long replay detected\n");
            task_done();
        }
        crate::idt::serial_emit("SCHED-PROBE: long after yield ");
        crate::idt::serial_emit_u32(round);
        crate::idt::serial_emit("\n");
    }
    task_done();
}

pub fn run_demo(task_a: extern "C" fn(), task_b: extern "C" fn()) -> (u64, bool) {
    SHORT_STEPS.store(0, Ordering::Relaxed);
    LONG_STEPS.store(0, Ordering::Relaxed);
    let (switches, done) = run_tasks(probe_short, probe_long);
    let short_steps = SHORT_STEPS.load(Ordering::Relaxed);
    let long_steps = LONG_STEPS.load(Ordering::Relaxed);
    crate::idt::serial_emit("SCHED-PROBE: switch_count=");
    crate::idt::serial_emit_u32(switches as u32);
    crate::idt::serial_emit(" short_steps=");
    crate::idt::serial_emit_u32(short_steps as u32);
    crate::idt::serial_emit(" long_steps=");
    crate::idt::serial_emit_u32(long_steps as u32);
    crate::idt::serial_emit("\n");
    if !done || switches != 5 || short_steps != 2 || long_steps != 8 {
        crate::idt::serial_emit("SCHED-PROBE: FAILED\n");
        // Do not emit the original symmetric demo markers; the existing
        // QEMU gate must fail when this prerequisite is not satisfied.
        return (switches, false);
    }
    crate::idt::serial_emit("SCHED-PROBE: PASS\n");
    run_tasks(task_a, task_b)
}

pub fn switches() -> u64 {
    unsafe { SWITCHES }
}

/// End the calling task. Never returns.
pub fn task_done() -> ! {
    task_exit()
}

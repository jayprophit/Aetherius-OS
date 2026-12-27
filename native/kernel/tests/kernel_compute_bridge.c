/*
 * Host-side line protocol around the native Aetherius kernel compute syscalls.
 * It links the real kernel/syscall.c, kernel/compute.c, kernel/sched.c,
 * arch/x86_64/gdt.c and arch/x86_64/idt.c and issues requests through
 * aether_syscall_dispatch, allowing an external compute worker to execute the
 * payload and return completions with fencing/state validation.
 */
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#include <stdlib.h>

#include "aether/compute.h"
#include "aether/syscall.h"
#include "aether/kernel.h"

static void setup_kernel(void) {
    aether_compute_init();
    aether_compute_register_syscalls();
    aether_syscall_set_capabilities(1ull << (AETHER_CAP_COMPUTE - 1u));
}

static int64_t submit_call(aether_compute_request *req, aether_compute_completion *out) {
    int64_t args[6];
    args[0] = (int64_t)(uintptr_t)req;
    args[1] = (int64_t)sizeof(*req);
    args[2] = (int64_t)(uintptr_t)out;
    args[3] = (int64_t)sizeof(*out);
    args[4] = 0; args[5] = 0;
    return aether_syscall_dispatch(AETHER_SYS_COMPUTE_SUBMIT, args);
}
static int64_t poll_call(uint64_t task_id, aether_compute_completion *out) {
    int64_t args[6] = {0,0,0,0,0,0};
    args[0] = (int64_t)task_id;
    args[1] = (int64_t)(uintptr_t)out;
    args[2] = (int64_t)sizeof(*out);
    return aether_syscall_dispatch(AETHER_SYS_COMPUTE_POLL, args);
}
static int64_t next_call(void) {
    int64_t args[6] = {0,0,0,0,0,0};
    return aether_syscall_dispatch(AETHER_SYS_COMPUTE_NEXT, args);
}
static int64_t complete_call(uint64_t task, uint64_t fence, uint64_t state, uint64_t len, int64_t err) {
    int64_t args[6] = {0,0,0,0,0,0};
    args[0] = (int64_t)task; args[1] = (int64_t)fence; args[2] = (int64_t)state;
    args[3] = (int64_t)len; args[4] = err;
    return aether_syscall_dispatch(AETHER_SYS_COMPUTE_COMPLETE, args);
}
static int64_t cancel_call(uint64_t task, uint64_t fence) {
    int64_t args[6] = {0,0,0,0,0,0};
    args[0] = (int64_t)task; args[1] = (int64_t)fence;
    return aether_syscall_dispatch(AETHER_SYS_COMPUTE_CANCEL, args);
}
static int64_t recover_call(uint64_t owner_filter) {
    int64_t args[6] = {0,0,0,0,0,0};
    args[0] = (int64_t)owner_filter;
    return aether_syscall_dispatch(AETHER_SYS_COMPUTE_RECOVER, args);
}

int main(void) {
    char line[512];
    setup_kernel();
    setvbuf(stdout, NULL, _IOLBF, 0);
    while (fgets(line, sizeof(line), stdin) != NULL) {
        char cmd[32]; unsigned long long a=0,b=0,c=0,d=0,e=0,f=0;
        if (sscanf(line, "%31s %llu %llu %llu %llu %llu %llu", cmd,&a,&b,&c,&d,&e,&f) < 1) continue;
        if (strcmp(cmd, "DISCOVER") == 0) {
            aether_compute_backend_desc desc[3];
            int64_t args[6] = {0,0,0,0,0,0};
            args[0] = (int64_t)(uintptr_t)desc;
            args[1] = (int64_t)sizeof(desc);
            args[2] = 3;
            int64_t n = aether_syscall_dispatch(AETHER_SYS_COMPUTE_DISCOVER, args);
            if (n < 0) { printf("ERR %lld\n", (long long)n); continue; }
            printf("DISCOVER %lld\n", (long long)n);
            for (int64_t i = 0; i < n; i++) {
                printf("DESC %llu %llu %llu %llu %llu %llu\n",
                       (unsigned long long)desc[i].domain,
                       (unsigned long long)desc[i].operations_mask,
                       (unsigned long long)desc[i].scope,
                       (unsigned long long)desc[i].flags,
                       (unsigned long long)desc[i].max_payload_bytes,
                       (unsigned long long)desc[i].cost_units);
            }
        } else if (strcmp(cmd, "SUBMIT") == 0) {
            aether_compute_request req;
            aether_compute_completion out;
            memset(&req, 0, sizeof(req)); memset(&out, 0, sizeof(out));
            req.aether_compute_request_size = (uint32_t)sizeof(req);
            req.aether_compute_request_abi_version = AETHER_COMPUTE_ABI_VERSION;
            req.task_id = a; req.owner_id = b; req.domain = c; req.operation = d;
            req.payload_length = 16u; req.timeout_ms = (e ? e : 1000u); req.cost_units = (f ? f : 1u);
            req.flags = AETHER_COMPUTE_FLAG_DETERMINISTIC; req.result_capacity = 64u;
            int64_t rc = submit_call(&req, &out);
            if (rc != 0) printf("ERR %lld\n", (long long)rc);
            else printf("SUBMIT_OK %llu %llu %llu %llu\n",
                        (unsigned long long)out.task_id, (unsigned long long)out.fence_token,
                        (unsigned long long)out.sequence, (unsigned long long)out.state);
        } else if (strcmp(cmd, "NEXT") == 0) {
            int64_t tid = next_call();
            if (tid < 0) printf("NEXT_ERR %lld\n", (long long)tid);
            else {
                aether_compute_completion out;
                int64_t rc = poll_call((uint64_t)tid, &out);
                if (rc != 0) printf("NEXT_ERR %lld\n", (long long)rc);
                else printf("NEXT_OK %lld %llu %llu\n", (long long)tid,
                            (unsigned long long)out.fence_token, (unsigned long long)out.state);
            }
        } else if (strcmp(cmd, "POLL") == 0) {
            aether_compute_completion out;
            int64_t rc = poll_call(a, &out);
            if (rc != 0) printf("ERR %lld\n", (long long)rc);
            else printf("POLL_OK %llu %llu %llu %llu %lld %llu %llu\n",
                        (unsigned long long)out.task_id, (unsigned long long)out.state,
                        (unsigned long long)out.fence_token, (unsigned long long)out.result_length,
                        (long long)out.error_code, (unsigned long long)out.sequence,
                        (unsigned long long)out.owner_id);
        } else if (strcmp(cmd, "COMPLETE") == 0) {
            int64_t rc = complete_call(a,b,c,d,(int64_t)e);
            if (rc == 0) printf("OK\n"); else printf("ERR %lld\n", (long long)rc);
        } else if (strcmp(cmd, "CANCEL") == 0) {
            int64_t rc = cancel_call(a,b);
            if (rc == 0) printf("OK\n"); else printf("ERR %lld\n", (long long)rc);
        } else if (strcmp(cmd, "RECOVER") == 0) {
            int64_t rc = recover_call(a);
            if (rc < 0) printf("ERR %lld\n", (long long)rc);
            else printf("RECOVER_OK %lld\n", (long long)rc);
        } else if (strcmp(cmd, "QUIT") == 0) {
            printf("BYE\n"); break;
        } else {
            printf("ERR 22\n");
        }
    }
    return 0;
}

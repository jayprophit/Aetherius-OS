/*
 * Aetherius kernel: versioned compute submission and completion contract.
 *
 * The native kernel owns resource admission, queueing, task state transitions,
 * fencing tokens, cancellation and recovery. This contract is deliberately
 * independent of any host-side Python bridge: the bridge may request work, but
 * it cannot bypass kernel capability checks or manufacture completion events.
 *
 * Structures crossing the boundary begin with their size and ABI version.
 * No structure contains a pointer. Buffers are addressed by explicit
 * address+length syscall arguments in the real kernel; these host-tested
 * headers model the same logical contract with fixed-width fields.
 */
#ifndef AETHER_COMPUTE_H
#define AETHER_COMPUTE_H

#include "aether/types.h"
#include "aether/syscall.h"

#ifdef __cplusplus
extern "C" {
#endif

#define AETHER_COMPUTE_ABI_VERSION 1u
#define AETHER_COMPUTE_MAX_TASKS 16u
#define AETHER_COMPUTE_MAX_PAYLOAD 65536u
#define AETHER_COMPUTE_MAX_RESULT 65536u
#define AETHER_COMPUTE_MAX_COST 1000000u
#define AETHER_COMPUTE_MAX_TIMEOUT_MS 3600000u
#define AETHER_COMPUTE_MAX_DEVICES 3u

typedef enum aether_compute_domain {
    AETHER_COMPUTE_DOMAIN_BINARY = 1,
    AETHER_COMPUTE_DOMAIN_TERNARY = 2,
    AETHER_COMPUTE_DOMAIN_QUANTUM = 3
} aether_compute_domain;

typedef enum aether_compute_state {
    AETHER_COMPUTE_QUEUED = 0,
    AETHER_COMPUTE_RUNNING = 1,
    AETHER_COMPUTE_COMPLETED = 2,
    AETHER_COMPUTE_FAILED = 3,
    AETHER_COMPUTE_CANCELLED = 4
} aether_compute_state;

typedef enum aether_compute_scope {
    AETHER_COMPUTE_SCOPE_NATIVE_HOST = 1,
    AETHER_COMPUTE_SCOPE_SIMULATED = 2
} aether_compute_scope;

#define AETHER_COMPUTE_OP_DOT 0x1u
#define AETHER_COMPUTE_OP_LINEAR 0x2u
#define AETHER_COMPUTE_OP_RUN 0x4u

#define AETHER_COMPUTE_FLAG_DETERMINISTIC 0x1u
#define AETHER_COMPUTE_FLAG_PACKED 0x2u
#define AETHER_COMPUTE_FLAG_SIMULATED 0x4u
#define AETHER_COMPUTE_FLAG_KNOWN (AETHER_COMPUTE_FLAG_DETERMINISTIC | AETHER_COMPUTE_FLAG_PACKED | AETHER_COMPUTE_FLAG_SIMULATED)

typedef struct aether_compute_request {
    AETHER_STRUCT_HEADER(aether_compute_request);
    uint64_t task_id;
    uint64_t owner_id;
    uint64_t domain;
    uint64_t operation;
    uint64_t payload_length;
    uint64_t timeout_ms;
    uint64_t cost_units;
    uint64_t flags;
    uint64_t result_capacity;
} aether_compute_request;

typedef struct aether_compute_completion {
    AETHER_STRUCT_HEADER(aether_compute_completion);
    uint64_t task_id;
    uint64_t owner_id;
    uint64_t domain;
    uint64_t operation;
    uint64_t state;
    int64_t error_code;
    uint64_t fence_token;
    uint64_t sequence;
    uint64_t result_length;
} aether_compute_completion;

typedef struct aether_compute_backend_desc {
    AETHER_STRUCT_HEADER(aether_compute_backend_desc);
    uint64_t domain;
    uint64_t operations_mask;
    uint64_t scope;
    uint64_t flags;
    uint64_t max_payload_bytes;
    uint64_t cost_units;
} aether_compute_backend_desc;

/* Kernel-internal API (freestanding C build; not user-space). */
void aether_compute_init(void);
int aether_compute_register_syscalls(void);

#ifdef __cplusplus
}
#endif

#endif /* AETHER_COMPUTE_H */

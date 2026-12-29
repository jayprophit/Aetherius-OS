/*
 * Aetherius kernel: native compute submission, scheduling, completion,
 * cancellation, recovery and device discovery contracts.
 *
 * This is kernel-local execution management. It performs admission and
 * deterministic state transitions in kernel memory; it does not claim that
 * host-side Python executors or simulated backends are physical hardware.
 */
#include "aether/compute.h"
#include "aether/kernel.h"

typedef struct aether_compute_slot {
    int used;
    aether_compute_request request;
    aether_compute_completion completion;
} aether_compute_slot;

static aether_compute_slot g_compute_slots[AETHER_COMPUTE_MAX_TASKS];
static uint64_t g_compute_next_sequence = 1u;

static aether_compute_slot *compute_find_slot(uint64_t task_id) {
    for (size_t i = 0u; i < AETHER_COMPUTE_MAX_TASKS; i++) {
        if (g_compute_slots[i].used && g_compute_slots[i].request.task_id == task_id) {
            return &g_compute_slots[i];
        }
    }
    return 0;
}

static aether_compute_completion *compute_find_completion(uint64_t task_id) {
    aether_compute_slot *slot = compute_find_slot(task_id);
    return slot != 0 ? &slot->completion : 0;
}

static int compute_domain_accepts_op(uint64_t domain, uint64_t operation) {
    if (domain == (uint64_t)AETHER_COMPUTE_DOMAIN_BINARY ||
        domain == (uint64_t)AETHER_COMPUTE_DOMAIN_TERNARY) {
        return operation == (uint64_t)AETHER_COMPUTE_OP_DOT ||
               operation == (uint64_t)AETHER_COMPUTE_OP_LINEAR;
    }
    if (domain == (uint64_t)AETHER_COMPUTE_DOMAIN_QUANTUM) {
        return operation == (uint64_t)AETHER_COMPUTE_OP_RUN;
    }
    return 0;
}

static int compute_has_capability(void) {
    return aether_syscall_has_capability(AETHER_CAP_COMPUTE);
}

void aether_compute_init(void) {
    for (size_t i = 0u; i < AETHER_COMPUTE_MAX_TASKS; i++) {
        g_compute_slots[i].used = 0;
    }
    g_compute_next_sequence = 1u;
}

static int64_t compute_submit_handler(int64_t *args) {
    const aether_compute_request *req_ptr;
    aether_compute_completion *out_ptr;
    aether_compute_request request;
    aether_compute_completion completion;
    const uint64_t req_len = (uint64_t)args[1];
    const uint64_t out_cap = (uint64_t)args[3];
    size_t free_index = AETHER_COMPUTE_MAX_TASKS;

    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    if (args[0] == 0 || args[2] == 0) {
        return AETHER_EFAULT;
    }
    if (req_len != (uint64_t)sizeof(aether_compute_request) ||
        out_cap != (uint64_t)sizeof(aether_compute_completion)) {
        return AETHER_EPROTO;
    }
    req_ptr = (const aether_compute_request *)(uintptr_t)args[0];
    out_ptr = (aether_compute_completion *)(uintptr_t)args[2];
    for (size_t i = 0u; i < sizeof(request); i++) {
        ((unsigned char *)&request)[i] = ((const unsigned char *)req_ptr)[i];
    }
    if (request.aether_compute_request_size != (uint32_t)sizeof(aether_compute_request) ||
        request.aether_compute_request_abi_version != AETHER_COMPUTE_ABI_VERSION) {
        return AETHER_EPROTO;
    }
    /* NEXT returns a signed task id; negative values are error codes. */
    if (request.task_id == 0u || request.task_id > (uint64_t)INT64_MAX || request.owner_id == 0u) {
        return AETHER_EINVAL;
    }
    if (!compute_domain_accepts_op(request.domain, request.operation)) {
        return AETHER_ENOTSUP;
    }
    if (request.payload_length > (uint64_t)AETHER_COMPUTE_MAX_PAYLOAD ||
        request.result_capacity > (uint64_t)AETHER_COMPUTE_MAX_RESULT) {
        return AETHER_EOVERFLOW;
    }
    if (request.timeout_ms == 0u || request.timeout_ms > (uint64_t)AETHER_COMPUTE_MAX_TIMEOUT_MS) {
        return AETHER_EINVAL;
    }
    if (request.cost_units == 0u || request.cost_units > (uint64_t)AETHER_COMPUTE_MAX_COST) {
        return AETHER_EINVAL;
    }
    if ((request.flags & ~(uint64_t)AETHER_COMPUTE_FLAG_KNOWN) != 0u) {
        return AETHER_EINVAL;
    }
    if (compute_find_completion(request.task_id) != 0) {
        return AETHER_EBUSY;
    }
    for (size_t i = 0u; i < AETHER_COMPUTE_MAX_TASKS; i++) {
        if (!g_compute_slots[i].used) {
            free_index = i;
            break;
        }
    }
    if (free_index == AETHER_COMPUTE_MAX_TASKS) {
        return AETHER_ENOSPC;
    }
    completion.aether_compute_completion_size = (uint32_t)sizeof(aether_compute_completion);
    completion.aether_compute_completion_abi_version = AETHER_COMPUTE_ABI_VERSION;
    completion.task_id = request.task_id;
    completion.owner_id = request.owner_id;
    completion.domain = request.domain;
    completion.operation = request.operation;
    completion.state = (uint64_t)AETHER_COMPUTE_QUEUED;
    completion.error_code = 0;
    completion.fence_token = 0xA37E000000000000ull | g_compute_next_sequence;
    completion.sequence = g_compute_next_sequence;
    completion.result_length = 0u;
    g_compute_next_sequence += 1u;
    g_compute_slots[free_index].used = 1;
    g_compute_slots[free_index].request = request;
    g_compute_slots[free_index].completion = completion;
    for (size_t i = 0u; i < sizeof(completion); i++) {
        ((unsigned char *)out_ptr)[i] = ((const unsigned char *)&completion)[i];
    }
    return 0;
}

static int64_t compute_poll_handler(int64_t *args) {
    aether_compute_completion *out_ptr;
    aether_compute_completion *found;
    const uint64_t task_id = (uint64_t)args[0];
    const uint64_t out_cap = (uint64_t)args[2];

    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    if (args[1] == 0) {
        return AETHER_EFAULT;
    }
    if (out_cap != (uint64_t)sizeof(aether_compute_completion)) {
        return AETHER_EPROTO;
    }
    if (task_id == 0u) {
        return AETHER_EINVAL;
    }
    found = compute_find_completion(task_id);
    if (found == 0) {
        return AETHER_ENOENT;
    }
    out_ptr = (aether_compute_completion *)(uintptr_t)args[1];
    for (size_t i = 0u; i < sizeof(*out_ptr); i++) {
        ((unsigned char *)out_ptr)[i] = ((const unsigned char *)found)[i];
    }
    return 0;
}

static int64_t compute_next_handler(int64_t *args) {
    uint64_t best_sequence = 0u;
    size_t best_index = AETHER_COMPUTE_MAX_TASKS;
    (void)args;
    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    for (size_t i = 0u; i < AETHER_COMPUTE_MAX_TASKS; i++) {
        if (g_compute_slots[i].used &&
            g_compute_slots[i].completion.state == (uint64_t)AETHER_COMPUTE_QUEUED &&
            (best_index == AETHER_COMPUTE_MAX_TASKS ||
             g_compute_slots[i].completion.sequence < best_sequence)) {
            best_sequence = g_compute_slots[i].completion.sequence;
            best_index = i;
        }
    }
    if (best_index == AETHER_COMPUTE_MAX_TASKS) {
        return AETHER_EAGAIN;
    }
    g_compute_slots[best_index].completion.state = (uint64_t)AETHER_COMPUTE_RUNNING;
    return (int64_t)g_compute_slots[best_index].request.task_id;
}

static int64_t compute_complete_handler(int64_t *args) {
    aether_compute_completion *completion;
    aether_compute_slot *slot;
    const uint64_t task_id = (uint64_t)args[0];
    const uint64_t fence = (uint64_t)args[1];
    const uint64_t target_state = (uint64_t)args[2];
    const uint64_t result_length = (uint64_t)args[3];
    const int64_t error_code = args[4];

    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    if (task_id == 0u) {
        return AETHER_EINVAL;
    }
    slot = compute_find_slot(task_id);
    if (slot == 0) {
        return AETHER_ENOENT;
    }
    completion = &slot->completion;
    if (completion->fence_token != fence) {
        return AETHER_EDENIED;
    }
    if (completion->state != (uint64_t)AETHER_COMPUTE_RUNNING) {
        return AETHER_EBUSY;
    }
    if (target_state != (uint64_t)AETHER_COMPUTE_COMPLETED &&
        target_state != (uint64_t)AETHER_COMPUTE_FAILED) {
        return AETHER_EINVAL;
    }
    if (result_length > slot->request.result_capacity ||
        result_length > (uint64_t)AETHER_COMPUTE_MAX_RESULT) {
        return AETHER_EOVERFLOW;
    }
    if (target_state == (uint64_t)AETHER_COMPUTE_COMPLETED && error_code != 0) {
        return AETHER_EINVAL;
    }
    if (target_state == (uint64_t)AETHER_COMPUTE_FAILED && error_code == 0) {
        return AETHER_EINVAL;
    }
    completion->state = target_state;
    completion->result_length = result_length;
    completion->error_code = error_code;
    return 0;
}

static int64_t compute_cancel_handler(int64_t *args) {
    aether_compute_completion *completion;
    const uint64_t task_id = (uint64_t)args[0];
    const uint64_t fence = (uint64_t)args[1];

    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    if (task_id == 0u) {
        return AETHER_EINVAL;
    }
    completion = compute_find_completion(task_id);
    if (completion == 0) {
        return AETHER_ENOENT;
    }
    if (completion->fence_token != fence) {
        return AETHER_EDENIED;
    }
    if (completion->state == (uint64_t)AETHER_COMPUTE_CANCELLED) {
        return 0;
    }
    if (completion->state != (uint64_t)AETHER_COMPUTE_QUEUED &&
        completion->state != (uint64_t)AETHER_COMPUTE_RUNNING) {
        return AETHER_EBUSY;
    }
    completion->state = (uint64_t)AETHER_COMPUTE_CANCELLED;
    completion->error_code = 0;
    completion->result_length = 0u;
    return 0;
}

static int64_t compute_recover_handler(int64_t *args) {
    const uint64_t owner_filter = (uint64_t)args[0];
    int64_t recovered = 0;
    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    for (size_t i = 0u; i < AETHER_COMPUTE_MAX_TASKS; i++) {
        if (g_compute_slots[i].used &&
            g_compute_slots[i].completion.state == (uint64_t)AETHER_COMPUTE_RUNNING &&
            (owner_filter == 0u || g_compute_slots[i].request.owner_id == owner_filter)) {
            g_compute_slots[i].completion.state = (uint64_t)AETHER_COMPUTE_FAILED;
            g_compute_slots[i].completion.error_code = AETHER_EIO;
            g_compute_slots[i].completion.result_length = 0u;
            recovered += 1;
        }
    }
    return recovered;
}

static int64_t compute_discover_handler(int64_t *args) {
    aether_compute_backend_desc *out_ptr;
    aether_compute_backend_desc desc;
    const uint64_t out_cap = (uint64_t)args[1];
    const uint64_t max_count = (uint64_t)args[2];
    uint64_t count = 0u;

    if (!compute_has_capability()) {
        return AETHER_EDENIED;
    }
    if (args[0] == 0) {
        return AETHER_EFAULT;
    }
    if (max_count == 0u || max_count > (uint64_t)AETHER_COMPUTE_MAX_DEVICES) {
        return AETHER_EINVAL;
    }
    /* Check all descriptors before the first write. max_count has already
     * been bounded to MAX_DEVICES, so multiplication cannot overflow. */
    if (args[1] < 0 || out_cap < max_count * (uint64_t)sizeof(aether_compute_backend_desc)) {
        return AETHER_EPROTO;
    }
    out_ptr = (aether_compute_backend_desc *)(uintptr_t)args[0];
    for (uint64_t i = 0u; i < AETHER_COMPUTE_MAX_DEVICES && i < max_count; i++) {
        desc.aether_compute_backend_desc_size = (uint32_t)sizeof(aether_compute_backend_desc);
        desc.aether_compute_backend_desc_abi_version = AETHER_COMPUTE_ABI_VERSION;
        desc.operations_mask = 0u;
        desc.flags = (uint64_t)AETHER_COMPUTE_FLAG_DETERMINISTIC;
        desc.max_payload_bytes = (uint64_t)AETHER_COMPUTE_MAX_PAYLOAD;
        desc.cost_units = 1u;
        if (i == 0u) {
            desc.domain = (uint64_t)AETHER_COMPUTE_DOMAIN_BINARY;
            desc.scope = (uint64_t)AETHER_COMPUTE_SCOPE_NATIVE_HOST;
            desc.operations_mask = (uint64_t)(AETHER_COMPUTE_OP_DOT | AETHER_COMPUTE_OP_LINEAR);
            desc.flags |= (uint64_t)AETHER_COMPUTE_FLAG_PACKED;
        } else if (i == 1u) {
            desc.domain = (uint64_t)AETHER_COMPUTE_DOMAIN_TERNARY;
            desc.scope = (uint64_t)AETHER_COMPUTE_SCOPE_SIMULATED;
            desc.operations_mask = (uint64_t)(AETHER_COMPUTE_OP_DOT | AETHER_COMPUTE_OP_LINEAR);
            desc.flags |= (uint64_t)(AETHER_COMPUTE_FLAG_PACKED | AETHER_COMPUTE_FLAG_SIMULATED);
        } else {
            desc.domain = (uint64_t)AETHER_COMPUTE_DOMAIN_QUANTUM;
            desc.scope = (uint64_t)AETHER_COMPUTE_SCOPE_SIMULATED;
            desc.operations_mask = (uint64_t)AETHER_COMPUTE_OP_RUN;
            desc.flags |= (uint64_t)AETHER_COMPUTE_FLAG_SIMULATED;
            desc.cost_units = 2u;
        }
        for (size_t b = 0u; b < sizeof(desc); b++) {
            ((unsigned char *)&out_ptr[count])[b] = ((const unsigned char *)&desc)[b];
        }
        count += 1u;
    }
    return (int64_t)count;
}

int aether_compute_register_syscalls(void) {
    if (aether_syscall_register(AETHER_SYS_COMPUTE_SUBMIT, compute_submit_handler) != 0) {
        return -1;
    }
    if (aether_syscall_register(AETHER_SYS_COMPUTE_POLL, compute_poll_handler) != 0) {
        return -1;
    }
    if (aether_syscall_register(AETHER_SYS_COMPUTE_NEXT, compute_next_handler) != 0) {
        return -1;
    }
    if (aether_syscall_register(AETHER_SYS_COMPUTE_COMPLETE, compute_complete_handler) != 0) {
        return -1;
    }
    if (aether_syscall_register(AETHER_SYS_COMPUTE_CANCEL, compute_cancel_handler) != 0) {
        return -1;
    }
    if (aether_syscall_register(AETHER_SYS_COMPUTE_RECOVER, compute_recover_handler) != 0) {
        return -1;
    }
    if (aether_syscall_register(AETHER_SYS_COMPUTE_DISCOVER, compute_discover_handler) != 0) {
        return -1;
    }
    return 0;
}

/*
 * C UEFI Stage-0 firmware diagnostics; not a kernel or OS loader.
 * No ExitBootServices, interrupts, privileged execution or memory ownership.
 */
#include <efi.h>
#include <efilib.h>

#define MAP_LIMIT ((UINTN)1024 * 1024)
#define PAGE_BYTES ((UINT64)4096)
#define MAX_U64 (~(UINT64)0)

EFI_STATUS efi_main(EFI_HANDLE image, EFI_SYSTEM_TABLE *system);

EFI_STATUS efi_main(EFI_HANDLE image, EFI_SYSTEM_TABLE *system)
{
    EFI_MEMORY_DESCRIPTOR *map = NULL;
    UINTN map_size = 0, key = 0, stride = 0, count = 0;
    UINT32 version = 0;
    UINT64 conventional_pages = 0;
    EFI_STATUS status;
    UINTN fail_stage = 1, fail_index = 0;
    UINT64 fail_start = 0, fail_pages = 0;

    InitializeLib(image, system);
    Print(L"AETHERIUS-C-UEFI-STAGE0\r\n");
    status = uefi_call_wrapper(BS->GetMemoryMap, 5, &map_size, NULL,
                               &key, &stride, &version);
    if (status != EFI_BUFFER_TOO_SMALL || map_size == 0 || map_size > MAP_LIMIT)
        goto failed;

    /* A fixed upper bound permits the allocation itself to expand the map.
       Any later growth beyond the bound fails closed. */
    fail_stage = 2;
    status = uefi_call_wrapper(BS->AllocatePool, 3, EfiLoaderData, MAP_LIMIT,
                               (VOID **)&map);
    if (EFI_ERROR(status) || map == NULL)
        goto failed;
    fail_stage = 3;
    map_size = MAP_LIMIT;
    status = uefi_call_wrapper(BS->GetMemoryMap, 5, &map_size, map,
                               &key, &stride, &version);
    if (EFI_ERROR(status))
        goto failed;
    fail_stage = 4;
    if (version != EFI_MEMORY_DESCRIPTOR_VERSION ||
        stride < sizeof(EFI_MEMORY_DESCRIPTOR) || map_size == 0 ||
        map_size > MAP_LIMIT || map_size % stride != 0)
        goto failed;

    count = map_size / stride;
    for (UINTN i = 0; i < count; i++) {
        EFI_MEMORY_DESCRIPTOR entry;
        /* UEFI can return extended descriptors and arbitrary stride.
         * Copy the bounded wire bytes directly: GNU-EFI 4's packaged
         * CopyMem alias can have the firmware ABI while the C header's
         * wrapper mode declares it with the compiler's native ABI. */
        const UINT8 *wire = (const UINT8 *)map + i * stride;
        UINT8 *local = (UINT8 *)&entry;
        for (UINTN byte = 0; byte < sizeof(entry); byte++)
            local[byte] = wire[byte];
        fail_stage = 5;
        fail_index = i;
        fail_start = entry.PhysicalStart;
        fail_pages = entry.NumberOfPages;
        if (entry.PhysicalStart % PAGE_BYTES != 0 ||
            entry.NumberOfPages > (MAX_U64 - entry.PhysicalStart) / PAGE_BYTES)
            goto failed;
        if (entry.Type == EfiConventionalMemory) {
            fail_stage = 6;
            if (entry.NumberOfPages > MAX_U64 - conventional_pages)
                goto failed;
            conventional_pages += entry.NumberOfPages;
        }
    }
    fail_stage = 7;
    if (conventional_pages == 0)
        goto failed;
    fail_stage = 8;
    status = uefi_call_wrapper(BS->FreePool, 1, map);
    map = NULL;
    if (EFI_ERROR(status))
        goto failed;

    Print(L"C-STAGE0-MEMMAP: descriptors=%lu conventional_pages=%lu\r\n",
          (UINT64)count, conventional_pages);
    Print(L"C-STAGE0-RETURN: firmware services retained\r\n");
    return EFI_SUCCESS;

failed:
    if (map != NULL)
        (void)uefi_call_wrapper(BS->FreePool, 1, map);
    Print(L"C-STAGE0-DIAG: stage=%lu status=%r size=%lu stride=%lu version=%u descriptor_size=%lu\r\n",
          (UINT64)fail_stage, status, (UINT64)map_size, (UINT64)stride,
          version, (UINT64)sizeof(EFI_MEMORY_DESCRIPTOR));
    Print(L"C-STAGE0-DIAG: index=%lu start=%lx pages=%lx\r\n",
          (UINT64)fail_index, fail_start, fail_pages);
    Print(L"C-STAGE0-FAIL: invalid or unavailable firmware memory snapshot\r\n");
    return EFI_ABORTED;
}

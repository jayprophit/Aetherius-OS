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

    InitializeLib(image, system);
    Print(L"AETHERIUS-C-UEFI-STAGE0\r\n");
    status = uefi_call_wrapper(BS->GetMemoryMap, 5, &map_size, NULL,
                               &key, &stride, &version);
    if (status != EFI_BUFFER_TOO_SMALL || map_size == 0 || map_size > MAP_LIMIT)
        goto failed;

    /* A fixed upper bound permits the allocation itself to expand the map.
       Any later growth beyond the bound fails closed. */
    status = uefi_call_wrapper(BS->AllocatePool, 3, EfiLoaderData, MAP_LIMIT,
                               (VOID **)&map);
    if (EFI_ERROR(status) || map == NULL)
        goto failed;
    map_size = MAP_LIMIT;
    status = uefi_call_wrapper(BS->GetMemoryMap, 5, &map_size, map,
                               &key, &stride, &version);
    if (EFI_ERROR(status) || version != EFI_MEMORY_DESCRIPTOR_VERSION ||
        stride < sizeof(EFI_MEMORY_DESCRIPTOR) || map_size == 0 ||
        map_size > MAP_LIMIT || map_size % stride != 0)
        goto failed;

    count = map_size / stride;
    for (UINTN i = 0; i < count; i++) {
        EFI_MEMORY_DESCRIPTOR entry;
        /* UEFI can return extended descriptors and arbitrary stride. */
        CopyMem(&entry, (UINT8 *)map + i * stride, sizeof(entry));
        if (entry.PhysicalStart % PAGE_BYTES != 0 ||
            entry.NumberOfPages > (MAX_U64 - entry.PhysicalStart) / PAGE_BYTES)
            goto failed;
        if (entry.Type == EfiConventionalMemory) {
            if (entry.NumberOfPages > MAX_U64 - conventional_pages)
                goto failed;
            conventional_pages += entry.NumberOfPages;
        }
    }
    if (conventional_pages == 0)
        goto failed;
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
    Print(L"C-STAGE0-FAIL: invalid or unavailable firmware memory snapshot\r\n");
    return EFI_ABORTED;
}

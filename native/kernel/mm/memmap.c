/*
 * Aetherius kernel: UEFI memory-map snapshot.
 *
 * The kernel asks the firmware's Boot Services for the current memory map
 * into a static buffer owned by the kernel. Stage-0 deliberately does NOT
 * call ExitBootServices yet: that transition needs a page-table and GDT
 * handover this milestone does not claim. What is recorded here is the
 * genuine descriptor count and descriptor size the firmware returned.
 */

#include "aether/machine.h"
#include "aether/types.h"

#include <efi.h>

#define AETHER_MEMMAP_BUFFER_BYTES 16384u

static uint8_t aether_memmap_buffer[AETHER_MEMMAP_BUFFER_BYTES] __attribute__((aligned(16)));

int aether_memmap_snapshot(void *system_table, uint64_t *regions, uint64_t *descriptor_size)
{
    EFI_SYSTEM_TABLE *st;
    EFI_BOOT_SERVICES *bs;
    EFI_MEMORY_DESCRIPTOR *map;
    UINTN map_size = (UINTN)AETHER_MEMMAP_BUFFER_BYTES;
    UINTN map_key = 0;
    UINTN desc_size = 0;
    UINT32 desc_version = 0;
    EFI_STATUS status;

    if (system_table == (void *)0 || regions == (uint64_t *)0 || descriptor_size == (uint64_t *)0) {
        return -1;
    }
    st = (EFI_SYSTEM_TABLE *)system_table;
    bs = st->BootServices;
    if (bs == (EFI_BOOT_SERVICES *)0 || bs->GetMemoryMap == (EFI_GET_MEMORY_MAP)0) {
        return -2;
    }
    map = (EFI_MEMORY_DESCRIPTOR *)(void *)&aether_memmap_buffer[0];
    status = bs->GetMemoryMap(&map_size, map, &map_key, &desc_size, &desc_version);
    if (status != EFI_SUCCESS) {
        return -3;
    }
    if (desc_size == 0u) {
        return -4;
    }
    *descriptor_size = (uint64_t)desc_size;
    *regions = (uint64_t)(map_size / desc_size);
    return 0;
}

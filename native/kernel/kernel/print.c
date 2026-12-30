/*
 * Aetherius kernel: COM1 serial diagnostics.
 *
 * Driven directly through port I/O so it works before any firmware or
 * service is available, and on the fault path. This is the console the
 * hosted QEMU qualification reads.
 */

#include "aether/machine.h"
#include "aether/print.h"

#define AETHER_COM1 0x3F8u

static int aether_serial_ready = 0;

void aether_serial_init(void)
{
    if (aether_serial_ready) {
        return;
    }
    aether_outb((uint16_t)(AETHER_COM1 + 1u), 0x00u); /* interrupt enable: none */
    aether_outb((uint16_t)(AETHER_COM1 + 3u), 0x80u); /* line control: DLAB on */
    aether_outb((uint16_t)(AETHER_COM1 + 0u), 0x01u); /* divisor low: 115200 */
    aether_outb((uint16_t)(AETHER_COM1 + 1u), 0x00u); /* divisor high */
    aether_outb((uint16_t)(AETHER_COM1 + 3u), 0x03u); /* 8 bits, no parity, 1 stop */
    aether_outb((uint16_t)(AETHER_COM1 + 2u), 0xC7u); /* FIFO enable and clear */
    aether_outb((uint16_t)(AETHER_COM1 + 4u), 0x0Bu); /* DTR, RTS, OUT2 */
    aether_serial_ready = 1;
}

void aether_serial_putc(char c)
{
    aether_serial_init();
    while ((aether_inb((uint16_t)(AETHER_COM1 + 5u)) & 0x20u) == 0u) {
        /* wait for the transmitter holding register to drain */
    }
    aether_outb(AETHER_COM1, (uint8_t)c);
}

void aether_serial_puts(const char *text)
{
    if (text == (const char *)0) {
        return;
    }
    while (*text != '\0') {
        aether_serial_putc(*text);
        text++;
    }
}

void aether_serial_write(const char *data, size_t length)
{
    size_t i;
    if (data == (const char *)0) {
        return;
    }
    for (i = 0; i < length; i++) {
        aether_serial_putc(data[i]);
    }
}

void aether_serial_put_u32(uint32_t value)
{
    char digits[11];
    int count = 0;
    if (value == 0u) {
        aether_serial_putc('0');
        return;
    }
    while (value > 0u && count < 10) {
        digits[count] = (char)('0' + (char)(value % 10u));
        value /= 10u;
        count++;
    }
    while (count > 0) {
        count--;
        aether_serial_putc(digits[count]);
    }
}

void aether_serial_put_u64(uint64_t value)
{
    char digits[21];
    int count = 0;
    if (value == 0u) {
        aether_serial_putc('0');
        return;
    }
    while (value > 0u && count < 20) {
        digits[count] = (char)('0' + (char)(value % 10u));
        value /= 10u;
        count++;
    }
    while (count > 0) {
        count--;
        aether_serial_putc(digits[count]);
    }
}

void aether_serial_put_hex64(uint64_t value)
{
    static const char hex[] = "0123456789abcdef";
    int shift;
    aether_serial_puts("0x");
    for (shift = 60; shift >= 0; shift -= 4) {
        aether_serial_putc(hex[(value >> (uint32_t)shift) & 0xFu]);
    }
}

void aether_serial_putnl(void)
{
    aether_serial_puts("\r\n");
}

AETHER_NORETURN void aether_halt(void)
{
    for (;;) {
        __asm__ volatile("cli\n\thlt");
    }
}

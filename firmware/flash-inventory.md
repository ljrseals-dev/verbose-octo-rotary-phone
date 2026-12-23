# Firmware storage inventory

No flash device has been physically identified. No dump has been acquired.

| ID | Candidate function | Manufacturer/part | Voltage | Capacity | Interface | Bus owner | Status |
|---|---|---|---|---|---|---|---|
| FLASH-001 | GPU VBIOS | UNKNOWN | UNKNOWN | UNKNOWN | candidate SPI NOR | UNKNOWN | EXPECTED |
| FLASH-002 | BMC firmware | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |
| FLASH-003 | DPU firmware | UNKNOWN | UNKNOWN | UNKNOWN | candidate SPI NOR/eMMC by SKU only | UNKNOWN | UNKNOWN |
| FLASH-004 | EEPROM/FRU | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN | UNKNOWN |

## Identification gate
Do not connect a programmer until exact part marking, datasheet, supply voltage, pinout, capacity, board bus topology and bus ownership are established. Check for multiple masters, in-circuit loading, power-off backfeed, isolation requirements and protection circuitry.

Never infer 1.8 V or 3.3 V from package size or convention. Measure programmer output voltage using a calibrated meter and safe test load before connection.

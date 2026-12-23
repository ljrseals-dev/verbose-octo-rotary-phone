# Raspberry Pi Pico 2 controller architecture

## Purpose
Candidate supervised instrumentation controller. Initial role is offline software development, USB host diagnostics and simulated measurement workflows only. It is not an approved electrical interface to the donor board.

## RP2350 capability reference
RP2350 documentation lists dual Cortex-M33 or Hazard3 processor options, 520 kB SRAM, UART, SPI, I2C, USB, PIO and GPIO. The datasheet describes GPIO as 5 V-tolerant when powered and 3.3 V-failsafe when unpowered; IOVDD nominal range is 1.8–3.3 V. These chip characteristics do not authorize connection to an unknown board net or eliminate sequencing/back-power risks.

## Architecture
- USB CDC for host command/log transport.
- Explicit command allowlist; default passive, outputs disabled.
- Hardware-independent HAL for GPIO/SPI/I2C/UART.
- Mock HAL for host tests; no physical pin activity in mock mode.
- Independent watchdog and fail-safe state.
- No automatic probing, bus scanning, reset pulsing, flash writes or power control.
- Any future board interface requires reviewed level translation, current limiting, isolation/buffering where appropriate and a keyed harness.

No RP2350 GPIO is assigned to a board signal. Do not assume Pico header pin equals RP2350 GPIO. Do not power donor board from Pico or Pico from unknown board rail.

References:
- RP2350 datasheet: https://datasheets.raspberrypi.com/rp2350/rp2350-datasheet.pdf
- Pico 2 documentation: https://www.raspberrypi.com/documentation/microcontrollers/pico-series.html

Architecture proposal only. Physical connections: NONE. Hardware tests: NOT RUN.

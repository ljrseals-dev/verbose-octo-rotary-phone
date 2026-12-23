# Pico 2 firmware design — passive skeleton specification

## Build modes
- mock: host simulation; all board I/O intercepted by fake HAL.
- pico2-passive: RP2350 firmware with USB CDC diagnostics and no donor-board GPIO outputs enabled.
- board-interface: future target requiring separate reviewed interface manifest and explicit approval; not part of this phase.

## Requirements
- Pin SDK/compiler versions in build metadata.
- GPIO initialization sets all unassigned pins input/high impedance.
- Output enable requires allowlisted pin and validated interface descriptor; default allowlist empty.
- No generic I2C/SPI/UART/GPIO scan.
- No flash write, erase, unlock or firmware-update command.
- Watchdog recovery and USB logging.
- Structured logs include monotonic timestamp, firmware version, build hash, mode and command result.
- Unit tests exercise state machine and command validation through mock HAL.
- Firmware compile and physical Pico tests recorded separately.

Specification only. No Pico firmware source/build target exists at baseline. Firmware not compiled or flashed. Pico physical validation: NOT RUN.

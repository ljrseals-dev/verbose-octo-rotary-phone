# Read-only firmware preservation procedure

This is a gated workflow, not permission to attach a programmer. No flash part, voltage or bus topology is known.

## Preconditions — all required
1. Read exact flash manufacturer and full part number from legible marking.
2. Obtain manufacturer's datasheet; confirm supply voltage, pinout, capacity, protocol and absolute maximum ratings.
3. Establish board power source and whether target must be isolated.
4. Establish all bus masters and prove no contention with BMC/GPU/DPU/host.
5. Review in-circuit safety; if isolation is needed, create a separate approved procedure.
6. Verify programmer output voltage with calibrated meter and known-safe load.
7. Verify programmer pinout, ground reference, current limits and no unintended power injection.
8. Obtain explicit approval for the exact device and setup.

## Acquisition
- Use read-only commands; disable write/erase in tool configuration where possible.
- Record programmer model/revision, firmware/software version, command, adapter, measured I/O voltage, board power state and operator.
- Acquire at least two independent reads; compare byte-for-byte. If different, stop and investigate contention, power or read errors.
- Calculate SHA-256 for each raw image.
- Preserve raw dumps immutably; analyze copies only.
- Do not publish dumps containing secrets, keys, credentials or proprietary data.

## Stop conditions
Unknown marking/voltage, unexpected current, active bus contention, inconsistent reads or unplanned board power state means STOP. No write, erase, unlock, unprotect or bootloader update is authorized.

Current status: no acquisition, no programmer connected, no write/erase authorized.

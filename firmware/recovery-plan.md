# Firmware recovery plan

No verified backup, identified flash device, confirmed boot chain or board-specific recovery connector/strap map exists. Recovery capability is UNKNOWN.

## Preparation gates
- Identify every boot-critical nonvolatile device and exact part number.
- Acquire and hash read-only backups using the approved procedure.
- Record board revision, boot straps, recovery modes, flash layout, firmware version and dependencies from authoritative board documentation.
- Establish independent BMC/GPU/DPU/host recovery paths.
- Confirm vendor-supported recovery before any modification.
- Preserve known-good images and rollback plan with verified hashes.

No erase, write, flash replacement, bootloader change, strap change, reset override or power-sequencing modification is allowed in this phase.

Recovery acceptance requires a controlled exercise on an approved sacrificial target, with pre/post hashes, exact commands, logs, board identity and independent review. Do not test recovery on the donor board during initial investigation.

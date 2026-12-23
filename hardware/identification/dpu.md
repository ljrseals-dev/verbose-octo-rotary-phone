# DPU identification

**Current status: INFERRED.** The survey claims one NVIDIA BlueField-2 DPU, but no readable package marking, OPN, PCI identity, firmware output or assembly record is present.

BlueField-2 documentation describes multiple variants. Depending on SKU, features include Arm Cortex-A72 cores, DDR4, PCIe Gen4, QSFP56 networking, and variant-specific storage. Those features cannot be assigned to this board until its exact OPN/SKU is established.

Two QSFP-style cages are consistent with some dual-port BlueField-2 variants but are not unique evidence.

## Required evidence
- Full DPU package/module marking and OPN.
- PCB silkscreen, revision, assembly number and vendor identity.
- PCI vendor/device/subsystem IDs from intended host.
- Firmware inventory/version.
- Memory, flash, EEPROM and eMMC markings.
- Connector-to-DPU routing evidence.

References:
- NVIDIA BlueField-2 datasheet: https://www.nvidia.com/content/dam/en-zz/Solutions/Data-Center/documents/datasheet-nvidia-bluefield-2-dpu.pdf
- Hardware guide: https://networking-docs.nvidia.com/bluefield2hw/introduction
- Supported interfaces: https://networking-docs.nvidia.com/bluefield2hw/supported-interfaces

Exact DPU SKU, memory population, storage, PCIe topology, power draw and cooling remain UNKNOWN / NOT VERIFIED.

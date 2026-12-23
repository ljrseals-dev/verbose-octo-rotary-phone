# GPU identification

**Current status: INFERRED.** The inventory claims a GA100 GPU and 24 GB HBM2e, but no package marking, board part number, PCI ID, VBIOS identity or physical evidence establishes the claim.

NVIDIA's official A30 datasheet specifies 24 GB HBM2, 933 GB/s bandwidth, PCIe Gen4 and 165 W maximum TDP. It does not establish that this board contains an A30, and does not support describing A30 memory as HBM2e. The board's GPU model is still unknown.

## Required evidence
1. Legible GPU package marking and package context.
2. Board manufacturer/model/PCB revision and assembly identifier.
3. PCI vendor/device/subsystem IDs from a correctly powered intended host, if safe.
4. Read-only VBIOS identity and hash.
5. NVIDIA documentation matching the exact device ID and board SKU.
6. Memory stack/package evidence.

Do not use generic A30 power or cooling values as board acceptance limits until the exact product is identified.

References:
- NVIDIA A30 datasheet: https://www.nvidia.com/content/dam/en-zz/Solutions/data-center/products/a30-gpu/pdf/a30-datasheet.pdf
- A30 product page: https://www.nvidia.com/en-us/data-center/products/a30-gpu/

GPU model, stepping, memory type/capacity, PCIe topology, firmware device, power budget and thermal limits: NOT VERIFIED.

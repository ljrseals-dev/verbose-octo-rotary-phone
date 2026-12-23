# Board survey — evidence-limited baseline

**PHOTO INVENTORY ONLY. No nets traced. No schematic fabricated.**

“AST2500 / NVIDIA A30X” is a working project label, not a verified OEM model or PCB revision. No board label, serial, assembly drawing, schematic, or source photo is present in the audited repository tree.

| Reported observation | Count | Status | Limitation |
|---|---:|---|---|
| ASPEED AST2500 package marking | 1 | OBSERVED (reported) | Photo 1000004585 absent |
| QSFP-style cages | 2 | OBSERVED (reported) | Photo 1000004584 absent; connector family unconfirmed |
| RJ45 connector | 1 | OBSERVED (reported) | Electrical role not traced |
| Gold coax connectors | 2 | OBSERVED (reported) | Function and impedance unknown |
| BlueField-2 DPU | 1 | INFERRED | No readable package/board marking |
| GA100 GPU | 1 | INFERRED | No readable package/board marking |
| GPU SPI NOR | unknown | EXPECTED | Not located or identified |
| BMC/DPU flash | unknown | UNKNOWN | Count and topology unknown |
| DRAM | unknown | UNKNOWN | Markings and topology unknown |
| DPU eMMC | unknown | EXPECTED | Not observed |
| Regulators/passives | unknown | UNKNOWN | No readable part markings or rail measurements |

Two QSFP-style cages are compatible with some BlueField-2 variants but are not unique evidence of a DPU identity or routing.

## Next photo session
Capture full front/back orthogonal views, PCB labels/revision, connector details, and package markings. Do not remove heatsinks without a separately reviewed risk procedure. Preserve originals unchanged and hash them; annotate copies only.

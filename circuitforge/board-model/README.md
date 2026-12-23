# CircuitForge — Jowiphon Board-Model Gate

**Status: INCOMPLETE — NO BOARD NETLIST AUTHORIZED.**

This directory defines the modeling boundary for the Jowiphon power-distribution work. It intentionally contains no invented voltage, current, regulator, component value, pinout or electrical connection.

## Existing CircuitForge scope

The current package already parses passive R/C/L elements, independent voltage sources and an ideal VCVS element, performs basic ERC, and runs linear AC modified-nodal analysis. It also includes filter synthesis, masks, tolerance sweeps and exporters.

The current implementation does not provide a validated board power-distribution workflow or a general metadata-rich component library. Independent current-source support and a DC operating-point analysis are not established. The AC solver must not be used as a substitute for DC rail budgeting or switching-regulator analysis.

## Power-distribution model template

| Domain / rail | Source regulator | Nominal voltage | Min/max | Load group | Current | Confidence |
|---|---|---:|---|---|---:|---|
| Board input | UNKNOWN | UNKNOWN | UNKNOWN | Whole board | UNKNOWN | UNKNOWN |
| BMC core / I/O | UNKNOWN | UNKNOWN | UNKNOWN | AST2500 | UNKNOWN | UNKNOWN |
| DPU core / DDR / I/O | UNKNOWN | UNKNOWN | UNKNOWN | DPU | UNKNOWN | UNKNOWN |
| GPU core / HBM / I/O | UNKNOWN | UNKNOWN | UNKNOWN | GPU | UNKNOWN | UNKNOWN |
| PHY / clocks / storage | UNKNOWN | UNKNOWN | UNKNOWN | Supporting devices | UNKNOWN | UNKNOWN |
| Standby / switched domains | UNKNOWN | UNKNOWN | UNKNOWN | Board control | UNKNOWN | UNKNOWN |

No rail names above assert that a corresponding rail exists on this board. These are categories to investigate, not schematic nets.

## Required model record

Before adding a CircuitForge netlist, each component and connection must have:
- exact reference designator and part number (or explicit generic model label);
- measured or datasheet-backed value and tolerance;
- voltage/current ratings and operating conditions;
- node names tied to a reviewed schematic fragment or measurement record;
- evidence ID and reviewer;
- assumptions separated from measured values;
- solver capability statement and independent numerical cross-check.

Unknown values remain null/UNKNOWN. Do not insert guessed values to make a solver produce a plot.

## Staged implementation backlog

1. D1 metadata-rich passive/source component records, including independent current sources, with units and datasheet provenance.
2. D2 strict netlist validation and explicit node/reference handling.
3. D2 separately tested DC operating-point solver; retain existing AC solver behavior with regression tests.
4. D3 board power model populated only after rail measurements and topology evidence.
5. D4 analytical reference cases, singular/ill-conditioned matrices, invalid values, deterministic/reproducibility and independent ngspice comparison where available.

Each stage needs tests before claiming implementation. Do not duplicate the existing parser, AC solver, filters, tolerance engine or exporters.

## Explicit non-capabilities

This model is not a switching converter, semiconductor, thermal, electromagnetic, PCIe, QSFP, DDR/HBM or signal-integrity simulator. It cannot establish electrical compatibility or validate the board.


## Host/BMC/GPU/DPU relationship model

CircuitForge must not turn the conceptual host/BMC/GPU/DPU diagram into a board netlist. Treat HOST↔BMC, HOST↔GPU, HOST↔DPU and BMC↔DPU as unresolved interface contracts until board-specific evidence establishes endpoints, physical or mediated topology, electrical domains, direction and dependencies. The BMC↔DPU out-of-band management path (candidate SMBus/MCTP/PLDM/NC-SI) is a research hypothesis only. The alternative—BMC manages host platform while DPU is independently managed—remains open. Keep unknown rails/nodes UNKNOWN rather than assigning zero or typical values. See hardware/architecture/host-bmc-gpu-dpu-relationships.md. Existing linear AC MNA is not a PCIe, protocol, power-sequencing, thermal or SI/PI validation tool.


## Intel / NVIDIA / government research boundary

The Intel–NVIDIA commercial partnership and U.S. government equity position in Intel are sourced corporate context, not electrical facts. Do not encode stock ownership, government investment, product roadmaps or company relationships as circuit elements. Intel is a candidate HOST CPU/platform identity only. Confirm with package markings, read-only CPUID/PCI inventory, BIOS/UEFI records, board BOM and physical routing evidence. The announced NVIDIA NVLink integration is not evidence that NVLink exists on this board. CircuitForge's current linear AC MNA and netlist parser cannot model corporate relationships, PCIe/NVLink protocols, high-speed signal integrity, digital management buses or board routing. No board-specific Intel/NVIDIA netlist or simulation is authorized until physical endpoints and electrical values are verified. Research source record: hardware/architecture/intel-nvidia-us-government-context.md.

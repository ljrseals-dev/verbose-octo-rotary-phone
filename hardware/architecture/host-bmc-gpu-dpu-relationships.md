# Jowiphon host/BMC/GPU/DPU relationship hypothesis

**Status: WORKING HYPOTHESIS — NOT A VERIFIED SCHEMATIC**

This document formalizes an investigation model. It organizes evidence collection; it does not claim that candidate buses or connections are physically present.

## 1. Central question

Does the AST2500 BMC manage both the accelerator and DPU, or does it manage the host platform while the DPU has an independent management path?

```mermaid
flowchart TB
  HOST["HOST platform / CPU / PCIe root complex"]
  BMC["BMC — AST2500 reported"]
  GPU["GPU — A30X / GA100 identity unresolved"]
  DPU["DPU — BlueField-2 hypothesis unverified"]
  NET["External network interfaces"]
  PWR["Power, clocks, reset and sequencing"]
  HOST -. "relationship unknown" .-> BMC
  HOST -. "relationship unknown" .-> GPU
  HOST -. "relationship unknown" .-> DPU
  BMC -. "possible platform management" .-> HOST
  BMC -. "possible DPU management path" .-> DPU
  DPU -. "possible data/network function" .-> NET
  PWR -. "domains and ownership unknown" .-> BMC
  PWR -. "domains and ownership unknown" .-> GPU
  PWR -. "domains and ownership unknown" .-> DPU
```

Dashed lines indicate hypotheses or unresolved relationships. They do not imply direct wiring, bus type, physical adjacency, ownership, or verified connectivity. The repeated HOST↔BMC concept represents possible management interaction in both directions, not a confirmed bidirectional electrical bus.

## 2. Candidate relationship classes

### HOST ↔ BMC (AST2500)

Candidate functions include host-to-BMC status/event communication, BMC-to-host power/reset/watchdog control, independent BMC networking, and shared management buses for sensors or firmware devices.

Candidate interface families include LPC/eSPI, PCIe, SMBus/I²C, GPIO and SPI. These are candidates only; no Jowiphon interface is selected or asserted. A bridge or intermediary may exist.

Evidence required: clear device marking and board revision; schematic/net names or traceable unpowered continuity evidence; host enumeration or firmware configuration where relevant; signal direction, voltage domain, pull-ups, bus ownership and reset/power dependencies. Correlate at least two independent evidence types before declaring a physical relationship verified.

### HOST ↔ GPU

PCIe is a leading candidate for a host accelerator interface, but the path may include a PCIe switch, retimer, bridge or riser. Also investigate reference clock, reset, main/auxiliary power, enables, power-good, thermal monitoring, fault reporting and driver initialization.

PCIe enumeration can establish that a host enumerated a device. It does not alone establish complete physical routing, board identity, power sequencing or reset ownership.

### HOST ↔ DPU

PCIe is a candidate host-facing interface if the DPU hypothesis is correct. The DPU may also have embedded processing, boot storage, network ports and management interfaces. Exact DPU identity remains unverified.

Only if the package is independently identified as NVIDIA BlueField-2 should its product documentation inform the candidate test plan. Product-family documentation is not proof that this board implements any particular option.

### BMC ↔ DPU — central investigation hypothesis

A candidate architecture is an out-of-band BMC-to-DPU management relationship, potentially using SMBus/MCTP/PLDM/NC-SI or a vendor-specific path. This is worth investigating because it could permit platform management independently of the host operating system.

Do not assume the DPU is BlueField-2; that SMBus, MCTP, PLDM or NC-SI is wired; that the BMC owns DPU reset or power; that management is direct rather than mediated; or that the DPU can boot/recover independently.

The alternative remains viable: the BMC may manage only the host platform while the DPU is managed by host software, its own embedded controller, or another board controller.

## 3. Evidence and confidence rules

| Status | Meaning |
|---|---|
| UNKNOWN | No usable evidence establishes the fact. |
| HYPOTHESIS | Technically plausible explanation requiring a test. |
| OBSERVED | Directly visible or recorded, but not necessarily identified. |
| IDENTIFIED | Part/interface identified from traceable marking or authoritative documentation. |
| CORRELATED | Independent evidence types agree on the same relationship. |
| VERIFIED | Relationship demonstrated with reproducible evidence and reviewed method. |
| CONTRADICTED | Evidence disproves the current hypothesis; preserve the contrary evidence. |

Never promote a candidate bus based only on a generic datasheet or typical server design. Record source ID, board revision, method, instrument/calibration context, conditions, raw result, reviewer and limitations.

## 4. Investigation sequence

1. Acquire original photographs 1000004584 and 1000004585; preserve and hash originals; capture close-ups of packages and connectors. Their absence currently blocks photo-based verification.
2. Identify candidate devices and trace accessible nets with power removed. Confirm capacitors are discharged and the method cannot back-power sensitive devices.
3. Inspect board documentation and firmware configuration. Where safe and approved, collect read-only host PCIe enumeration and BMC/DPU inventory.
4. Only after pinout, voltage, direction and ownership are established, observe candidate SMBus/I²C, GPIO, reset and management traffic with suitable high-impedance equipment.
5. Map power domains, enables, power-good, reset, clocks and sequencing. Do not inject power or manipulate reset during discovery.
6. Require a second evidence source and reviewer before moving any relationship to VERIFIED.

Stop if board revision is unknown, signal voltage/direction is unknown, a bus may have multiple masters, isolation is absent, or the procedure could alter firmware or board state.

## 5. Pico 2 boundary

Pico 2 may later serve as an isolated, supervised measurement or proof-of-concept controller after each interface is identified and electrically characterized. It is not assumed to replace the AST2500, own host power/reset, speak a board protocol, or connect directly to unidentified signals.

Any future experiment requires verified pinout/voltage/direction, protection and suitable level translation/isolation, bus-ownership and contention analysis, a current-limited reversible setup, independent recovery and explicit approval.

## 6. CircuitForge implications

Represent each relationship as an evidence-backed interface contract, not a guessed wire. Keep separate models for power domains/sequencing, low-speed management buses, host PCIe topology, accelerator/DPU dependencies, clocks, resets, enables and fault signals.

CircuitForge's current linear AC analysis is not a validated PCIe, digital-protocol, power-sequencing, switching-regulator, thermal or SI/PI simulator. Do not create board-specific netlists until topology and component values are measured or authoritatively established. Unknown nodes and rails remain UNKNOWN, not zero-valued components.

## 7. Acceptance criteria

A HOST↔BMC, HOST↔GPU, HOST↔DPU or BMC↔DPU relationship may be marked VERIFIED only when the evidence record includes exact board revision and device identities (or explicit unresolved identity), interface and endpoints, physical route or mediated topology, signal direction/electrical domain, reset/clock/power dependencies, reproducible raw observation, source hashes and tool/instrument details, conditions, reviewer, and contradictory evidence/limitations.

**Current disposition:** all four relationships remain HYPOTHESIS/UNKNOWN. No board-level connectivity has been verified. Physical tests are NOT RUN.


## Intel as the missing host-side relationship — new research lead

Intel is a candidate identity for the unresolved HOST CPU/platform node, not a confirmed intermediary between GPU and DPU. NVIDIA and Intel announced a multi-generation data-center/PC collaboration on 2025-09-18, including custom Intel x86 CPUs for NVIDIA data-center platforms using NVIDIA NVLink; Intel's SEC filing reports that NVIDIA completed its $5.0B Intel share purchase on 2025-12-26. Intel separately documented its Xeon 6776P as the host CPU in NVIDIA DGX B300 systems in May 2025. The U.S. government separately acquired an Intel equity position under the 2025-08-22 agreement. These corporate facts are architecture context only and do not prove Intel silicon, NVLink, PCIe routing or government involvement on Jowiphon. See [Intel–NVIDIA–U.S. Government context](intel-nvidia-us-government-context.md) for primary-source links and the evidence matrix. Current Jowiphon host vendor, chipset, GPU/DPU topology and NVLink presence remain UNKNOWN.

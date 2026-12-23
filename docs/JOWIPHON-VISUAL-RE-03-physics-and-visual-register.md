# JOWIPHON-VISUAL-RE-03 — Visual Architecture and Engineering Physics

**Repository:** `ljrseals-dev/verbose-octo-rotary-phone`  
**Branch:** `jowiphon/ast2500-re03-visual-architecture`  
**Baseline:** `cd9f7c347857d87ba0893f8b64dc10d0b4046cfb`  
**Status:** Documentation staged; generated image binaries not yet committed; physical validation NOT RUN.

## 1. Provenance and image classification

This document separates three kinds of visual material:

| Class | Meaning | Repository location |
|---|---|---|
| Physical evidence | Original, unmodified photograph of the actual board, inspected and registered | `docs/images/evidence/` (not populated by this change) |
| Licensed external reference | Third-party image used only with a verified license/permission and attribution | Do not copy by default |
| AI-generated concept | Original speculative visualization; never evidence of actual board construction | `docs/images/concepts/` (asset transfer pending) |
| Evidence-derived schematic | Diagram whose individual connections are supported by cited measurements or authoritative records | Separate schematic directory with evidence links |

**Mandatory disclaimer for every generated concept:**  
> AI-GENERATED ENGINEERING CONCEPT — NOT A PHOTOGRAPH, VERIFIED SCHEMATIC, OR CONFIRMED JOWIPHON BOARD LAYOUT.

Six original AI concept renders were generated during this work session. They depict speculative motherboard layouts, CPU/GPU/DPU/BMC roles, interconnect cross-sections, power/thermal systems and rack architecture. They are not photographs, not board-specific schematics and do not establish that any depicted component or connection exists on Jowiphon. Their binary assets have not yet been committed to this branch; do not create image links until the exact files are added under `docs/images/concepts/`.

### Original photo discovery

The existing README and survey identify candidate originals `1000004584` and `1000004585`. The audited `main` tree did not contain matching image binaries, and path-history searches did not recover files at those names. Result: **NOT FOUND in the inspected repository tree/history**. This is not a claim that the files do not exist on an external device, in an uninspected repository, or in an unsearched local backup.

Do not use unrelated product photography as a substitute. The supplied Tom's Hardware HP LaserJet article is a style reference only: https://www.tomshardware.com/peripherals/printers/home-office-small-business-professional-grade-laserjet-hp . Its photographs are copyrighted third-party material; do not download, redistribute or embed them without permission or a valid license. The HP printer is unrelated to Jowiphon.

## 2. Semiconductor physics

A transistor is an electrically controlled device that can regulate current. In digital logic, transistors are arranged into gates, registers, arithmetic units, cache structures and processor cores. Billions of switching devices make modern processors possible.

A useful first-order estimate of dynamic switching power is:

`P_dynamic = α × C × V² × f`

- `α`: activity factor, the fraction of nodes switching.
- `C`: effective switched capacitance.
- `V`: supply voltage.
- `f`: switching frequency.

The square on voltage means a voltage reduction can strongly reduce dynamic power when other factors remain comparable. This is not the whole power budget: leakage current, short-circuit current, workload, temperature, process variation and regulator losses also matter. Switching and leakage losses ultimately become heat.

## 3. CPU, GPU, DPU and BMC

These devices all use semiconductor technology, but their architectures optimize different tasks:

- **CPU:** flexible instruction execution, branching, operating-system work and coordination; often strong at latency-sensitive and mixed workloads.
- **GPU:** many parallel execution lanes for workloads with large amounts of independent arithmetic, such as graphics and matrix operations.
- **DPU:** offloads selected infrastructure work such as packet processing, networking, storage services, security and data movement. Exact functions depend on the DPU model and software.
- **BMC:** an independent management computer that can monitor sensors and manage selected platform functions outside the host operating system's normal execution path.

Moving data between processors consumes time, interconnect bandwidth and energy. A fast accelerator can be underused if data cannot be supplied quickly enough or if transfers and synchronization dominate the workload. These are generic architectural relationships, not confirmed Jowiphon wiring.

## 4. PCI Express and high-speed signaling

PCI Express (PCIe) transports digital data using high-speed differential signaling. A transmitter drives two conductors with opposite-polarity signals; the receiver responds primarily to their voltage difference. Common-mode noise can be rejected when the pair and receiver are well balanced.

A PCB trace at high edge rates is a transmission line, not an ideal zero-resistance wire. Important effects include:

- **Characteristic impedance:** the voltage/current relationship of a traveling wave on a transmission structure. Discontinuities can reflect energy.
- **Insertion loss:** signal amplitude reduction through traces, vias, connectors and dielectric/conductor losses.
- **Return loss/reflections:** energy reflected by impedance discontinuities.
- **Crosstalk:** unwanted coupling between nearby signal paths.
- **Jitter:** timing variation that reduces the receiver's sampling margin.
- **Equalization:** transmitter or receiver signal conditioning used to compensate for channel loss and distortion.
- **Redriver:** analog signal-conditioning device that boosts or reshapes a signal.
- **Retimer:** device that recovers clock/data timing and retransmits a newly timed signal.

Differential pairs require appropriate routing, reference planes and return-current paths. Vias, connectors, stubs and changes in stack-up must be considered. Actual compliance requires the correct channel model, layout data and measurement equipment; a conceptual picture or simple linear circuit solver cannot establish PCIe compliance.

## 5. NVLink versus PCIe

PCIe is a broadly used standardized expansion/interconnect technology. NVIDIA NVLink is a separate high-bandwidth interconnect technology designed for supported NVIDIA platforms and products. They are not interchangeable and their presence must be established from actual component, platform and routing evidence.

An NVIDIA–Intel commercial collaboration, or a product announcement mentioning NVLink, does not prove that a particular Jowiphon board contains NVLink. Board-specific topology remains **UNKNOWN** until identified by markings, authoritative board records, device enumeration or physical tracing.

## 6. Memory and data movement

A conventional DRAM cell stores a bit as charge in a tiny capacitor controlled by a transistor. Charge leaks, so DRAM must be refreshed. Memory controllers schedule reads, writes, refresh operations and timing constraints while coordinating channels and ranks.

- **Bandwidth** describes how much data can be transferred per unit time.
- **Latency** describes how long an individual access takes.
- **Capacity** describes how much data can be stored.

GPU workloads often benefit from high bandwidth because many execution units need data concurrently. High bandwidth does not automatically mean low latency. The actual Jowiphon memory type, capacity, bus width, speed and topology are unverified until component markings and board documentation establish them.

## 7. Power delivery and thermal physics

Electrical power is:

`P = V × I`

where `P` is watts, `V` is volts and `I` is amperes. For a resistive element:

`P_loss = I² × R`

where `R` is resistance in ohms. Regulators convert an input supply into the lower, tightly controlled voltage rails required by processors and memory. MOSFET switching/conduction losses, inductor resistance, capacitor ESR and control losses create heat.

Heat flows from silicon through the die/package, thermal interface material, heat spreader or heatsink, and finally into moving air or liquid. A simplified steady-state relationship is:

`ΔT = P × Rθ`

where `ΔT` is temperature rise, `P` is dissipated heat and `Rθ` is the effective thermal resistance in °C/W. Poor contact, inadequate airflow, dust, high ambient temperature or undersized cooling increases junction temperature. Excess temperature can cause throttling, instability or permanent damage.

No Jowiphon rail voltage, current, regulator topology, thermal resistance or operating temperature is asserted here.

## 8. BMC management

A BMC is commonly able to operate independently of the host OS and may provide sensor monitoring, fan control, power control, event logging and remote administration. Its exact features depend on firmware, board design and platform integration. Do not infer a specific BMC-to-host, BMC-to-DPU or BMC-to-network wiring arrangement from a generic architecture illustration.

## 9. Intel–NVIDIA research context

The repository's existing research note and primary-source links remain the source of record for the Intel–NVIDIA collaboration and U.S. government investment context. These commercial and public-policy facts are contextual research leads only; they do not identify the Jowiphon host CPU or prove the presence of NVIDIA accelerators or NVLink. See [the existing research note](../hardware/architecture/intel-nvidia-us-government-context.md).

## 10. Evidence disposition

| Subject | Classification | Evidence needed to advance |
|---|---|---|
| Original board photographs | NOT FOUND in inspected Git tree/history | Original full-resolution files with provenance and inspection |
| AST2500 identity | Reported marking; independently verify | Legible package photo or authoritative board record |
| Intel host CPU | CANDIDATE | Readable marking, BOM or authoritative platform record |
| NVIDIA GPU/DPU | UNCONFIRMED | Readable markings, device enumeration or authoritative BOM |
| PCIe topology | UNKNOWN | Schematic, enumeration plus lane mapping, or physical trace evidence |
| NVLink presence | UNKNOWN | Supported device/platform identification and physical/technical confirmation |
| Future architecture images | AI-GENERATED CONCEPT | Never promoted to physical evidence |
| Electrical simulations | Valid only for documented model inputs | Verified component values, topology, boundary conditions and solver checks |

## 11. CircuitForge scope

Use CircuitForge only for supported circuit models populated with measured values or documented component specifications. The current repository documentation describes passive R/C/L/source netlists and linear AC modified-nodal analysis. This can help analyze suitable linear networks; it does not validate PCIe protocol behavior, NVLink, CPU/GPU/DPU identity, digital transactions, PCB routing, thermal performance or unmodeled power sequencing.

No board-specific netlist or simulation result is claimed by this visual/physics documentation change. If a capability is absent, record it as a limitation rather than manufacturing a result.

## 12. Next validation steps

1. Recover original files `1000004584` and `1000004585` from the source device or original upload and preserve them unchanged.
2. Register SHA-256, source, capture date (if known), inspection notes and component visibility.
3. Transfer generated concept binaries into `docs/images/concepts/` and add the mandatory disclaimer in adjacent captions/manifest.
4. Keep physical evidence in `docs/images/evidence/`; never put concept art there.
5. Confirm component identities from legible markings and authoritative datasheets.
6. Trace board connections and characterize power only with appropriate equipment and approved procedures.
7. Build CircuitForge models only from verified circuit inputs.
8. Run software validators and record exact output; physical hardware tests remain **NOT RUN** until actually performed.

## Execution record

- Branch created from main: `jowiphon/ast2500-re03-visual-architecture`.
- Base SHA: `cd9f7c347857d87ba0893f8b64dc10d0b4046cfb`.
- Original-photo repository search: **NOT FOUND** for the two named files in inspected tree/history.
- AI concept generation: six original images generated in this session; binary repository transfer pending.
- CircuitForge board-specific simulation: **NOT RUN**; no validated Jowiphon circuit model was available.
- Physical hardware tests: **NOT RUN**.
- Software tests: **NOT RUN** for this documentation-only change.

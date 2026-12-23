# Jowiphon Replacement Architecture

**Status:** Proposed architecture; requirements and board topology not yet verified.

## Purpose

Develop a staged, evidence-backed replacement for selected management and instrumentation functions on the AST2500/A30X board. The goal is not to assume that the AST2500 can be replaced by a Pico 2 or that the GPU/DPU configuration is already confirmed.

## Functional decomposition

| Function | Existing-board candidate | Jowiphon direction | Evidence needed |
|---|---|---|---|
| Board management | AST2500 BMC | Select a replacement management SoC after requirements capture | Package marking, boot/storage topology, memory, interfaces, power and firmware behavior |
| GPU compute | Claimed A30 / GA100 | Retain compute device unless a separate migration is approved | GPU marking, board ID, PCIe enumeration, memory identity |
| Networking / infrastructure | Claimed BlueField-2 | Retain or replace only after DPU identity and topology are proven | DPU marking, PCIe topology, ports, firmware and memory |
| External instrumentation | Raspberry Pi Pico 2 | Supervised prototype; not assumed to be a BMC drop-in | Exact Pico revision, pin mapping, isolation and electrical measurements |
| Firmware storage | Unknown SPI/eMMC population | Preserve and document before any modification | Device markings, voltage, capacity, bus ownership |
| Power / thermal | Unknown VRMs and passive cooling | Measure and model before redesign | Rail measurements, current, sequencing, airflow and temperature |

## Proposed target layers

1. **Evidence layer:** immutable photos, markings, datasheets, measurement files, firmware acquisition manifests and SHA-256 hashes.
2. **Electrical model layer:** reviewed schematic fragments and CircuitForge netlists containing only evidence-backed components and connections.
3. **Instrumentation layer:** isolated measurement and diagnostic interfaces. Pico 2 may be used for a bounded prototype after voltage and signal ownership are established.
4. **Management-controller layer:** a suitable SoC and firmware stack selected against the actual BMC workload. Requirements include boot/recovery, watchdog, telemetry, GPIO, I2C/SMBus, SPI, UART, Ethernet, memory, security and lifecycle support.
5. **Compute layer:** GPU and DPU retained as separate devices until identification and host connectivity are verified.
6. **Validation layer:** unit tests, simulation, hardware-in-loop tests and physical acceptance evidence kept distinct.

## Replacement sequence

### R0 — Evidence preservation
- Ingest original photographs without modification.
- Record hashes and provenance.
- Identify board model/revision and all major package markings.
- Keep unknowns explicit.

### R1 — Interface characterization
- Trace nets with the board unpowered where practical.
- Identify ground and power domains.
- Measure rails using appropriate equipment and safe procedures.
- Establish reset, clock and bus ownership.
- Do not connect external GPIO or programmers to unknown signals.

### R2 — CircuitForge modeling
- Build separate netlists for fully characterized subcircuits.
- Run ERC and AC analysis only for supported linear circuit behavior.
- Use appropriate dedicated tools for regulators, semiconductor switching behavior, SI/PI, thermal and digital logic.
- Record model assumptions and cross-checks.

### R3 — External controller prototype
- Use Pico 2 only as an isolated instrumentation or supervised proof-of-concept controller.
- Add level translation/isolation where required.
- Ensure the prototype cannot back-power the board or contend with an active bus.
- Keep reset/write/erase functions disabled until separately reviewed and approved.

### R4 — Replacement management SoC
- Select a BMC-capable SoC from a documented requirements matrix.
- Prototype boot, recovery, watchdog, telemetry and management networking off-board.
- Implement auditable firmware and a recovery path.
- Validate against recorded interface behavior, not guessed pinouts.

### R5 — Function-by-function migration
- Migrate one management function at a time.
- Preserve the original BMC as rollback authority during testing.
- Require hardware-in-loop and independent review before enabling each new function.
- Only consider a replacement PCB after electrical, mechanical, thermal, power and signal-integrity requirements are closed.

## CircuitForge boundary

CircuitForge in this repository supports passive R/C/L/V netlists, linear AC MNA, masks, tolerance sweeps and related filter-design workflows. It does not currently prove AST2500 firmware behavior, GPU/DPU power sequencing, PCIe Gen4 or QSFP signal integrity, DDR/HBM timing, regulator stability, thermal behavior or unknown board connectivity.

A CircuitForge model must not be generated from connector appearance alone. Every node and component value must be traceable to a schematic, measurement, marking or reviewed source.

## Acceptance gates

- [ ] Board and PCB revision identified.
- [ ] GPU and DPU package identities confirmed independently.
- [ ] Memory and flash devices identified with voltage and capacity.
- [ ] Power rails, sequencing and current limits measured.
- [ ] Relevant interfaces traced and voltage domains recorded.
- [ ] Circuit models use only verified connections and measured/documented values.
- [ ] Pico 2 electrical isolation and level compatibility validated.
- [ ] Replacement management SoC selected from explicit requirements.
- [ ] Firmware recovery and rollback tested.
- [ ] Thermal, SI/PI, mechanical and power reviews completed.
- [ ] Independent reviewer signs off each migration stage.

**Current result:** proposed architecture only. No replacement controller has been selected, no physical netlist is verified, and no replacement board is ready for fabrication.

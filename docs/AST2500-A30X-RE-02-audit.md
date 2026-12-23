# AST2500-A30X-RE-02 — Repository and Engineering Audit

**Audit baseline:** `main` at `41e0e191bf8222d4f3502528f05b28ac89263ff5`  
**Work branch:** `jowiphon/ast2500-re02-engineering`  
**Prior PR:** [#3](https://github.com/ljrseals-dev/verbose-octo-rotary-phone/pull/3) — MERGED (2026-12-23); merge commit `41e0e191bf8222d4f3502528f05b28ac89263ff5`.

## Executive result

The repository already contains a substantial evidence/documentation foundation and a CircuitForge passive-network toolchain. This phase does not duplicate that implementation. The original board photographs are still absent, so image ingestion and any fresh visual verification are blocked. No board-level electrical netlist or physical validation can be justified.

**Photo gate:** BLOCKED: ORIGINAL BOARD PHOTOGRAPHS NOT AVAILABLE.  
**Hardware identity:** INSUFFICIENT EVIDENCE.  
**CircuitForge board model:** INCOMPLETE; no measured board values or traced nets.  
**Replacement architecture:** PROPOSED ONLY. Pico 2 is not a drop-in AST2500 replacement.

## Git and change-control facts

- Default branch: `main`.
- PR #3 is already merged. Its live state supersedes the prompt's earlier pre-merge baseline.
- PR #3 base SHA: `3ac123b9dcb64cb665335aca6165d2e32304d748`.
- PR #3 recorded head SHA: `712e2feec5ec2ef19d773ad927bee4213db0c395`.
- PR #3 merge commit / current audited main SHA: `41e0e191bf8222d4f3502528f05b28ac89263ff5`.
- New work branch created from that exact SHA: `jowiphon/ast2500-re02-engineering`.
- No direct main edits, force-push, firmware writes or physical hardware actions performed in this phase.

## Repository audit

The audited main tree contains `circuitforge/`, `hardware/`, `hardware_tools/`, `evidence/`, `tests/`, `.github/workflows/hardware-evidence.yml`, `README.md` and `pyproject.toml`.

### Evidence locker

Present:
- `evidence/manifest.json` (schema v1, SHA-256, currently empty entries).
- `evidence/photo-register.csv` (two original references, both `REFERENCED_NOT_INGESTED`).
- `evidence/README.md` (immutable raw/derived separation and provenance policy).
- `hardware_tools/evidence.py` (raw-file indexing, SHA-256 and size verification, path containment, missing/unindexed-file detection).
- `tests/test_evidence_locker.py` (index/verify, tamper, unindexed file and traversal tests).

Observed limitations:
- No `evidence/raw/photos/1000004584*` or `1000004585*` originals in the audited Git tree.
- Manifest has no raw entries. This is consistent with the absent photo binaries; it does not establish the photo claims.
- The evidence tool hashes raw files but explicitly does not inspect image content or verify hardware claims.
- Photo register and generated manifest are separate mechanisms; the photo register is not itself a proof that the image bytes exist.
- No evidence should be synthesized to make the manifest non-empty.

### Hardware records

Present: board survey/inventory, component register, evidence status, board identity, GPU/DPU notes, AST2500 architecture notes, connector/signal registers, power architecture, measurement log, firmware backup/recovery documentation, and Pico 2 safety/architecture notes.

Key correction carried forward: the GPU note says the A30 datasheet describes 24 GB HBM2, not HBM2e. The A30 identification itself remains unverified. Do not silently convert an inferred GA100/BlueField-2 claim into a verified board identity.

### CircuitForge audit

Existing implementation includes:
- R/C/L and independent voltage-source netlist parsing; an ideal voltage-controlled voltage-source element is also represented.
- Basic ERC checks for ground, voltage source, duplicate references, non-positive values, dangling nodes and connectivity.
- Linear AC modified nodal analysis using NumPy.
- SPICE/Graphviz/SKiDL/KiCad-oriented export paths, masks, filter synthesis and seeded tolerance analysis elsewhere in the package.
- Optional ngspice cross-check.

Not implemented or not established by this audit:
- Independent current-source support.
- A dedicated linear DC operating-point solver.
- A general component library with manufacturer/package/datasheet/electrical metadata.
- A board power-distribution model derived from this board's measured rails.
- Validated switching-regulator, semiconductor, thermal, PCIe, HBM/DDR, QSFP or signal-integrity simulation.

The AC solver is not a board power solver. A solver feature expansion is deferred until its requirements and regression tests can be isolated from the existing filter-design behavior.

## Host/BMC/GPU/DPU relationship hypothesis

The working model keeps HOST↔BMC, HOST↔GPU and HOST↔DPU as unresolved relationships. A central question is whether the AST2500 has an out-of-band management path to the DPU (candidate SMBus/MCTP/PLDM/NC-SI or vendor-specific interface), or whether the BMC manages only the host platform while the DPU is independently managed. This is a hypothesis, not a discovered Jowiphon connection. Candidate PCIe, LPC/eSPI, SMBus/I²C, GPIO, SPI, clock, reset and power relationships require board-specific evidence. The detailed model, confidence vocabulary, safe investigation sequence and acceptance criteria are in [host/BMC/GPU/DPU relationship hypothesis](../hardware/architecture/host-bmc-gpu-dpu-relationships.md). All relationships remain HYPOTHESIS/UNKNOWN; physical tests are NOT RUN.

## Component identity disposition

| Item | Current disposition | Evidence needed to promote |
|---|---|---|
| ASPEED AST2500 | Reported marking; source photo absent | Original close-up, legible marking, package context, exact board ID |
| BlueField-2 | INFERRED | Package/OPN, PCI identity or assembly record |
| GA100 / A30 | INFERRED / unresolved | GPU marking, board ID, PCI identity, VBIOS identity |
| 24 GB HBM2/HBM2e | UNVERIFIED; HBM2e claim conflicts with A30 reference description | Exact GPU SKU and memory-package evidence |
| SPI NOR / BMC flash | UNKNOWN | Device marking, datasheet, voltage, bus ownership |
| DRAM / eMMC | UNKNOWN | Device markings, topology and exact DPU SKU |
| QSFP-style cages / RJ45 / coax | Connector appearance reported, original photos absent | Original images; then PHY, routing and interface evidence |
| Regulators / rails | UNKNOWN | Part markings, traced topology and safe measurements |

No manufacturer part number, package, supply voltage, pinout or board net is verified by this audit.

## CI evidence at baseline

GitHub Actions run **51267099579** (run number 9), job **158362745032**, completed successfully on the audited main commit. Log output:
- `python -m hardware_tools.validate --root .`: PASS component register; PASS signal register; PASS backup manifest.
- `python -m hardware_tools.evidence verify --root .`: PASS evidence locker: manifest and raw files match.
- `python -m pytest -q`: **37 passed in 0.56s**.

Run **51267420707** (run number 10) was observed in progress during the initial audit; it is not used as an acceptance result. The new branch workflow run **51267605236** (run number 15), job **158364404259**, completed successfully on head `d13744dcbc0c0bda3e5ea7d2d331ccea657394ab`. It passed component/signal/backup metadata validation, raw evidence manifest verification, and `python -m pytest -q` (**37 passed in 0.42s**). Workflow validates metadata and runs host tests; it does not perform hardware validation, circuit simulation acceptance, documentation link checking or physical photo review.

## Acceptance blockers and next evidence requests

1. Supply the exact original binaries `1000004584` and `1000004585`; do not substitute images.
2. Supply board front/back views, PCB revision/assembly label and close-ups of all major IC/flash/regulator markings.
3. Obtain exact component datasheets only after part numbers are readable.
4. Establish ground and power domains and signal ownership before measurements or external connections.
5. Build CircuitForge board netlists only from reviewed schematics or measured/traced connections.
6. Select a replacement management SoC only after a workload/interface requirements matrix exists.
7. Treat Pico 2 as an isolated auxiliary instrument/controller prototype only; no GPIO is authorized against unknown board signals.

Physical inspection, continuity measurements, powered rail measurements, SPI reads, firmware operations, Pico connections, hardware-in-loop tests and replacement validation: **NOT RUN**.


## Intel–NVIDIA–U.S. Government research update

Public primary sources establish that NVIDIA and Intel announced a multi-generation product collaboration on 2025-09-18, including custom Intel x86 CPUs for NVIDIA data-center platforms using NVLink; Intel's SEC filing reports NVIDIA completed its $5.0B Intel share purchase on 2025-12-26. Intel separately documented Xeon 6776P as the host CPU in NVIDIA DGX B300 systems (2025-05-22). Intel and SEC records also document the U.S. government's approximately $8.9B equity agreement announced 2025-08-22, equivalent to 9.9% at announcement, funded by remaining CHIPS Act grants and Secure Enclave program funds. These facts establish corporate/product relationships, not Jowiphon board topology or government control/coordination of the NVIDIA–Intel partnership. Intel is a candidate HOST CPU/platform identity only; host vendor, chipset, PCIe routing, NVLink, GPU/DPU identity and BMC management remain UNKNOWN. See [Intel–NVIDIA–U.S. Government context](../hardware/architecture/intel-nvidia-us-government-context.md). CircuitForge was used as a modeling-scope gate: its current passive/source parser and linear AC MNA cannot validate corporate relationships, PCIe/NVLink protocols, digital buses, board routing, SI/PI or power sequencing. No fabricated netlist or board simulation was created.

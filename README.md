# Jowiphon — AST2500 / A30X Hardware Research and Replacement Platform

**Repository:** `ljrseals-dev/verbose-octo-rotary-phone`  
**Project status:** Evidence-led reverse engineering; not fabrication-ready  
**Current baseline:** Photographic survey and software tooling  
**Primary engineering tool:** CircuitForge (included in `circuitforge/`)

Jowiphon is a collaborative hardware-research project to document an AST2500-managed accelerator board, identify its GPU/DPU and supporting components, characterize its electrical interfaces, and develop a staged replacement architecture using software and hardware developed across the `ljrseals-dev` project ecosystem.

The first rule is evidence before assumptions. The board survey is a photo inventory only: **no electrical nets have been traced, no complete schematic exists, and the available evidence is insufficient to fabricate a replacement board.**

## Project goals

1. Preserve original board photographs, markings, measurements, firmware images and acquisition provenance.
2. Identify the AST2500, GPU, DPU, memory, flash, regulators and connectors from physical evidence.
3. Build a traceable electrical model from measured and verified component values and nets.
4. Use CircuitForge for the circuit classes it actually supports, and report unsupported analyses honestly.
5. Develop a safe external instrumentation/controller prototype around the Raspberry Pi Pico 2 where electrical compatibility is demonstrated.
6. Design and validate a staged replacement management architecture. Keep the original board operational until each replacement function has passed its own acceptance tests.

## Current evidence status

The source survey records the following observations and hypotheses:

| Item | Survey status | What is established |
|---|---|---|
| ASPEED AST2500 BMC | Observed marking | Marking reported in photo `1000004585`; package identity still needs a traceable image record |
| Two QSFP-style cages | Observed | External connector appearance only |
| RJ45 management jack | Observed | Connector appearance only |
| Two gold coax connectors | Observed | Connector appearance only; signal/function unknown |
| NVIDIA BlueField-2 DPU | Needs review | Inferred; package marking not visible |
| NVIDIA GA100 / 24 GB HBM configuration | Needs review | Inferred; exact GPU and memory type not confirmed |
| SPI NOR / BMC and DPU flash | Expected / unknown | Part numbers, voltage, capacity and count unknown |
| DRAM / eMMC | Expected / unknown | Devices and configurations unverified |
| Regulators and passives | Visible / unidentified | Values, part numbers, rails and topology unknown |
| Raspberry Pi Pico 2 | Observed in survey | Board reported visible; exact revision and electrical connections need confirmation |

Do not promote `INFERRED`, `EXPECTED` or `UNKNOWN` records to `VERIFIED` without new evidence. The original survey is preserved at [boards/a30x/report.md](boards/a30x/report.md); the structured inventory is [boards/a30x/inventory.csv](boards/a30x/inventory.csv).

## Photographic evidence

The survey refers to two original image files:

- `1000004584` — connector-side photograph (QSFP-style cages, RJ45 and coax connectors).
- `1000004585` — AST2500 marking photograph.

**The binary photo files were not present in the repository tree or the uploaded CircuitForge archive available during this update.** They have therefore not been fabricated, replaced with stock images, or embedded as broken image links. Add the original, unedited files under `evidence/raw/photos/` using their original filenames. The photo register in [evidence/photo-register.csv](evidence/photo-register.csv) records their current availability and claims. Once uploaded, embed the actual files here and update the evidence manifest.

A Mermaid architecture diagram is included below as a project overview; it is not a photograph, schematic, pinout or claim of verified board connectivity.

## System architecture — observed board versus proposed platform

### Existing-board hypothesis (not a verified schematic)

```mermaid
flowchart TB
  HOST["Host platform / PCIe system<br/>Topology not yet traced"]
  BMC["ASPEED AST2500<br/>BMC marking reported observed"]
  GPU["GPU package<br/>GA100 / A30 identification unverified"]
  DPU["DPU<br/>BlueField-2 identification unverified"]
  NET["2 × QSFP-style cages<br/>connector appearance observed"]
  MGMT["RJ45 management jack<br/>connector appearance observed"]
  COAX["2 × coax connectors<br/>signal/function unknown"]
  FLASH["SPI flash devices<br/>count, identity and voltage unknown"]
  MEM["DRAM / eMMC<br/>population and configuration unknown"]
  POWER["VRMs, rails and passives<br/>values and topology unknown"]
  HOST -. "relationship unknown" .-> BMC
  HOST -. "relationship unknown" .-> GPU
  HOST -. "relationship unknown" .-> DPU
  DPU -. "possible association; unverified" .-> NET
  BMC -. "possible management path; unverified" .-> MGMT
  BMC -. "storage connections untraced" .-> FLASH
  DPU -. "memory/storage connections untraced" .-> MEM
  POWER -. "rails and sequencing unmeasured" .-> BMC
  POWER -. "rails and sequencing unmeasured" .-> GPU
  POWER -. "rails and sequencing unmeasured" .-> DPU
  COAX -. "not traced" .-> HOST
```

Dashed lines intentionally mean **hypothesized or unknown relationships**, not established electrical nets. The detailed host/BMC/GPU/DPU investigation model, including the BMC↔DPU out-of-band-management hypothesis and evidence gates, is documented in [hardware/architecture/host-bmc-gpu-dpu-relationships.md](hardware/architecture/host-bmc-gpu-dpu-relationships.md).

## Intel–NVIDIA partnership and U.S. government Intel stake — research context

**Research snapshot: 2026-12-23.** Intel is a new lead for identifying the unresolved HOST CPU/platform node. NVIDIA and Intel announced a multi-generation collaboration on September 18, 2025: Intel is to build custom x86 CPUs for NVIDIA data-center platforms using NVIDIA NVLink, and client x86 SoCs integrating NVIDIA RTX GPU chiplets. NVIDIA's $5 billion Intel stock purchase was completed on December 26, 2025, according to Intel's SEC filing. Intel also reported that its Xeon 6776P serves as the host CPU in NVIDIA DGX B300 systems.

Separately, the U.S. government agreed to an approximately $8.9 billion Intel common-stock investment, equivalent to 9.9% at announcement, under an August 22, 2025 agreement. The funding combined $5.7 billion in remaining CHIPS Act grants and $3.2 billion under the Secure Enclave program. This establishes a government equity position in Intel; it does not establish government control of Intel, ownership of NVIDIA, or government orchestration of the NVIDIA–Intel product partnership.

**Jowiphon interpretation:** Intel is now a candidate for the unidentified HOST CPU/platform node. It is not a verified missing physical chip or a proven intermediary between the NVIDIA GPU and DPU. The NVIDIA–Intel partnership and NVLink roadmap do not prove NVLink exists on this board. Host CPU identity, chipset, PCIe topology, DPU identity and BMC management paths remain UNKNOWN until board-specific evidence is obtained.

Primary-source evidence and the CircuitForge capability assessment are recorded in [Intel–NVIDIA–U.S. Government research context](hardware/architecture/intel-nvidia-us-government-context.md). Key source records:
- [NVIDIA: NVIDIA and Intel collaboration, September 18, 2025](https://nvidianews.nvidia.com/news/nvidia-and-intel-to-develop-ai-infrastructure-and-personal-computing-products)
- [Intel: Xeon 6776P host CPU in NVIDIA DGX B300, May 22, 2025](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/new-intel-xeon-6-cpus-maximize-gpu-ai-performance.html)
- [Intel SEC filing: NVIDIA $5 billion share purchase completed December 26, 2025](https://www.sec.gov/Archives/edgar/data/50863/000005086325000204/intc-20251226.htm)
- [Intel: U.S. government equity agreement, August 22, 2025](https://www.intel.com/content/www/us/en/newsroom/news/corporate/intel-and-trump-administration-reach-historic-agreement.html)
- [Intel SEC filing: U.S. government agreement](https://www.sec.gov/Archives/edgar/data/50863/000005086325000129/intc-20250822.htm)

CircuitForge was used as an engineering-scope gate: corporate and protocol relationships are not electrical netlists. Its existing passive/source netlist and linear AC MNA cannot validate Intel identity, PCIe/NVLink, SMBus/MCTP, board routing, power sequencing or SI/PI. No guessed board circuit or simulation result was created.

### Jowiphon target architecture (proposed)

```mermaid
flowchart TB
  subgraph EVIDENCE["Evidence and engineering control plane"]
    LOCKER["Evidence locker<br/>photos • markings • measurements • hashes"]
    REG["Component / signal registers<br/>OBSERVED → IDENTIFIED → VERIFIED"]
    CF["CircuitForge<br/>netlists • AC MNA • masks • tolerance • reports"]
    LOCKER --> REG --> CF
  end
  subgraph REPLACEMENT["Proposed replacement platform — staged"]
    CTRL["Replacement management controller<br/>SoC selection pending requirements"]
    FW["Auditable controller firmware<br/>telemetry • watchdog • recovery"]
    IO["Isolated interface / level translation<br/>designed from verified pin data"]
    PICO["Pico 2 prototype<br/>instrumentation / proof of concept"]
    CTRL --> FW
    CTRL --> IO
    PICO -. "temporary supervised prototype;<br/>not a drop-in BMC replacement" .-> IO
  end
  subgraph COMPUTE["Compute devices — retain unless separately approved"]
    GPU2["GPU accelerator<br/>exact model to be confirmed"]
    DPU2["DPU / network processor<br/>exact model to be confirmed"]
  end
  CF -. "only evidence-backed circuits" .-> IO
  IO -. "interfaces validated before connection" .-> CTRL
  CTRL -. "future integration after acceptance" .-> GPU2
  CTRL -. "future integration after acceptance" .-> DPU2
```

The target is a **function-by-function replacement**, not an unverified board swap. The Pico 2 is a prototype/instrumentation controller; it is not assumed to replace the AST2500's complete BMC feature set. A suitable replacement management SoC must be selected against measured interface, memory, boot, security, watchdog, networking and recovery requirements.

## Replacement strategy — build together across ljrseals-dev

| Stage | Work | Exit condition |
|---|---|---|
| 0 — Preserve | Import original photographs and source survey; hash originals; record provenance | Evidence locker has immutable originals and a verified manifest |
| 1 — Identify | Read IC markings; identify flash, DRAM, eMMC, regulators and connectors | Component register supported by close-up evidence and datasheets |
| 2 — Characterize | Trace nets with power removed; measure rails, sequencing, clocks and interfaces using suitable instruments | Reviewed schematic fragments and measurement records; no guessed nets |
| 3 — Model | Create CircuitForge netlists only for fully specified subcircuits | ERC clean, solver tests pass, results cross-checked where applicable |
| 4 — Prototype | Develop isolated Pico 2 instrumentation and controller experiments | Voltage, direction, ownership, isolation and reset behavior verified |
| 5 — Replace functions | Select a replacement management SoC and migrate one function at a time | Each function passes hardware-in-loop and recovery tests |
| 6 — Integrate | Integrate controller firmware, telemetry, diagnostics and compute management | Independent review, repeatable test evidence and rollback plan |
| 7 — Board design | Produce a replacement schematic/PCB only after requirements and nets are verified | ERC/DRC, SI/PI, thermal, power and manufacturing reviews pass |

The `ljrseals-dev` ecosystem is the development home for this work. This repository is the canonical Jowiphon hardware evidence and integration record; CircuitForge is the electrical-analysis tool in this repository. Any additional repository integration must be explicit, versioned and tested rather than assumed.

## CircuitForge — included software

The complete CircuitForge package is present in [circuitforge/](circuitforge/). Its current capabilities include:

- SPICE-like passive R/C/L/V netlist parsing and electrical-rule checks.
- NumPy modified-nodal-analysis AC sweep for supported linear circuits.
- Frequency-response scoring and specification masks.
- Butterworth/Sallen-Key filter synthesis and E24 component snapping.
- Monte Carlo tolerance analysis for modeled R/C networks.
- SPICE, Graphviz and SKiDL/KiCad-oriented export paths.
- Optional ngspice cross-check and design-dossier generation.
- Optional retrieval, archive and patent-research utilities.

### Run CircuitForge

```bash
python -m venv .venv
. .venv/bin/activate
python -m pip install -e .
python -m pytest -q
python -m circuitforge.cli eval examples_rc_lowpass.spice --kind lowpass --hz 1000
python -m circuitforge.cli export examples_rc_lowpass.spice dot
```

Optional integrations require their own dependencies and credentials. Do not place API keys, firmware secrets or private board data in the repository.

### CircuitForge limits

CircuitForge's current AC MNA solver is not a full semiconductor, power-electronics, thermal, electromagnetic or high-speed signal-integrity simulator. It does not by itself validate:

- AST2500 digital logic or firmware behavior.
- GPU/DPU power sequencing or regulator stability.
- PCIe Gen4, QSFP high-speed differential channels or coax signal integrity.
- DDR/HBM timing, eye diagrams or memory training.
- Thermal performance, airflow or mechanical fit.
- Board connectivity that has not been traced and entered into a netlist.

Use dedicated SI/PI, SPICE, thermal and digital tools where required. Label simulated results separately from measured hardware results.

## Evidence locker

See [evidence/README.md](evidence/README.md). The evidence locker is the authoritative record for source photographs, close-ups, datasheets, measurements, firmware acquisition metadata, annotated copies, hashes and review decisions.

Rules:

1. Preserve original source files unchanged under `evidence/raw/`.
2. Store annotations and crops separately under `evidence/derived/`; link each derivative to its source evidence ID.
3. Record SHA-256, capture/acquisition method, date, operator, equipment and provenance where known.
4. Keep unknowns explicit. Never infer a pinout from connector appearance.
5. Firmware acquisition is read-only by default. No write/erase or programmer connection until the exact device and voltage are confirmed.
6. Do not commit secrets, private keys, credentials or unredacted sensitive data.

## Safety and change control

- No direct Pico GPIO connection to unidentified board signals.
- No 5-V signal assumption; establish each device's I/O domain and use appropriate level translation/isolation.
- No in-circuit SPI access until voltage, bus ownership and contention risks are established.
- No firmware writes, erase operations, reset manipulation or power injection without explicit approval and a recovery plan.
- Do not fabricate board nets, component values, photographs, measurements or test results.
- Keep `main` authoritative; work on feature branches and use pull requests.
- Report unexecuted physical tests as `NOT RUN`.

## Repository map

| Path | Purpose |
|---|---|
| `boards/a30x/` | Original board survey and inventory |
| `evidence/` | Evidence locker, photo register and provenance rules |
| `hardware/inventory/` | Structured component and evidence registers |
| `hardware/identification/` | Board, GPU and DPU identification records |
| `hardware/architecture/` | Chipset and system architecture notes |
| `hardware/electrical/` | Power, connector, signal and measurement records |
| `firmware/` | Flash inventory, read-only backup and recovery planning |
| `modification/` | Pico 2 architecture and electrical safety |
| `circuitforge/` | CircuitForge implementation |
| `hardware_tools/` | Evidence and hardware-document validation tools |
| `tests/` | Automated software and evidence validation tests |
| `validation/` | Acceptance criteria and known limitations |

## Validation

Run the repository checks:

```bash
python -m pytest -q
python -m hardware_tools.validate
python -m hardware_tools.evidence --help
```

Passing host tests validates software behavior only. It is not proof that the physical board has been identified, that any signal is safe to connect, or that a replacement board works.

## AST2500-A30X-RE-02 engineering records

The current continuation audit and execution boundaries are documented here:

- [RE-02 repository and engineering audit](docs/AST2500-A30X-RE-02-audit.md) — live Git baseline, evidence-locker review, hardware identity disposition, CircuitForge capability audit and CI evidence.
- [Safe hardware characterization procedure](hardware/lab/characterization-procedure.md) — staged unpowered inspection, component identification, separately approved powered measurements and bus investigation. All physical stages remain NOT RUN.
- [CircuitForge board-model gate](circuitforge/board-model/README.md) — current solver scope, unsupported features and an intentionally UNKNOWN power-distribution template.

**Photo ingestion remains blocked:** original binaries `1000004584` and `1000004585` were not found in the audited repository tree. No substitute images or board-specific schematic/netlist have been created. The A30/GA100, BlueField-2, memory and flash identities remain unverified. CircuitForge is not being extended with unvalidated board assumptions.

## Current completion status

- [x] Initial photographic survey transcribed into the repository.
- [x] CircuitForge source package present.
- [x] Hardware inventory and evidence-status documentation present.
- [x] Firmware read-only preservation guidance present.
- [ ] Original board photographs committed to the evidence locker.
- [ ] Physical IC markings independently confirmed.
- [ ] Electrical nets and power rails traced/measured.
- [ ] Board-specific circuit models created from verified values.
- [ ] Pico 2 interface electrically validated.
- [ ] Replacement management SoC selected and prototype validated.
- [ ] Replacement board schematic/PCB independently reviewed.

**Current status: DOCUMENTATION / SOFTWARE FOUNDATION. HARDWARE VALIDATION PENDING. NOT FABRICATION-READY.**


---

## JOWIPHON-VISUAL-RE-03 — Visual architecture and engineering physics

This phase adds an educational physics reference and formalizes visual provenance. It does not change the hardware identity disposition or claim a board schematic.

- [Engineering physics and visual architecture guide](docs/JOWIPHON-VISUAL-RE-03-physics-and-visual-register.md) — semiconductor switching, CPU/GPU/DPU/BMC roles, PCIe signaling, NVLink distinction, DRAM, power, thermal behavior, and CircuitForge limits.
- [AI-generated concept image register](docs/images/concepts/README.md) — five planned concept subjects, provenance rules, and binary-ingestion status.
- [Physical photo evidence search result](docs/images/evidence/README.md) — original-photo search result and evidence requirements.
- [External visual reference register](docs/images/reference/README.md) — Tom's Hardware/HP attribution and non-redistribution boundary.

### Physical photographs — search result

**NOT FOUND**: the repository's recursive `main` tree and the four inspected historical engineering/evidence branches contain no image files. Git history path queries for `1000004584` and `1000004585` returned no commits. The survey still refers to these files, but the actual bytes were unavailable for visual inspection. They remain `NOT FOUND`, not verified photographs.

### Concept artwork — separate from evidence

The concept-art directory is reserved for AI-generated illustrations. The generated images from this ChatGPT execution are not yet committed as repository binaries because the available GitHub write interface in this session does not expose a binary image upload operation. No broken image links or fabricated placeholders have been added. The asset register records the five intended illustrations and the remaining ingestion step. Every concept must carry the mandatory disclaimer.

### CircuitForge boundary

CircuitForge remains restricted to its documented supported linear network model and evidence-backed inputs. No Jowiphon netlist was fabricated or simulated. PCIe/NVLink, digital bus behavior, component identity, PCB routing, switching power sequencing, SI/PI, and thermal performance remain outside the current validation claims.

### Visual validation and physical test status

- README relative links to the new text documentation are intended to resolve from the repository root; GitHub rendering must be checked after the PR is created.
- Original hardware photo inspection: **NOT RUN — originals NOT FOUND**.
- Board-level electrical simulation: **NOT RUN — no verified netlist or measured values**.
- Physical hardware inspection, powered measurements, thermal tests, PCIe/NVLink tests: **NOT RUN**.

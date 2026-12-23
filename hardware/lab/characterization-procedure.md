# Jowiphon — Safe Hardware Characterization Procedure

**Status: PROCEDURE ONLY — NOT RUN.** No physical board was available to this software audit. This document does not authorize connection, probing, power injection, firmware access or modification.

## Gate 0 — Identify the specimen

**Equipment:** camera with macro capability, ESD-safe work surface, ESD wrist strap/mat, inspection microscope, notebook/evidence logger.

**Prerequisites:** board is disconnected from host and all external power; wait the manufacturer-specified discharge interval where known. Record board front/back, silkscreen, PCB assembly/revision, labels and package markings without removing shields or disturbing components.

**Expected observations:** readable identifiers and package markings, connector form and physical population only.

**Stop conditions:** unknown stored-energy source, damaged board, corrosion, swollen component, unclear isolation state, or any need to remove a shield/component to continue.

**Evidence:** unedited full-resolution images, original filenames, UTC capture time if available, camera metadata, board orientation, scale reference, operator and SHA-256.

## Gate 1 — Build the domain and connector register (unpowered)

**Equipment:** microscope, DMM with resistance/continuity mode, suitable fine probes, ESD precautions, board documentation.

**Prerequisites:** Gate 0 complete; board isolated from all power; identify safe ground reference from authoritative documentation or verified continuity to a known ground plane.

**Method:** map connector pin numbering from connector datasheets and board documentation. Record continuity only between explicitly identified accessible points. Do not infer nets from proximity, via alignment or similar boards.

**Expected observations:** repeatable resistance/continuity readings with exact probe points and meter mode.

**Stop conditions:** unknown reference ground, capacitive charging behavior that cannot be interpreted, unexpected low resistance, probe slip risk, or uncertainty whether another subsystem remains powered.

**Evidence:** instrument make/model/serial/calibration status, range, probe locations, polarity, readings, ambient conditions and repeat count.

## Gate 2 — Component identification

**Equipment:** microscope/camera; manufacturer datasheet repository or verified official datasheet links.

**Prerequisites:** legible top marking or authoritative assembly/BOM evidence. A generic family resemblance is insufficient.

**Method:** transcribe marking exactly; search manufacturer documentation; match package, ordering code and revision. Record manufacturer, full part number, package, supply rails, absolute maximum ratings, I/O levels, interfaces, datasheet revision/URL and evidence ID.

**Expected observations:** exact or bounded identity with confidence and unresolved suffixes.

**Stop conditions:** ambiguous marking, multiple plausible order codes, package mismatch, or datasheet not authoritative.

**Evidence:** original marking image, transcription review and datasheet hash/source metadata where retained.

## Gate 3 — Powered rail characterization (separate approval required)

**Equipment:** approved host/power arrangement, calibrated DMM, appropriately rated differential/isolated oscilloscope probes, current measurement equipment, thermal camera/thermocouple where appropriate, current-limited supply only where a board-specific power plan explicitly permits it.

**Prerequisites:** exact board identity; verified power connector pinout; known ground and power domains; safe probe points; reviewed power-on procedure; expected voltage ranges from authoritative component documentation; current limit and emergency disconnect plan.

**Method:** initially observe the board in its intended host/power configuration. Do not inject power into unknown rails. Measure only documented, approved points. Record min/nominal/max, ripple, startup timing, current, temperature, operating state and instrument setup.

**Expected observations:** repeatable rail readings within documented limits; sequencing and power-good behavior only where safely observable.

**Stop conditions:** unexpected current, rail outside limits, abnormal heating, smell/noise, unstable startup, ground potential mismatch, probe movement, or any unexplained behavior.

**Evidence:** exact measurement point diagram based on verified references, instrument IDs/calibration, probe type/attenuation/bandwidth, capture files, timestamps, host/power configuration and reviewer.

## Gate 4 — Bus and firmware investigation (separate approval required)

**Equipment:** logic analyzer/oscilloscope with appropriate voltage rating and bandwidth; high-impedance probes; correctly rated isolation/level translation; programmer only after device identity and voltage are verified.

**Prerequisites:** exact device part number, voltage, bus ownership, signal direction, pull-up domain, contention analysis and written recovery plan.

**Prohibited:** blind SPI writes, erase/program commands, reset manipulation, firmware modification, attaching a programmer to unidentified flash, or connecting Pico GPIO to unknown signals.

**Method:** begin with passive observation only at approved points. Read-only acquisition is permitted only after device voltage, ownership and non-interference are established. Hash and preserve any authorized dump; do not publish secrets.

**Stop conditions:** unknown voltage, active bus contention, ambiguous chip select, unexplained reset/clock activity, unexpected write-enable state or any requirement to write/erase.

**Evidence:** probe map, bus capture, device marking, measured logic levels, bus master/ownership evidence, acquisition command and read-only safeguards.

## Gate 5 — Pico 2 auxiliary prototype (not a BMC replacement)

**Prerequisites:** all connected signal identities, direction, voltage, power state, isolation, back-power prevention and bus ownership independently verified; interface schematic reviewed; current-limited and fault-safe prototype tested off-board.

**Method:** validate firmware and I/O against a dummy load or isolated test fixture first. Connect to the target only after separate written approval and interface-specific acceptance criteria.

**Stop conditions:** any unknown pin, voltage-domain mismatch, unverified common ground, possibility of back-powering, contention, reset/boot interference or inability to guarantee safe state.

**Evidence:** Pico board revision, firmware commit/hash, interface schematic, level-shifter/isolation part numbers, oscilloscope captures, fault-injection results and rollback evidence.

## Current execution record

- Physical board inspection: **NOT RUN — board/photo originals not available in the repository audit context.**
- Unpowered continuity mapping: **NOT RUN**.
- Powered rail characterization: **NOT RUN**.
- Bus observation / firmware read: **NOT RUN**.
- Pico electrical connection: **NOT RUN**.
- Hardware-in-loop / replacement acceptance: **NOT RUN**.

No procedure above should be interpreted as proof that any connector, rail or pin has been identified.

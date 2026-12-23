# Evidence status and provenance policy

| Status | Meaning | Promotion requirement |
|---|---|---|
| OBSERVED | Visible in referenced physical photo or inspection record. | Preserve original image/log and identify exact board/view. |
| IDENTIFIED | Identified from legible marking or uniquely identifying authoritative record. | Capture marking, package context, and source. |
| INFERRED | Plausible interpretation based on indirect evidence. | Remains inferred until direct evidence exists. |
| EXPECTED | Typical/required in a candidate design, not observed. | Must not be counted as present. |
| UNKNOWN | No defensible determination. | Keep unknown until evidence resolves it. |
| VERIFIED | Reproducible physical evidence confirms claim on this exact board/revision. | Independent review, raw evidence, method, instrument details, result. |

## Baseline audit
The survey references photographs 1000004584 and 1000004585. Neither image exists in the repository tree at baseline 374212e10b63bf8f0354ffa59e160440f40c2904. Descriptions remain reported observations, not independently inspected evidence.

The tree contains the original survey, CircuitForge source, examples, and tests. It contains no photographs, board schematic, traced netlist, flash dump, measurement log, Pico firmware, or physical validation results.

## Evidence record requirements
Each item needs immutable ID; exact board/revision; original filename and SHA-256; acquisition date/time/operator; camera/instrument make/model/serial/settings; unedited original plus separately annotated copy; supported claims and limitations; reviewer/date.

A web datasheet proves component capability, not physical population or PCB routing.

## Open requests
- E-001: original photos 1000004584 and 1000004585.
- E-002: full front/back board views and labels.
- E-003: close-up BMC/GPU/DPU/memory/flash/regulator/clock markings.
- E-004: PCB part number, revision, vendor and assembly labels.
- E-005: unpowered continuity/resistance records with instrument and probe locations.
- E-006: powered rail and thermal measurements only after board-specific procedure approval.

Physical tests: NOT RUN.

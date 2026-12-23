# Hardware and software acceptance checklist

## Repository/provenance
- [ ] Base commit and feature branch recorded.
- [ ] Original photographs preserved with SHA-256.
- [ ] Every claim has evidence ID, status, method and reviewer.
- [ ] Original source survey retained unchanged.
- [ ] Inventory schema validation passes.

## Board identity/components
- [ ] OEM/model/assembly number/PCB revision established.
- [ ] AST2500 marking/revision independently inspected.
- [ ] GPU package/OPN and PCI identity confirmed.
- [ ] DPU package/OPN and PCI identity confirmed.
- [ ] Memory/storage devices individually identified.
- [ ] Every flash part, voltage, capacity, pinout and ownership confirmed.

## Electrical
- [ ] Power input/return documented.
- [ ] Regulators/rails identified from markings and measurements.
- [ ] Sequencing/reset paths traced.
- [ ] Connector orientation and pin numbering documented.
- [ ] Every signal has voltage, direction, ownership and evidence.
- [ ] Independent electrical review completed.

## Firmware
- [ ] Read-only acquisition plan approved per device.
- [ ] Bus contention/isolation resolved.
- [ ] Two independent reads match.
- [ ] SHA-256 hashes recorded; raw images preserved.
- [ ] Recovery process reviewed; no destructive donor-board test.

## Pico 2
- [ ] Firmware builds reproducibly.
- [ ] Mock tests pass.
- [ ] Every physical conductor has reviewed pin-register entry.
- [ ] Level shifting/isolation/current limiting/back-power reviewed.
- [ ] Outputs default safe; reset/power controls absent or gated.
- [ ] Pico physical tests separate from host simulation.

## Thermal/power
- [ ] Intended host and airflow configuration recorded.
- [ ] Ambient, GPU, DPU, BMC and inlet/outlet temperatures measured.
- [ ] Power and thermal throttling logged under defined workload.
- [ ] Limits sourced from exact identified products and board design.

Unit tests, host simulations, firmware builds, HIL tests and physical measurements must be reported separately. Simulations never satisfy physical acceptance.

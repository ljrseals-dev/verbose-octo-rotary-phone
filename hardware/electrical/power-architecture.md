# Electrical power architecture — no rails asserted

**Status: UNKNOWN.** No schematic, rail measurement, regulator marking, connector pinout or sequencing evidence exists.

Investigate, without presuming presence: PCIe/auxiliary input; GPU core/memory/I/O rails; DPU SoC/DDR/I/O/storage rails; AST2500 core/I/O/DRAM/flash rails; PHY/clock support rails; standby and switched domains; ground/chassis connections.

For every confirmed rail record regulator reference and part, input source, nominal setpoint, measured min/nominal/max, load, enable and power-good relationships, sequencing, measurement location, instrument/serial/calibration, probe method, timestamp, operator and evidence ID.

## Safety
- Do not infer rails from capacitor size or platform convention.
- Do not connect a bench supply to an unknown board rail.
- Do not probe powered circuitry until board-specific safe plan and ground reference are reviewed.
- Do not attach a grounded scope clip to an unknown/floating node.
- Do not power outside the intended host/power arrangement.
- No rail is approved for Pico power or signal reference.

Voltage/current/ripple/sequencing/inrush measurements: NOT RUN.

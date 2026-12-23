# Thermal and power validation plan

**Status: PLAN ONLY. No powered thermal test has been performed.**

## Purpose

Establish a repeatable thermal/power characterization method after board identity, power requirements, intended host, and safe operating envelope are established. Do not use this plan to justify powering an unidentified board.

## Preconditions

- Confirm exact board model, PCB revision, GPU/DPU SKUs and manufacturer operating limits.
- Obtain the vendor's required system airflow/pressure and power guidance for the exact assembly.
- Confirm host slot/auxiliary power arrangement and all cooling hardware.
- Verify fan/duct direction, obstruction clearance, and inlet-air path while unpowered.
- Define emergency shutdown procedure and operator supervision.
- Calibrate/verify temperature and power instruments.

## Measurement locations

Create unique sensor IDs and photographs for:
- ambient inlet air upstream of the card;
- GPU heatsink/package-adjacent approved measurement location;
- DPU heatsink/package-adjacent approved measurement location;
- BMC package-adjacent location, if safely accessible;
- exhaust air downstream of the card;
- host inlet air and chassis ambient.

Do not attach thermocouples or probes to energized exposed conductors. Sensor attachment must not short components, obstruct airflow, or compromise insulation.

## Test sequence

1. Record board identity, firmware versions, host configuration, cooling hardware, ambient conditions, and all sensor IDs.
2. Record idle baseline after a documented stabilization period.
3. Apply a vendor-supported workload with conservative duration and explicit operator supervision.
4. Log temperatures, fan speed, inlet/exhaust conditions, host power telemetry, and device-reported throttle/error states at a fixed interval.
5. Stop on any vendor limit, unexpected odor/noise, fan failure, instability, unplanned shutdown, or rapidly rising temperature.
6. Repeat only after review; do not change multiple cooling or power variables in one comparison.
7. Preserve raw logs and calculate SHA-256 hashes.

## Required result fields

Test ID, board serial/revision, exact GPU/DPU SKU, host model, PSU, workload and software versions, airflow/fan/duct configuration, ambient temperature, sensor make/model/calibration, sample interval, duration, temperature series, power series, throttle/error events, stop reason, operator, reviewer, raw-log path, and SHA-256.

## Acceptance

No universal temperature, airflow, power, or thermal-throttle threshold is assigned here. Limits must come from the exact identified board and component documentation. A test is not accepted without reproducible raw measurements and independent review.

## Current status

Ambient/GPU/DPU/BMC temperatures: NOT RUN. Power consumption: NOT RUN. Airflow/pressure characterization: NOT RUN. Thermal throttling observation: NOT RUN.
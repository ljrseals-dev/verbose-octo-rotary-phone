# Pico 2 interface safety rules

1. No direct GPIO connection to unidentified board signal.
2. No GPIO assignment until endpoints, direction, voltage domain, absolute maximum ratings and power sequencing are documented.
3. RP2350 5 V-tolerant behavior under specified powered conditions is not permission to connect unknown 5 V, negative, transient or power-off signals.
4. Never connect two SPI masters to a shared bus without reviewed isolation/ownership design.
5. No bus drive until target power state and ownership are known.
6. No uncontrolled reset assertion. Reset defaults inactive, is hardware-limited and requires explicit reviewed command.
7. No power injection through GPIO, protection diodes, USB, level shifters or programmer adapters.
8. Pico pins may not source power to donor board.
9. No firmware write/erase path in initial firmware.
10. Watchdog, brownout, USB disconnect or invalid command leaves outputs in documented safe states; no reset/power signal asserted.
11. Physical harness must be keyed, labeled, strain-relieved and independently continuity-checked.
12. Board-side approval requires signed pin-register entry and evidence ID for every conductor.

Approved donor-board connections: NONE.

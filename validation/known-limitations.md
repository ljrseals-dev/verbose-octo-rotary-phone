# Known limitations and unresolved questions

- Board identity and PCB revision unknown.
- Baseline photo IDs are referenced but image files absent.
- AST2500 marking is reported, pending source photo review.
- BlueField-2 and GA100 claims are inferences.
- Original “24 GB HBM2e” claim unsupported; official NVIDIA A30 datasheet specifies 24 GB HBM2, and A30 itself is not established as this board's GPU.
- No board schematic, PCB layout, BOM, traced netlist or connector pinout.
- No rail voltage, sequence, reset, clock, UART, I2C, SPI or GPIO signal identified.
- No flash chip physically identified; no dump/hash exists.
- No Pico GPIO assigned; no physical connection approved.
- No physical measurement, flash acquisition, thermal test or HIL test run.
- Baseline CircuitForge software is preserved and is not represented as hardware validation.
- GitHub repository tools can inspect and edit files but cannot execute Python tests or compile Pico firmware in this session. Run in CI/local environment and retain exact output.

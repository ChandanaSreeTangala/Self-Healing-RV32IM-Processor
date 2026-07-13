# Self-Healing Quad-Core RV32IM System (Batch-08)

This repository contains the RTL implementation and source code for a **Self-Healing Quad-Core RISC-V Processor**. This project implements in-situ hardware aging compensation to mitigate silicon degradation effects (NBTI/HCI) in real-time.

## Key Features
- **Processor Core:** 7-stage pipelined RV32IM RISC-V architecture.
- **Multicore Scaling:** Symmetric 4-core topology with a Round-Robin Memory Arbiter.
- **In-Situ Monitoring:** Integrated **Replica Delay Monitors** for real-time propagation delay sensing.
- **Self-Healing Logic:** Guardband Controller and high-speed **Assist ALUs** for seamless structural compensation.
- **Telemetry:** Procedural VGA Visualization engine for real-time IPC and aging status reporting.

## Project Structure
- `riscv_baseline_processor/`: Standard RISC-V design without self-healing.
- `riscv_aging_compensation/`: The finalized Self-Healing processor implementation.
- `waveform_projects/`: Isolated testbenches and simulation environments.
- `scripts/`: Python utilities for project management and report extraction.

## Hardware Platform
- **Target FPGA:** Xilinx Artix-7 (Nexys A7-100T).
- **Clock Frequency:** 100 MHz.
- **Visualization:** VGA 640x480 @ 60Hz.

## Authors
**Batch-08**
Final Year B.Tech Research Project.

---
*Note: This repository contains the source code (Verilog) and Python scripts. Project documentation and PPTs are excluded per project requirements.*

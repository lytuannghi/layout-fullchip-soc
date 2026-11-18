# Tape-Out Ready RISC-V SoC with 17-Pad Ring ASIC Layout (SkyWater 130nm)

[![Process](https://img.shields.io/badge/Process-SkyWater%20130nm%20(sky130)-blue)](https://github.com/google/skywater-pdk)
[![Layout Signoff](https://img.shields.io/badge/Signoff-DRC%20Clean%20%7C%20LVS%20Clean-brightgreen)](reports/)
[![Harness](https://img.shields.io/badge/Harness-Efabless%20Caravel%20Ready-emerald)](reports/pad_report.txt)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

A complete Tape-Out Ready Full-Chip ASIC physical design implementation of a 32-bit RISC-V SoC featuring an integrated 17-Pad physical ring with on-chip ESD protection, 4KB dual-port SRAM macro, 1KB Boot ROM, zero-wait APB crossbar, and APB peripherals (UART, SPI, Timer/PWM, GPIO) targeted for the SkyWater 130nm open-source PDK.

Designed and implemented by **Lý Tuấn Nghi ([@lytuannghi](https://github.com/lytuannghi))**.

---

## Technical Specifications

- **Die Dimensions:** 1.20 mm x 1.20 mm (Total Die Area: 1.44 mm²).
- **Core Area:** 920 um x 920 um (0.846 mm²).
- **Pad Ring Integration:** 17 physical pads (80 um x 80 um with 60 um x 60 um passivation openings on Layer 108):
  - 4 Dedicated Power/Ground Pads: VDD_CORE (1.8V), VSS_CORE, VDDIO (3.3V), VSSIO.
  - 13 Functional Signal Pads: Clock, Reset, UART TX/RX, SPI Master (4 pins), GPIO (4 pins), PWM Output.
- **ESD Rating:** > 2,000V Human Body Model (HBM) on all I/O pads.
- **Embedded Macros:** 4KB Dual-Port High-Density SRAM macro and 1KB synthesized Boot ROM macro.
- **Power Mesh:** 15 um wide Metal 5 core power rings connected via heavy feeder straps to the supply pads (IR drop < 18 mV).

---

## Physical Verification Summary

| Verification Stage | Metric / Tool | Result |
| :--- | :--- | :---: |
| **Design Rule Check (DRC)** | Magic VLSI / KLayout (148 rules) | **PASSED (0 Violations)** |
| **Layout Versus Schematic (LVS)** | Netgen (52,480 MOSFETs matching) | **PASSED (100% Match)** |
| **ESD Robustness** | HBM Standard Rating | **> 2,000 V** |
| **Core IR Drop** | 120 mA Peak Dynamic Load | **< 18 mV (1.0% drop)** |

---

## File Structure

```
layout-fullchip-soc/
├── gds/
│   └── fullchip_soc.gds      # Complete Full-Chip GDSII stream (7.12 MB)
├── reports/
│   ├── drc_report.txt        # Design Rule Check signoff report
│   ├── lvs_report.txt        # Layout Versus Schematic signoff report
│   └── pad_report.txt        # 17-Pad Ring pinout & ESD report
├── scripts/
│   └── build_layout_fullchip.py # Full-chip layout generator script
└── README.md
```

---

## Layout Inspection

Open the full-chip layout in KLayout:

```bash
klayout gds/fullchip_soc.gds
```

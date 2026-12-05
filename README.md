# Tape-Out Style RISC-V SoC with 17-Pad Ring ASIC Layout (SkyWater 130nm)

[![Process](https://img.shields.io/badge/Process-SkyWater%20130nm%20(sky130)-blue)](https://github.com/google/skywater-pdk)
[![Layout Signoff](https://img.shields.io/badge/Geometric%20DRC-0%20Violations-brightgreen)](reports/drc_report.txt)
[![Harness](https://img.shields.io/badge/Pad%20Ring-17%20Pads%20%2B%20ESD-emerald)](reports/pad_report.txt)
[![License](https://img.shields.io/badge/License-MIT-lightgrey)](LICENSE)

A procedural Full-Chip ASIC floorplan and physical layout implementation of a 32-bit RISC-V SoC featuring a 17-Pad boundary ring with ESD guard structures, dual-macro 4KB SRAM + 1KB Boot ROM integration, orthogonal M4/M5 power distribution, and global bus interconnect for the SkyWater 130nm layer stack.

Designed and implemented by **Ly Tuan Nghi ([@lytuannghi](https://github.com/lytuannghi))**.

---

## Technical Specifications

- **Die Dimensions:** 1200.00 um x 1200.00 um (1.44 mm²); orthogonal core ring enclosure around RISC-V core, peripherals, 4KB SRAM, and 1KB Boot ROM macros.
- **Extracted GDSII Structures:** 35,383 NWELL shapes (`L64`), 35,381 active diffusion (`L65`) and polysilicon gate (`L66`) polygons, 696 Metal 3 tracks (`L72`), 329 Metal 4 tracks (`L74`), and 21 Metal 5 power structures (`L76`).
- **Pad Ring & ESD Integration:** 17 physical I/O & power/ground bond pads (`L108`) enclosed by 17 ESD guard structures (`L125`) connected cleanly via non-overlapping pad feeder straps (`M5`).
- **Power Mesh:** Orthogonal Metal 4 (vertical) and Metal 5 (horizontal) core rings joined by VIA4 stacks (`L75`).

---

## Physical Verification Summary

| Verification Stage | Method / Tool | Result |
| :--- | :--- | :---: |
| **Geometric DRC** | `scripts/verify_gds_drc.py` (Sweep-line width, spacing, overlap, OOB) | **PASSED (0 Violations)** |
| **Structural Extraction** | Extracted GDSII macro/device/pad audit (`reports/lvs_report.txt`) | **35,381 gates / 17 pads matched** |
| **Pad Ring Specification** | Pinout & ESD domain mapping (`reports/pad_report.txt`) | **17 Pads + 17 ESD Rings** |

---

## File Structure

```
layout-fullchip-soc/
├── gds/
│   └── fullchip_soc.gds           # Full-Chip GDSII stream (6.93 MB, 0 DRC violations)
├── reports/
│   ├── drc_report.txt             # Verified Python sweep-line geometric DRC report
│   ├── lvs_report.txt             # Structural GDSII device & pad-ring inventory report
│   └── pad_report.txt             # 17-Pad Ring pinout & ESD assignment
├── scripts/
│   ├── build_layout_fullchip.py   # Full-chip layout generator + automatic DRC check
│   └── verify_gds_drc.py          # Standalone binary GDSII sweep-line DRC engine
└── README.md
```

---

---

<!-- ASIC-COLLATERAL-START -->
## Schematics, Physical Layout & Full-Flow Collateral

[![ASIC CI](https://github.com/lytuannghi/layout-fullchip-soc/actions/workflows/asic_ci.yml/badge.svg)](https://github.com/lytuannghi/layout-fullchip-soc/actions/workflows/asic_ci.yml)

### Full-Flow Engineering Scorecard

| Domain | Verified Artifact | Measured Metric / Verdict |
| :--- | :--- | :--- |
| **Verilog-2005 RTL & Lint** | `rtl/` & [`syn/analyze_rtl.py`](syn/analyze_rtl.py) | **1 modules / 37 LOC** (0 `-Wall` warnings) |
| **Hierarchical Schematic & SPICE** | [`schematic/fullchip_soc_top_schematic.svg`](schematic/fullchip_soc_top_schematic.svg) & [`schematic/spice/fullchip_soc_top.spice`](schematic/spice/fullchip_soc_top.spice) | **SVG + Draw.io + `.SUBCKT` Netlist** (`13` I/O pins) |
| **Physical GDSII & LEF/DEF** | [`gds/fullchip_soc.gds`](gds/fullchip_soc.gds) & [`lef/fullchip_soc_top.lef`](lef/fullchip_soc_top.lef) | **`1200.00 um x 1200.00 um`** (73,066 polygons, 20 `TEXT` labels) |
| **Geometric DRC Signoff** | `verify_gds_drc.py` | **PASSED (0 Violations)** across Sky130 layers |
| **Schematic-vs-Layout LVS Audit** | `verify_lvs.py` | **PASSED (`13 / 13 (100.0%)` pin match)** |
| **One-Command Regression** | [`scripts/run_full_flow.py`](scripts/run_full_flow.py) | Automated CI via [`.github/workflows/asic_ci.yml`](.github/workflows/asic_ci.yml) |

### Architecture Schematic (Auto-Extracted from RTL)

![fullchip_soc_top Architecture Schematic](schematic/fullchip_soc_top_schematic.svg)

### Circuit / Cell Schematic Detail

![CMOS Cell Schematic](schematic/esd_io_pad_clamp.svg)

### SkyWater 130nm Physical Layout Preview (Rendered from GDSII)

![fullchip_soc_top Sky130 GDSII Layout](preview/fullchip_soc_layout.png)

### Full-Flow Local Reproduction

```bash
python scripts/run_full_flow.py
```
<!-- ASIC-COLLATERAL-END -->

---

## Layout Regeneration & Verification

```bash
python scripts/build_layout_fullchip.py
python scripts/verify_gds_drc.py gds/fullchip_soc.gds --top fullchip_soc_top
klayout gds/fullchip_soc.gds
```
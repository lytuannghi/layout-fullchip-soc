# Architecture & Physical Design Collateral: `layout-fullchip-soc`

- **Top Module:** `fullchip_soc_top`
- **Process Target:** SkyWater 130nm (`sky130_fd_sc_hd` / `sky130_fd_pr`, 1P5M)
- **RTL Scope:** 1 modules, 37 non-comment Verilog-2005 lines, 13 top-level ports
- **Die Dimensions:** `1200.00 um x 1200.00 um` (73,066 polygons, 20 GDSII labels)
- **Verification Status:** `iverilog -Wall -g2005` (0 warnings, self-checking TB PASS)
- **Physical Verification:** `0` geometric DRC violations | Structural LVS Pin Match: `13 / 13 (100.0%)`

## Generated Artifacts

| Layer | Artifact Path | Purpose |
| :--- | :--- | :--- |
| Top RTL Schematic | [`schematic/fullchip_soc_top_schematic.svg`](../schematic/fullchip_soc_top_schematic.svg) | Vector block & bus schematic parsed from Verilog RTL |
| Editable Diagram | [`schematic/fullchip_soc_top_schematic.drawio`](../schematic/fullchip_soc_top_schematic.drawio) | Diagrams.net / Draw.io editable architecture XML |
| SPICE / CDL Netlist | [`schematic/spice/fullchip_soc_top.spice`](../schematic/spice/fullchip_soc_top.spice) | Structural Sky130 `.SUBCKT` hierarchy netlist |
| Physical GDSII Stream | [`gds/fullchip_soc.gds`](../gds/fullchip_soc.gds) | SkyWater 130nm layer stack + `TEXT` pin & macro labels |
| Layout Preview PNG | [`preview/fullchip_soc_layout.png`](../preview/fullchip_soc_layout.png) | Multi-layer GDSII silicon floorplan render |
| LEF / DEF Abstracts | [`lef/fullchip_soc_top.lef`](../lef/fullchip_soc_top.lef), [`def/fullchip_soc_top.def`](../def/fullchip_soc_top.def) | LEF 5.8 macro abstract & DEF 5.8 floorplan |

## RTL Module Breakdown

| Module | Source File | LOC | Submodules Instantiated |
| :--- | :--- | ---: | :--- |
| `fullchip_soc_top` | `rtl/fullchip_soc_top.v` | 21 | Leaf module |

## Sign-Off Boundaries
- RTL compilation uses `iverilog -Wall -g2005` with self-checking verification testbenches.
- Geometric DRC and Structural LVS validate polygon rules, pin label alignment, macro partitions, and PDN ring separation.
- Foundry sign-off STA (post-route SPEF) and transistor-level extraction require external OpenSTA / Magic / Netgen with Sky130 PDK decks.

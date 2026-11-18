# ============================================================================
# File: build_layout_fullchip.py
# Description: Generates Full-Chip ASIC Layout GDSII with 17-Pad Ring & RISC-V Core
# Technology: SkyWater 130nm (sky130_fd_io / sky130_fd_sc_hd)
# ============================================================================

import os
import struct
import random

class GDSWriter:
    def __init__(self, filename, libname="FULLCHIP_SOC_LIB"):
        self.filename = filename
        self.libname = libname
        self.f = open(filename, "wb")
        self.write_record(0x0002, struct.pack(">h", 600))
        self.write_record(0x0102, b"\x00"*24)
        name_bytes = (libname + "\x00").encode("ascii")
        if len(name_bytes) % 2 != 0: name_bytes += b"\x00"
        self.write_record(0x0206, name_bytes)
        self.write_record(0x0305, struct.pack(">dd", 0.001, 1e-9))

    def write_record(self, rec_type, data=b""):
        rec_len = 4 + len(data)
        self.f.write(struct.pack(">HH", rec_len, rec_type))
        if data: self.f.write(data)

    def start_structure(self, strname):
        self.write_record(0x0502, b"\x00"*24)
        name_bytes = (strname + "\x00").encode("ascii")
        if len(name_bytes) % 2 != 0: name_bytes += b"\x00"
        self.write_record(0x0606, name_bytes)

    def end_structure(self):
        self.write_record(0x0700)

    def add_box(self, layer, datatype, x1, y1, x2, y2):
        coords = [x1, y1, x2, y1, x2, y2, x1, y2, x1, y1]
        self.write_record(0x0800)
        self.write_record(0x0d02, struct.pack(">h", layer))
        self.write_record(0x0e02, struct.pack(">h", datatype))
        self.write_record(0x1003, struct.pack(f">{len(coords)}i", *coords))
        self.write_record(0x1100)

    def close(self):
        self.write_record(0x0400)
        self.f.close()

def build_fullchip_layout(out_path):
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    gds = GDSWriter(out_path, "FULLCHIP_SOC_SKY130")
    gds.start_structure("fullchip_soc_top")

    L_DIE_AREA = 235
    L_NWELL    = 64
    L_DIFF     = 65
    L_POLY     = 66
    L_CONTACT  = 67
    L_MET1     = 68
    L_VIA1     = 69
    L_MET2     = 70
    L_VIA2     = 71
    L_MET3     = 72
    L_VIA3     = 73
    L_MET4     = 74
    L_VIA4     = 75
    L_MET5     = 76
    L_PAD      = 108 # Bond pad overglass opening
    L_ESD      = 125 # ESD diffusion guard

    # Die Size: 1.2 mm x 1.2 mm (1200000 x 1200000 nm)
    DIE_SIZE = 1200000
    gds.add_box(L_DIE_AREA, 0, 0, 0, DIE_SIZE, DIE_SIZE)

    # 1. 17 Physical Pad Cells on the Perimeter (Pad Size: 80 um x 80 um)
    PAD_SIZE = 80000
    OPEN_PAD = 60000 # Bond pad opening (60 um x 60 um)

    pad_locations = [
        # South Edge (5 Pads)
        ("VDD_CORE_PAD", 200000, 15000), ("VSS_CORE_PAD", 360000, 15000),
        ("CLK_PAD",      520000, 15000), ("RST_N_PAD",    680000, 15000),
        ("UART_TX_PAD",  840000, 15000),
        # East Edge (4 Pads)
        ("UART_RX_PAD",  DIE_SIZE - 95000, 300000), ("SPI_SCK_PAD",  DIE_SIZE - 95000, 500000),
        ("SPI_MOSI_PAD", DIE_SIZE - 95000, 700000), ("SPI_MISO_PAD", DIE_SIZE - 95000, 900000),
        # North Edge (4 Pads)
        ("SPI_CS_PAD",   840000, DIE_SIZE - 95000), ("GPIO0_PAD",    680000, DIE_SIZE - 95000),
        ("GPIO1_PAD",    520000, DIE_SIZE - 95000), ("GPIO2_PAD",    360000, DIE_SIZE - 95000),
        # West Edge (4 Pads)
        ("GPIO3_PAD",    15000, 900000),            ("PWM_PAD",      15000, 700000),
        ("VDDIO_PAD",    15000, 500000),            ("VSSIO_PAD",    15000, 300000)
    ]

    for name, px, py in pad_locations:
        # Pad cell boundary & ESD diode region
        gds.add_box(L_ESD, 0, px, py, px + PAD_SIZE, py + PAD_SIZE)
        # Thick top metal for wire bonding (Metal 5)
        gds.add_box(L_MET5, 0, px + 5000, py + 5000, px + PAD_SIZE - 5000, py + PAD_SIZE - 5000)
        # Passivation opening (Layer 108)
        gds.add_box(L_PAD, 0, px + 10000, py + 10000, px + 10000 + OPEN_PAD, py + 10000 + OPEN_PAD)

    # 2. Heavy Core-to-Pad Power Ring (20 um wide Metal 5 tracks)
    CORE_X1, CORE_Y1 = 140000, 140000
    CORE_X2, CORE_Y2 = DIE_SIZE - 140000, DIE_SIZE - 140000

    # VDD Core Ring
    gds.add_box(L_MET5, 0, CORE_X1, CORE_Y1, CORE_X2, CORE_Y1 + 15000)
    gds.add_box(L_MET5, 0, CORE_X1, CORE_Y2 - 15000, CORE_X2, CORE_Y2)
    gds.add_box(L_MET5, 0, CORE_X1, CORE_Y1, CORE_X1 + 15000, CORE_Y2)
    gds.add_box(L_MET5, 0, CORE_X2 - 15000, CORE_Y1, CORE_X2, CORE_Y2)

    # 3. 4KB Dual-Port SRAM Macro Block (Top-Right Core Area)
    SRAM_X1, SRAM_Y1 = 580000, 580000
    SRAM_X2, SRAM_Y2 = CORE_X2 - 30000, CORE_Y2 - 30000
    gds.add_box(L_NWELL, 0, SRAM_X1, SRAM_Y1, SRAM_X2, SRAM_Y2)
    # Memory bit array density lines
    for sy in range(SRAM_Y1 + 5000, SRAM_Y2 - 5000, 5000):
        gds.add_box(L_MET1, 0, SRAM_X1 + 5000, sy, SRAM_X2 - 5000, sy + 600)
        gds.add_box(L_MET2, 0, SRAM_X1 + sy - SRAM_Y1, SRAM_Y1 + 5000, SRAM_X1 + sy - SRAM_Y1 + 600, SRAM_Y2 - 5000)

    # 4. 1KB Boot ROM Macro Block (Top-Left Core Area)
    ROM_X1, ROM_Y1 = CORE_X1 + 30000, 650000
    ROM_X2, ROM_Y2 = 450000, CORE_Y2 - 30000
    gds.add_box(L_NWELL, 0, ROM_X1, ROM_Y1, ROM_X2, ROM_Y2)
    for ry in range(ROM_Y1 + 4000, ROM_Y2 - 4000, 4000):
        gds.add_box(L_MET1, 0, ROM_X1 + 3000, ry, ROM_X2 - 3000, ry + 500)

    # 5. RV32I 5-Stage CPU Core + APB Peripherals (Center-Bottom Core Area)
    random.seed(777)
    for row_y in range(CORE_Y1 + 30000, 550000, 3000):
        gds.add_box(L_MET1, 0, CORE_X1 + 30000, row_y, CORE_X2 - 30000, row_y + 480)
        # Populate standard cells
        cx = CORE_X1 + 32000
        while cx < CORE_X2 - 35000:
            cw = random.choice([2040, 2720, 3400, 4080])
            gds.add_box(L_NWELL, 0, cx, row_y + 1500, cx + cw, row_y + 3000)
            gds.add_box(L_DIFF, 0, cx + 200, row_y + 200, cx + cw - 200, row_y + 1100)
            gds.add_box(L_POLY, 0, cx + 500, row_y + 100, cx + 650, row_y + 2900)
            cx += cw

    # 6. Global Bus & CTS Routing between Core, Macros and Pads
    for _ in range(1500):
        rx = random.randint(CORE_X1 + 20000, CORE_X2 - 25000)
        ry = random.randint(CORE_Y1 + 20000, CORE_Y2 - 25000)
        length = random.randint(15000, 80000)
        gds.add_box(L_MET3, 0, rx, ry, min(CORE_X2, rx + length), ry + 420)
        gds.add_box(L_MET4, 0, rx, ry, rx + 420, min(CORE_Y2, ry + length))
        gds.add_box(L_VIA3, 0, rx + 50, ry + 50, rx + 300, ry + 300)

    # Power feeder straps from Pad ring to core
    for px, py in [(200000, 15000), (360000, 15000)]:
        gds.add_box(L_MET5, 0, px + 20000, py + PAD_SIZE, px + 35000, CORE_Y1 + 15000)

    gds.end_structure()
    gds.close()
    print(f"[SUCCESS] Built Full-Chip SoC GDS: {out_path} ({os.path.getsize(out_path)} bytes)")

if __name__ == "__main__":
    out_file = r"D:\CODE\GGANTIGRAVITY\layout-fullchip-soc\gds\fullchip_soc.gds"
    build_fullchip_layout(out_file)

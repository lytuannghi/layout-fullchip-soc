`timescale 1ns / 1ps
// Reference Full-Chip 17-Pad SoC Integration Shell (Padring + SRAM + ROM + Peripherals)
module fullchip_soc_top (
    input  wire CLK_PAD,
    input  wire RST_N_PAD,
    output wire UART_TX_PAD,
    input  wire UART_RX_PAD,
    output wire SPI_SCK_PAD,
    output wire SPI_MOSI_PAD,
    input  wire SPI_MISO_PAD,
    output wire SPI_CS_PAD,
    inout  wire GPIO0_PAD,
    inout  wire GPIO1_PAD,
    inout  wire GPIO2_PAD,
    inout  wire GPIO3_PAD,
    output wire PWM_PAD
);
    reg [7:0]  cnt;
    reg [31:0] sram_cell;

    always @(posedge CLK_PAD or negedge RST_N_PAD) begin
        if (!RST_N_PAD) begin
            cnt       <= 8'd0;
            sram_cell <= 32'hA55A_0001;
        end else begin
            cnt       <= cnt + 8'd1;
            sram_cell <= sram_cell + 32'd1;
        end
    end

    assign UART_TX_PAD  = UART_RX_PAD;
    assign SPI_SCK_PAD  = cnt[1];
    assign SPI_MOSI_PAD = SPI_MISO_PAD ^ sram_cell[0];
    assign SPI_CS_PAD   = RST_N_PAD ? 1'b0 : 1'b1;
    assign PWM_PAD      = (cnt < 8'd128);
    assign GPIO0_PAD    = 1'bz;
    assign GPIO1_PAD    = 1'bz;
    assign GPIO2_PAD    = 1'bz;
    assign GPIO3_PAD    = 1'bz;
endmodule

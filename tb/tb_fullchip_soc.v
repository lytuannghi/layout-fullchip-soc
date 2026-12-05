`timescale 1ns / 1ps
module tb_fullchip_soc;
    reg CLK_PAD = 0, RST_N_PAD = 0, UART_RX_PAD = 1, SPI_MISO_PAD = 0;
    wire UART_TX_PAD, SPI_SCK_PAD, SPI_MOSI_PAD, SPI_CS_PAD, PWM_PAD;
    wire GPIO0_PAD, GPIO1_PAD, GPIO2_PAD, GPIO3_PAD;

    always #10 CLK_PAD = ~CLK_PAD;

    fullchip_soc_top u_dut (
        .CLK_PAD(CLK_PAD), .RST_N_PAD(RST_N_PAD),
        .UART_TX_PAD(UART_TX_PAD), .UART_RX_PAD(UART_RX_PAD),
        .SPI_SCK_PAD(SPI_SCK_PAD), .SPI_MOSI_PAD(SPI_MOSI_PAD),
        .SPI_MISO_PAD(SPI_MISO_PAD), .SPI_CS_PAD(SPI_CS_PAD),
        .GPIO0_PAD(GPIO0_PAD), .GPIO1_PAD(GPIO1_PAD),
        .GPIO2_PAD(GPIO2_PAD), .GPIO3_PAD(GPIO3_PAD),
        .PWM_PAD(PWM_PAD)
    );

    integer pass_cnt = 0, fail_cnt = 0;
    initial begin
        #35 RST_N_PAD = 1;
        #20;
        if (SPI_CS_PAD === 1'b0 && PWM_PAD === 1'b1) pass_cnt = pass_cnt + 1; else fail_cnt = fail_cnt + 1;
        UART_RX_PAD = 1'b0; #5;
        if (UART_TX_PAD === 1'b0) pass_cnt = pass_cnt + 1; else fail_cnt = fail_cnt + 1;
        UART_RX_PAD = 1'b1; #5;
        if (UART_TX_PAD === 1'b1) pass_cnt = pass_cnt + 1; else fail_cnt = fail_cnt + 1;
        #2600;
        if (PWM_PAD === 1'b0) pass_cnt = pass_cnt + 1; else fail_cnt = fail_cnt + 1;
        $display("[SUMMARY] layout-fullchip-soc: %0d passed, %0d failed", pass_cnt, fail_cnt);
        if (fail_cnt != 0) $fatal(1, "Fullchip SoC test failed");
        $finish;
    end
endmodule

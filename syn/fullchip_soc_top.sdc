create_clock -name clk -period 20.000 [get_ports CLK_PAD]
set_input_delay 2.5 -clock clk [all_inputs]
set_output_delay 2.5 -clock clk [all_outputs]

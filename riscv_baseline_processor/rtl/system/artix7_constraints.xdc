## This file is a general .xdc for the Nexys4 DDR Rev. C
## Mapped for the Self-Healing Processor

set_property CFGBVS VCCO [current_design]
set_property CONFIG_VOLTAGE 3.3 [current_design]

## Clock signal
set_property -dict { PACKAGE_PIN E3    IOSTANDARD LVCMOS33 } [get_ports { sys_clk }]; 
create_clock -add -name sys_clk_pin -period 10.00 -waveform {0 5} [get_ports {sys_clk}];

## Switches
set_property -dict { PACKAGE_PIN J15   IOSTANDARD LVCMOS33 } [get_ports { sw_aging_en }]; # SW[0]
set_property -dict { PACKAGE_PIN L16   IOSTANDARD LVCMOS33 } [get_ports { rst_btn_n }];   # SW[1] - Using switch 1 for persistent reset

## LEDs (Used to show if the core is stalled/crashed)
set_property -dict { PACKAGE_PIN H17   IOSTANDARD LVCMOS33 } [get_ports { led_core_stalled[0] }]; 
set_property -dict { PACKAGE_PIN K15   IOSTANDARD LVCMOS33 } [get_ports { led_core_stalled[1] }]; 
set_property -dict { PACKAGE_PIN J13   IOSTANDARD LVCMOS33 } [get_ports { led_core_stalled[2] }]; 
set_property -dict { PACKAGE_PIN N14   IOSTANDARD LVCMOS33 } [get_ports { led_core_stalled[3] }]; 

## VGA Connector
set_property -dict { PACKAGE_PIN A3    IOSTANDARD LVCMOS33 } [get_ports { vga_r[0] }]; 
set_property -dict { PACKAGE_PIN B4    IOSTANDARD LVCMOS33 } [get_ports { vga_r[1] }]; 
set_property -dict { PACKAGE_PIN C5    IOSTANDARD LVCMOS33 } [get_ports { vga_r[2] }]; 
set_property -dict { PACKAGE_PIN A4    IOSTANDARD LVCMOS33 } [get_ports { vga_r[3] }]; 

set_property -dict { PACKAGE_PIN C6    IOSTANDARD LVCMOS33 } [get_ports { vga_g[0] }]; 
set_property -dict { PACKAGE_PIN A5    IOSTANDARD LVCMOS33 } [get_ports { vga_g[1] }]; 
set_property -dict { PACKAGE_PIN B6    IOSTANDARD LVCMOS33 } [get_ports { vga_g[2] }]; 
set_property -dict { PACKAGE_PIN A6    IOSTANDARD LVCMOS33 } [get_ports { vga_g[3] }]; 

set_property -dict { PACKAGE_PIN B7    IOSTANDARD LVCMOS33 } [get_ports { vga_b[0] }]; 
set_property -dict { PACKAGE_PIN C7    IOSTANDARD LVCMOS33 } [get_ports { vga_b[1] }]; 
set_property -dict { PACKAGE_PIN D7    IOSTANDARD LVCMOS33 } [get_ports { vga_b[2] }]; 
set_property -dict { PACKAGE_PIN D8    IOSTANDARD LVCMOS33 } [get_ports { vga_b[3] }]; 

set_property -dict { PACKAGE_PIN B11   IOSTANDARD LVCMOS33 } [get_ports { hsync }];
set_property -dict { PACKAGE_PIN B12   IOSTANDARD LVCMOS33 } [get_ports { vsync }];

## UART
set_property -dict { PACKAGE_PIN D4    IOSTANDARD LVCMOS33 } [get_ports { tx_out }]; 

## 7 segment display
set_property -dict { PACKAGE_PIN T10   IOSTANDARD LVCMOS33 } [get_ports { cathode[0] }]; # CA
set_property -dict { PACKAGE_PIN R10   IOSTANDARD LVCMOS33 } [get_ports { cathode[1] }]; # CB
set_property -dict { PACKAGE_PIN K16   IOSTANDARD LVCMOS33 } [get_ports { cathode[2] }]; # CC
set_property -dict { PACKAGE_PIN K13   IOSTANDARD LVCMOS33 } [get_ports { cathode[3] }]; # CD
set_property -dict { PACKAGE_PIN P15   IOSTANDARD LVCMOS33 } [get_ports { cathode[4] }]; # CE
set_property -dict { PACKAGE_PIN T11   IOSTANDARD LVCMOS33 } [get_ports { cathode[5] }]; # CF
set_property -dict { PACKAGE_PIN L18   IOSTANDARD LVCMOS33 } [get_ports { cathode[6] }]; # CG
set_property -dict { PACKAGE_PIN H15   IOSTANDARD LVCMOS33 } [get_ports { cathode[7] }]; # DP

set_property -dict { PACKAGE_PIN J17   IOSTANDARD LVCMOS33 } [get_ports { anode[0] }]; 
set_property -dict { PACKAGE_PIN J18   IOSTANDARD LVCMOS33 } [get_ports { anode[1] }]; 
set_property -dict { PACKAGE_PIN T9    IOSTANDARD LVCMOS33 } [get_ports { anode[2] }]; 
set_property -dict { PACKAGE_PIN J14   IOSTANDARD LVCMOS33 } [get_ports { anode[3] }]; 
set_property -dict { PACKAGE_PIN P14   IOSTANDARD LVCMOS33 } [get_ports { anode[4] }]; 
set_property -dict { PACKAGE_PIN T14   IOSTANDARD LVCMOS33 } [get_ports { anode[5] }]; 
set_property -dict { PACKAGE_PIN K2    IOSTANDARD LVCMOS33 } [get_ports { anode[6] }]; 
set_property -dict { PACKAGE_PIN U13   IOSTANDARD LVCMOS33 } [get_ports { anode[7] }];

## Timing Exemptions & I/O Delays
# Define the 25MHz VGA generated clock coming from the div_cnt toggler
create_generated_clock -name clk_25mhz -source [get_ports sys_clk] -divide_by 4 [get_pins div_cnt_reg[1]/Q]

# Default Input Delays
set_input_delay -clock [get_clocks sys_clk_pin] -min -add_delay 2.000 [get_ports rst_btn_n]
set_input_delay -clock [get_clocks sys_clk_pin] -max -add_delay 4.000 [get_ports rst_btn_n]
set_input_delay -clock [get_clocks sys_clk_pin] -min -add_delay 2.000 [get_ports sw_aging_en]
set_input_delay -clock [get_clocks sys_clk_pin] -max -add_delay 4.000 [get_ports sw_aging_en]

# Default Output Delays
set_output_delay -clock [get_clocks sys_clk_pin] -min -add_delay 1.000 [get_ports {anode[*] cathode[*] tx_out}]
set_output_delay -clock [get_clocks sys_clk_pin] -max -add_delay 3.000 [get_ports {anode[*] cathode[*] tx_out}]

set_output_delay -clock [get_clocks clk_25mhz] -min -add_delay 1.000 [get_ports {vga_r[*] vga_g[*] vga_b[*] hsync vsync}]
set_output_delay -clock [get_clocks clk_25mhz] -max -add_delay 3.000 [get_ports {vga_r[*] vga_g[*] vga_b[*] hsync vsync}]

set_output_delay -clock [get_clocks sys_clk_pin] -min -add_delay 1.000 [get_ports led_core_stalled[*]]
set_output_delay -clock [get_clocks sys_clk_pin] -max -add_delay 3.000 [get_ports led_core_stalled[*]]

# -----------------------------------------------------------------------------
# Exempt Asynchronous Visual/Physical Paths
# -----------------------------------------------------------------------------
# The 7-segment display and status LEDs are purely visual metrics that the human eye reads. 
# They do not need to strictly meet a 10ns launch-to-capture path into the physical FPGA pins.
set_false_path -to [get_ports {anode[*] cathode[*] led_core_stalled[*] tx_out}]

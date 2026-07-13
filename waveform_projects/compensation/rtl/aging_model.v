`timescale 1ns / 1ps

module aging_model (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        aging_enable,  // 0 = Normal, 1 = Aged
    input  wire [31:0] alu_in,
    output wire [31:0] alu_out_delayed,
    output wire        valid_timing
);

    // In a real FPGA, this is combinational routing delay.
    // For simulation waveforms, we explicitly model the clock-domain failure.
    
    // We delay the ALU output by "synthesizing" a late arrival.
    // If aging_enable is 1, the signal arrives AFTER the 10ns clock edge, 
    // causing a setup violation (valid_timing goes low).
    
    assign alu_out_delayed = alu_in; // Data is the same
    
    // valid_timing stays high normally. If aging is on, it simulates dropping the valid bit.
    assign valid_timing = aging_enable ? 1'b0 : 1'b1;

endmodule

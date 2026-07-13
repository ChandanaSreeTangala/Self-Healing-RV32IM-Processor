`timescale 1ns / 1ps

// Aging Model (EX1 -> EX2 boundary injector)
// Physically forces timing degradation on the ALU combinatorial path
module aging_model #(
    parameter MAX_DELAY = 10
)(
    input  wire        clk,
    input  wire        rst_n,

    // Environmental / Aging Rate Inputs
    input  wire [11:0] xadc_temp_raw,  // Simulated or real XADC temperature
    input  wire [31:0] process_offset, // Manufacturing variance
    input  wire        synthetic_aging_en,

    // Base inputs from EX1
    input  wire [31:0] alu_in_a,
    input  wire [31:0] alu_in_b,
    input  wire        valid_in,

    // Delayed outputs to EX2 / Monitors
    output wire [31:0] alu_res_degraded,
    output wire        valid_out,
    
    // Status
    output reg  [31:0] accumulated_drift
);

    // ALU Logic (Standard critical path representation)
    wire [31:0] alu_res = alu_in_a + alu_in_b; 
    
    // 1. Accumulate Drift based on Temperature and Synthetic Stress
    // In hardware, aging is extremely slow (years). We artificially accelerate it.
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            accumulated_drift <= 0; // Fixed: Must be constant 0 for BRAM/Reg inference
        end else if (synthetic_aging_en) begin
            // Aging rate grows faster at higher temperatures.
            // XADC raw: 12-bit ~ 0 to 4095. Let's scale it.
            // Adding process_offset here as it is a base additive penalty
            accumulated_drift <= accumulated_drift + {20'b0, xadc_temp_raw} + process_offset;
        end
    end

    // 2. Map Accumulated Drift to Discrete Delay Cycles
    // For FPGA simulation, since we can't easily stretch combinational logic delays
    // arbitrarily in a reliable way, we model the delay by trapping the result in a shift register.
    // The higher the drift, the further back in the shift register we tap the result.
    
    wire [3:0] injected_delay = (accumulated_drift[31:24] > MAX_DELAY) ? MAX_DELAY : accumulated_drift[27:24];

    reg [31:0] delay_pipe_res [0:MAX_DELAY-1];
    reg        delay_pipe_val [0:MAX_DELAY-1];
    
    integer i;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            for (i=0; i<MAX_DELAY; i=i+1) begin
                delay_pipe_res[i] <= 0;
                delay_pipe_val[i] <= 0;
            end
        end else begin
            delay_pipe_res[0] <= alu_res;
            delay_pipe_val[0] <= valid_in;
            for (i=1; i<MAX_DELAY; i=i+1) begin
                delay_pipe_res[i] <= delay_pipe_res[i-1];
                delay_pipe_val[i] <= delay_pipe_val[i-1];
            end
        end
    end

    assign alu_res_degraded = delay_pipe_res[injected_delay];
    assign valid_out        = delay_pipe_val[injected_delay];

endmodule

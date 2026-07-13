`timescale 1ns / 1ps

// FPGA-synthesizable Delay Model
// Simulates aging by artificially injecting variable delay into a combinatorial path.
// In actual FPGAs, standard logic cells don't easily allow arbitrary delay insertion.
// We model it using a shift register or counter-based variable delay line.
module delay_model #(
    parameter MAX_DELAY_CYCLES = 10
)(
    input  wire        clk,
    input  wire        rst_n,
    
    // Environmental / Stress Inputs driving the aging rate
    input  wire [31:0] process_var_offset,
    input  wire [31:0] temp_acceleration,
    input  wire        stress_enable, // Driven when core is active (e.g., executing instructions)

    // Data path to delay
    input  wire [31:0] data_in,
    input  wire        valid_in,
    
    // Delayed output
    output wire [31:0] data_out,
    output wire        valid_out,

    // Expose simulated raw aging metric
    output reg [31:0]  simulated_aging_drift
);

    // Aging Accumulator Module
    // In a real device, BTI/HCI accumulates over years. Here we accelerate it based on stress.
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            simulated_aging_drift <= process_var_offset; // Base delay
        end else if (stress_enable) begin
            // Simplified aging growth: Base + Time * TempFactor
            // In a real test, this could be a non-linear LUT
            simulated_aging_drift <= simulated_aging_drift + temp_acceleration;
        end
    end

    // Map the continuous aging drift value to a discrete number of delay cycles for FPGA simulation
    // This represents the "extra delay" a signal experiences due to aging.
    wire [3:0] injected_delay_cycles = (simulated_aging_drift[31:24] > MAX_DELAY_CYCLES) ? MAX_DELAY_CYCLES : simulated_aging_drift[27:24];

    // Variable Delay Line (Shift Register approach)
    reg [31:0] delay_pipe_data [0:MAX_DELAY_CYCLES-1];
    reg        delay_pipe_valid [0:MAX_DELAY_CYCLES-1];
    
    integer i;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            for (i = 0; i < MAX_DELAY_CYCLES; i = i + 1) begin
                delay_pipe_data[i] <= 32'h0;
                delay_pipe_valid[i] <= 1'b0;
            end
        end else begin
            delay_pipe_data[0] <= data_in;
            delay_pipe_valid[0] <= valid_in;
            for (i = 1; i < MAX_DELAY_CYCLES; i = i + 1) begin
                delay_pipe_data[i] <= delay_pipe_data[i-1];
                delay_pipe_valid[i] <= delay_pipe_valid[i-1];
            end
        end
    end

    // Tap the shift register at the calculated delay index
    // If injected = 0, no extra delay (just 1 cycle intrinsic pipe).
    assign data_out  = delay_pipe_data[injected_delay_cycles];
    assign valid_out = delay_pipe_valid[injected_delay_cycles];

endmodule

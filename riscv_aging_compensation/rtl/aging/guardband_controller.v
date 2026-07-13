`timescale 1ns / 1ps

// Guardband Controller
// Estimates slack degradation based on replica monitor warnings
// and actively routes logic to the assist ALU path to preserve IPC and Clock.
module guardband_controller #(
    parameter DATA_WIDTH = 32
)(
    input  wire                  clk,
    input  wire                  rst_n,

    // Inputs from monitors
    input  wire                  margin_warning,
    
    // Core datapath inputs
    input  wire [DATA_WIDTH-1:0] nominal_alu_res, // from degraded aging model
    input  wire [DATA_WIDTH-1:0] assist_alu_res,  // from parallel assist path
    
    // Outputs back to Core EX2 stage
    output reg  [DATA_WIDTH-1:0] compensated_res,
    output reg                   compensation_active
);

    // Simple sticky fault / hysteresis logic for research demonstration
    // Once margin erosion happens consistently, permanently latch compensation.
    // In a real device, this could be periodic or cooling-aware.
    
    reg [7:0] warning_counter;
    localparam THRESHOLD = 8'd10;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            warning_counter <= 0;
            compensation_active <= 0;
            compensated_res <= 0;
        end else begin
            if (margin_warning && !compensation_active) begin
                if (warning_counter < THRESHOLD)
                    warning_counter <= warning_counter + 1;
                else
                    compensation_active <= 1'b1; // Permanently switch path
            end
            
            // Dynamic Rerouting (Bypass the degraded critical path entirely)
            if (compensation_active) begin
                compensated_res <= assist_alu_res;
            end else begin
                // Still operating within safe margin bounds
                compensated_res <= nominal_alu_res; 
            end
        end
    end

endmodule

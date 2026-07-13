`timescale 1ns / 1ps

// Performance Integrity Checker & Monitor
// Tracks throughput (Instructions Per Cycle), retired instructions,
// and compensation triggers. Validates system-level stability.
module perf_monitor #(
    parameter IPC_WINDOW_SHIFT = 12 // 2^12 = 4096 cycles over which to calculate moving IPC
)(
    input  wire        clk,
    input  wire        rst_n,
    
    // Core event signals
    input  wire        inst_retired,
    input  wire        compensation_active,
    input  wire [31:0] aging_percentage, // From aging model accumulator
    
    // Status Outputs for Visualization Dashboard
    output reg  [31:0] total_retired,
    output reg  [31:0] current_ipc_scaled, // IPC * 1000 for integer display
    output reg  [31:0] comp_activations,
    output wire        throughput_stable
);

    reg [31:0] cycle_count;
    reg [31:0] window_retired;
    
    // State tracking to count distinct activation events, not just cycles active
    reg last_comp_state;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            total_retired <= 0;
            cycle_count <= 0;
            window_retired <= 0;
            current_ipc_scaled <= 1000; // Baseline assumption 1.0 IPC internally
            comp_activations <= 0;
            last_comp_state <= 0;
        end else begin
            // 1. Retirement Tracking
            if (inst_retired) begin
                total_retired <= total_retired + 1;
                window_retired <= window_retired + 1;
            end
            
            // 2. IPC Window Calculation
            cycle_count <= cycle_count + 1;
            if (cycle_count >= (1 << IPC_WINDOW_SHIFT)) begin
                // IPC * 1000 -> (retired / window) * 1000 = (retired * 1000) >> shift
                // Bitwise shift removes the massive combinational hardware divider
                current_ipc_scaled <= (window_retired * 1000) >> IPC_WINDOW_SHIFT;
                cycle_count <= 0;
                window_retired <= 0;
            end
            
            // 3. Compensation Activation Edge Detection
            last_comp_state <= compensation_active;
            if (compensation_active && !last_comp_state) begin
                comp_activations <= comp_activations + 1;
            end
        end
    end

    // Throughput stability flag (Validates constraints: NO stalling)
    // If scaled IPC drops below an expected threshold (e.g. 0.8 IPC -> 800), raise alarm
    assign throughput_stable = (current_ipc_scaled >= 32'd800);

endmodule

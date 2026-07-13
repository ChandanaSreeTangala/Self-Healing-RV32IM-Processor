`timescale 1ns / 1ps

// Aging Drift Estimator
// Processes raw timing warnings from the Path Delay Monitor
// to filter out noise/transients using a sliding window moving average.
module aging_drift_estimator #(
    parameter WINDOW_SIZE_LOG2 = 8 // Window of 256 cycles
)(
    input  wire        clk,
    input  wire        rst_n,
    
    // Warning bit stream from path monitor
    input  wire        timing_warning,
    
    // Filtered drift metric
    output reg  [31:0] estimated_drift,
    output wire        aging_critical_alarm
);

    // Sliding Window Accumulator (Moving Average Filter without full division)
    // We maintain a running sum of warnings over WINDOW_SIZE
    
    // Shift register to hold history 
    // (For large windows in FPGA, this will synthesize to SRL16/SRL32 or block RAM)
    reg [(1<<WINDOW_SIZE_LOG2)-1:0] history_buffer;
    
    reg [31:0] active_warnings_count;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            history_buffer <= 0;
            active_warnings_count <= 0;
            estimated_drift <= 0;
        end else begin
            // Shift history
            history_buffer <= {history_buffer[(1<<WINDOW_SIZE_LOG2)-2:0], timing_warning};
            
            // Add incoming 1, subtract retiring bit
            if (timing_warning && !history_buffer[(1<<WINDOW_SIZE_LOG2)-1]) begin
                active_warnings_count <= active_warnings_count + 1;
            end else if (!timing_warning && history_buffer[(1<<WINDOW_SIZE_LOG2)-1]) begin
                active_warnings_count <= active_warnings_count - 1;
            end
            
            // The estimated drift is proportional to how frequently we see violations
            estimated_drift <= active_warnings_count; 
        end
    end

    // Alarm triggers if the average rate of errors exceeds a threshold.
    // For example, if more than 25% of the window had timing warnings:
    assign aging_critical_alarm = (active_warnings_count > ((1<<WINDOW_SIZE_LOG2) >> 2));

endmodule

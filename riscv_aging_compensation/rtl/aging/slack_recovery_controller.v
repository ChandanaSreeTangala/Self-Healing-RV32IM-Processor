`timescale 1ns / 1ps

// Slack Recovery Controller
// Observes the estimated drift and makes compensation decisions.
// Determines which compensation paths to enable to restore timing margin without
// throttling the clock or stalling the pipeline.
module slack_recovery_controller (
    input  wire        clk,
    input  wire        rst_n,
    
    input  wire [31:0] estimated_drift,
    input  wire        aging_critical_alarm,
    
    // Compensation control output to datapath
    output reg  [1:0]  compensation_level
);

    // Compensation states
    localparam LEVEL0_NORMAL    = 2'b00; // No compensation
    localparam LEVEL1_ASSIST    = 2'b01; // Enable assist buffers/alternate logic paths
    localparam LEVEL2_MAX_DRIVE = 2'b10; // Maximum compensation (e.g., bypassing power-saving gates)
    localparam LEVEL3_FAULT     = 2'b11; // Dead (Irrecoverable aging)

    // Thresholds
    localparam THRESH_LEVEL1 = 32'd16; // Adjust based on estimator output scaling
    localparam THRESH_LEVEL2 = 32'd64;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            compensation_level <= LEVEL0_NORMAL;
        end else begin
            if (estimated_drift > THRESH_LEVEL2 || aging_critical_alarm) begin
                compensation_level <= LEVEL2_MAX_DRIVE;
            end else if (estimated_drift > THRESH_LEVEL1) begin
                compensation_level <= LEVEL1_ASSIST;
            end else begin
                // Simple hysteresis can be added here if needed to avoid bouncing
                compensation_level <= LEVEL0_NORMAL;
            end
        end
    end

endmodule

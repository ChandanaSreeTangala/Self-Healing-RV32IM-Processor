`timescale 1ns / 1ps

module guardband_controller (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        monitor_flag, // Warning from the canary
    output reg         swap_active   // Drives the multiplexer to use Assist ALU
);

    // Listens to the replica monitor
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            swap_active <= 1'b0;
        end else if (monitor_flag) begin
            // Instantly throw the switch to use the backup path permanently 
            // once aging crosses the critical threshold.
            swap_active <= 1'b1;
        end
    end

endmodule

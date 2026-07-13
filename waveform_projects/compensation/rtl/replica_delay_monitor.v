`timescale 1ns / 1ps

module replica_delay_monitor (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        aging_enable, // Mirrors the main data path stress
    output wire        monitor_flag  // HIGH = Timing boundary breached (about to crash)
);

    // In silicon, this is a parallel combinational path that is physically 5% longer
    // than the main ALU path.
    // For simulation waveforms, we explicitly model the warning flag triggering.
    
    // When aging simulates 10 years of use, the 5% longer path fails ~6 months BEFORE the main CPU.
    // Thus it throws a red flag instantly upon detection of heavy degradation.
    
    assign monitor_flag = aging_enable ? 1'b1 : 1'b0;

endmodule

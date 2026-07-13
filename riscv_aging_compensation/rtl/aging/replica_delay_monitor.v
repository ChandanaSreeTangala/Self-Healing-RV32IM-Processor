`timescale 1ns / 1ps

// Shadow Timing Path / Replica Delay Monitor
// Detects when the critical path margin is eroding due to aging.
module replica_delay_monitor #(
    parameter DATA_WIDTH = 32
)(
    input  wire                  clk,
    input  wire                  rst_n,
    
    // Path being monitored (from aging_model)
    input  wire [DATA_WIDTH-1:0] degraded_path_in,
    
    // Status Output
    output reg                   margin_warning,
    output reg  [DATA_WIDTH-1:0] main_data_out
);

    // Main standard register acting as the normal EX2 capture flop
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) main_data_out <= 0;
        else        main_data_out <= degraded_path_in;
    end

    // Guardband Delay Representation
    // We instantiate generic LUT buffers that Vivado is forced to keep.
    // This represents the minimum setup time margin we want to maintain.
    (* KEEP = "TRUE" *) wire [DATA_WIDTH-1:0] delayed_path;
    
    genvar i;
    generate
        for (i=0; i<DATA_WIDTH; i=i+1) begin : delay_cells
            (* KEEP = "TRUE" *) wire d1 = degraded_path_in[i];
            (* KEEP = "TRUE" *) wire d2 = d1;
            (* KEEP = "TRUE" *) wire d3 = d2;
            (* KEEP = "TRUE" *) wire d4 = d3;
            assign delayed_path[i] = d4;
        end
    endgenerate

    // Shadow Flop captures the data late.
    reg [DATA_WIDTH-1:0] shadow_out;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) shadow_out <= 0;
        else        shadow_out <= delayed_path;
    end

    // If main out != shadow out, the combined path delay + setup margin > 1 cycle.
    // This means we are dangerously close to a real setup time violation.
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) margin_warning <= 0;
        else        margin_warning <= (main_data_out != shadow_out);
    end

endmodule

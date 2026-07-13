`timescale 1ns / 1ps

// Path Delay Monitoring Unit
// Detects near-critical timing violations without corrupting the main pipeline.
// It uses shadow registers capturing data with a dedicated (delayed) clock
// or by evaluating setup time margins.
// In FPGA, we synthesize this by comparing the captured data of a normal FF 
// versus an FF that has combinational delay elements inserted right before its D-pin.
module path_delay_monitor #(
    parameter WIDTH = 32
)(
    input  wire             clk,
    input  wire             rst_n,
    
    // Signal traversing the critical path
    input  wire [WIDTH-1:0] critical_data_in,
    
    // Main Register Output (Standard pipeline flop)
    output reg  [WIDTH-1:0] main_data_out,
    
    // Warning signals sent to the Adaptive Controller
    output reg              timing_warning,
    output reg  [WIDTH-1:0] error_magnitude
);

    // 1. Main Pipeline Register
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            main_data_out <= 0;
        else
            main_data_out <= critical_data_in;
    end

    // 2. Delay element representing the worst-case setup time margin
    // In an ASIC, this is an actual buffer delay line.
    // In FPGA, we force synthesis to keep logic cells (LUTs configured as buffers).
    (* KEEP = "TRUE" *) wire [WIDTH-1:0] delayed_critical_data;
    
    // Simple 4-LUT delay chain (synthesizing to cascaded LUTs)
    genvar i;
    generate
        for (i = 0; i < WIDTH; i = i + 1) begin : delay_chain
            (* KEEP = "TRUE" *) wire d1 = critical_data_in[i];
            (* KEEP = "TRUE" *) wire d2 = d1;
            (* KEEP = "TRUE" *) wire d3 = d2;
            (* KEEP = "TRUE" *) wire d4 = d3;
            assign delayed_critical_data[i] = d4;
        end
    endgenerate

    // 3. Shadow Register
    // Captures the signal *after* the guardband delay.
    // If a transition happens close to the clock edge (within the guardband),
    // the delayed signal won't meet setup time here, capturing old data.
    reg [WIDTH-1:0] shadow_data_out;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n)
            shadow_data_out <= 0;
        else
            shadow_data_out <= delayed_critical_data;
    end

    // 4. Comparator
    // If main data and shadow data mismatch, it means the signal arrived during the guardband
    // (a near-critical timing violation).
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            timing_warning  <= 1'b0;
            error_magnitude <= 0;
        end else begin
            if (main_data_out != shadow_data_out) begin
                timing_warning  <= 1'b1;
                // Expose which bits failed as the magnitude of the error
                error_magnitude <= (main_data_out ^ shadow_data_out);
            end else begin
                timing_warning  <= 1'b0;
                error_magnitude <= 0;
            end
        end
    end

endmodule

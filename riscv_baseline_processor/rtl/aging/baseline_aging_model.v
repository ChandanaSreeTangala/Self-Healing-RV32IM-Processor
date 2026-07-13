`timescale 1ns / 1ps

// Baseline Aging Model
// Simulates what a normal processor does when timing fails: 
// It has to stall the pipeline (throttle) to allow the slow math to finish.
module baseline_aging_model (
    input  wire        clk,
    input  wire        rst_n,
    
    input  wire        sw_aging_en,
    
    input  wire [31:0] alu_in_a,
    input  wire [31:0] alu_in_b,
    
    output wire [31:0] delayed_alu_out,
    output wire        stall_req,  // Stalls the processor core!
    output reg  [31:0] aging_pct
);

    assign delayed_alu_out = alu_in_a + alu_in_b;

    // Simulate aging drift accumulation when switch is ON
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            aging_pct <= 0;
        end else begin
            if (sw_aging_en) begin
                if (aging_pct < 100)
                    aging_pct <= aging_pct + 1; // Artificially fast aging for demo
            end else begin
                if (aging_pct > 0)
                    aging_pct <= aging_pct - 1; // "Cooling down" if switch is off
            end
        end
    end

    // The Industry-Standard baseline reaction to aging/timing failure:
    // When the path delay becomes too slow (aging is severe), the system must insert wait-states (stalls).
    // This halves or strictly impacts the IPC!
    
    reg toggle;
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) toggle <= 0;
        else toggle <= ~toggle;
    end
    
    // If aging is > 50%, the ALU is too slow for 100MHz. We MUST insert a stall every other cycle 
    // to give it a 2-cycle path, immediately dropping IPC by 50%.
    assign stall_req = (aging_pct > 50) ? toggle : 1'b0;

endmodule

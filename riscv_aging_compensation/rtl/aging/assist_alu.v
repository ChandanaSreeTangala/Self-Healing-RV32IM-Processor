`timescale 1ns / 1ps

// Lightweight Parallel Assist ALU
// A functionally equivalent logical path isolated from the main critical path.
// When aging breaks the main path, this logic block is multiplexed in as a failover
// rather than dropping the clock frequency.
module assist_alu (
    input  wire [31:0] in_a,
    input  wire [31:0] in_b,
    output wire [31:0] result
);

    // Physically, this would be built with different drive strength cells or 
    // placed differently. Logically in RTL, it's just the operation.
    // The top-level will register its inputs cleanly preventing synthesis from
    // merging it perfectly with the main ALU path.
    assign result = in_a + in_b;

endmodule

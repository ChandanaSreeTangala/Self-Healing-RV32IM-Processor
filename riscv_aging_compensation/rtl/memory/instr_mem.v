`timescale 1ns / 1ps

// Private Instruction Memory per core (BRAM-based)
module instr_mem #(
    parameter MEM_DEPTH = 4096, // 16KB default
    parameter INIT_FILE = ""    // Optional hex init file
)(
    input  wire        clk,
    input  wire [31:0] addr,
    output reg  [31:0] rdata
);

    // Inferred Block RAM
    (* rom_style = "block" *) reg [31:0] mem [0:MEM_DEPTH-1];

    generate
        if (INIT_FILE != "") begin
            initial begin
                $readmemh(INIT_FILE, mem);
            end
        end else begin
            integer i;
            initial begin
                for (i = 0; i < MEM_DEPTH; i = i + 1) begin
                    mem[i] = 32'h00000013; // default to NOP
                end
                // Inject simple loop for testing
                mem[0] = 32'h00100093; // addi x1, x0, 1
                mem[1] = 32'h00108133; // add  x2, x1, x1
                mem[2] = 32'h002101b3; // add  x3, x2, x2
                mem[3] = 32'hff1ff06f; // j -16
            end
        end
    endgenerate

    // Synchronous read (1 cycle latency fits IF1->IF2 pipelining)
    always @(posedge clk) begin
        // Address is byte-aligned, shift by 2 to get word index
        rdata <= mem[addr[31:2] % MEM_DEPTH];
    end

endmodule

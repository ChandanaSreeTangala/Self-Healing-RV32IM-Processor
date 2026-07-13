`timescale 1ns / 1ps

module instr_mem (
    input  wire        clk,
    input  wire [31:0] addr,
    output reg  [31:0] instr
);
    // Simple 16-word ROM
    reg [31:0] mem [0:15];
    
    initial begin
        mem[0] = 32'h00A00093; // ADDI x1, x0, 10
        mem[1] = 32'h01400113; // ADDI x2, x0, 20
        mem[2] = 32'h002081B3; // ADD x3, x1, x2  (30)
        mem[3] = 32'h00310233; // ADD x4, x2, x3  (50)
        mem[4] = 32'h004202B3; // ADD x5, x4, x4  (100)
        mem[5] = 32'h00000013; // NOP
        mem[6] = 32'h00000013; // NOP
        // Fill rest with NOPs
        for (integer i = 7; i < 16; i = i + 1) mem[i] = 32'h00000013;
    end

    always @(posedge clk) begin
        instr <= mem[addr[5:2]];
    end
endmodule

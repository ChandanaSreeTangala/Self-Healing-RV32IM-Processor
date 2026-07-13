`timescale 1ns / 1ps

// Hardware Multiplier designed to infer Xilinx DSP48E1 slices
// Pipelined to match the EX1 -> EX2 multi-cycle requirement
module multiplier_dsp (
    input  wire        clk,
    input  wire        rst_n,
    
    input  wire [31:0] op_a,
    input  wire [31:0] op_b,
    input  wire        is_signed_a,
    input  wire        is_signed_b,
    input  wire        start,
    
    output reg  [63:0] product,
    output reg         done
);

    // Xilinx synthesis infers DSPs from signed multiplication
    // Pad operands to 33 bits to handle unsigned multiplication natively
    wire signed [32:0] a_ext = {is_signed_a & op_a[31], op_a};
    wire signed [32:0] b_ext = {is_signed_b & op_b[31], op_b};

    // Stage 1 Registers (EX1)
    reg signed [32:0] a_reg;
    reg signed [32:0] b_reg;
    reg               start_reg1;

    // Stage 2 Registers (EX2)
    reg signed [65:0] prod_reg;
    reg               start_reg2;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            a_reg <= 0;
            b_reg <= 0;
            start_reg1 <= 0;
            
            prod_reg <= 0;
            start_reg2 <= 0;
            
            product <= 0;
            done <= 0;
        end else begin
            // Stage 1: Register Inputs
            if (start) begin
                a_reg <= a_ext;
                b_reg <= b_ext;
            end
            start_reg1 <= start;
            
            // Stage 2: Perform multiply (infers DSP)
            prod_reg <= a_reg * b_reg;
            start_reg2 <= start_reg1;
            
            // Stage 3: Output register (can align with MEM stage or end of EX2)
            product <= prod_reg[63:0];
            done <= start_reg2;
        end
    end

endmodule

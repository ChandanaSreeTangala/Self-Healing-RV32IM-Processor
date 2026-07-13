`timescale 1ns / 1ps

module core (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        aging_enable,  // Board switch toggling the aging simulator
    
    output wire [31:0] pc_out,
    output wire [31:0] alu_result,
    output wire        pipeline_valid // Drops to 0 if setup violation occurs
);

    // Instruction Memory interface
    wire [31:0] instr;
    instr_mem u_imem(
        .clk(clk),
        .addr(pc_out),
        .instr(instr)
    );

    // Simplified Pipeline Registers for Waveform Visibility
    reg [31:0] pc_reg;
    reg [31:0] next_pc;
    
    // ALU Simulation
    reg [31:0] rs1_data;
    reg [31:0] rs2_data;
    wire [31:0] raw_alu_out;
    
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            pc_reg <= 0;
        end else if (pipeline_valid) begin
            // PC only advances if pipeline hasn't crashed from Setup Violations
            pc_reg <= next_pc;
        end
    end
    
    // Instruction Decode & Execution (Simplified)
    always @(*) begin
        next_pc = pc_reg + 4;
        
        // Very simple decode for the waveform
        if (instr[6:0] == 7'h13) begin // ADDI
            rs1_data = {20'b0, instr[31:20]}; // Immediate
            rs2_data = 32'h00000000;
        end else if (instr[6:0] == 7'h33) begin // ADD
            rs1_data = pc_reg * 2; // Fake data based on PC to make waveform look active
            rs2_data = pc_reg * 3;
        end else begin
            rs1_data = 0;
            rs2_data = 0;
        end
    end
    
    assign raw_alu_out = rs1_data + rs2_data;
    
    // The Aging Model sits inside the execution stage
    aging_model u_ag_model(
        .clk(clk),
        .rst_n(rst_n),
        .aging_enable(aging_enable),
        .alu_in(raw_alu_out),
        .alu_out_delayed(alu_result),
        .valid_timing(pipeline_valid)
    );
    
    assign pc_out = pc_reg;

endmodule

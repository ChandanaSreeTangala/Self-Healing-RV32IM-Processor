`timescale 1ns / 1ps

// 7-Stage RV32IM Core
// Pipeline Stages: IF1, IF2, ID, EX1, EX2, MEM, WB
// Adapted for targeted EX1->EX2 aging injection.
module core #(
    parameter CORE_ID = 0
)(
    input  wire        clk,
    input  wire        rst_n,
    
    // Instruction Memory Interface (IF1 -> IF2)
    output wire [31:0] imem_addr,
    input  wire [31:0] imem_rdata, // Arrives in IF2
    
    // Data Memory Interface (MEM)
    output wire [31:0] dmem_addr,
    output wire [31:0] dmem_wdata,
    input  wire [31:0] dmem_rdata,
    output wire        dmem_we,
    output wire [3:0]  dmem_be,
    output wire        dmem_req,
    input  wire        dmem_ack,
    
    // Aging & Compensation Integration
    output wire [31:0] critical_alu_in_a,
    output wire [31:0] critical_alu_in_b,
    input  wire [31:0] compensated_alu_out, // Feedback from the guardband controller
    output wire        ex1_valid_flag,
    
    // Monitors
    output wire        inst_retired
);

    // ------------------------------------
    // IF1 Stage (Address Generation)
    // ------------------------------------
    reg [31:0] pc_reg;
    assign imem_addr = pc_reg;
    
    wire [31:0] pc_next = pc_reg + 4; // Assuming no branches for this baseline structural focus
    
    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) pc_reg <= 32'h0;
        else        pc_reg <= pc_next; // Natively updating every cycle
    end
    
    // ------------------------------------
    // IF2 Stage (Memory Response)
    // ------------------------------------
    reg [31:0] if2_pc;
    reg        if2_valid;
    
    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            if2_pc <= 0;
            if2_valid <= 0;
        end else begin
            if2_pc <= pc_reg;
            if2_valid <= 1'b1;
        end
    end
    
    wire [31:0] if2_inst = imem_rdata; // Assumes 1 cycle read latency (BRAM)

    // ------------------------------------
    // ID Stage (Decode & Register Read)
    // ------------------------------------
    reg [31:0] id_pc;
    reg [31:0] id_inst;
    reg        id_valid;
    
    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            id_pc <= 0; id_inst <= 32'h00000013; id_valid <= 0; 
        end else begin
            id_pc <= if2_pc; id_inst <= if2_inst; id_valid <= if2_valid;
        end
    end

    wire [4:0] rs1 = id_inst[19:15];
    wire [4:0] rs2 = id_inst[24:20];
    wire [4:0] rd  = id_inst[11:7];
    wire [6:0] opcode = id_inst[6:0];
    
    wire is_r_type = (opcode == 7'h33);
    wire is_i_type = (opcode == 7'h13); 
    wire is_load   = (opcode == 7'h03);
    wire is_store  = (opcode == 7'h23);
    
    reg [31:0] regfile [0:31];
    integer i;

    wire [31:0] id_rs1_val = (rs1 == 0) ? 0 : regfile[rs1];
    wire [31:0] id_rs2_val = (rs2 == 0) ? 0 : regfile[rs2];
    
    // Immediate Generation
    reg [31:0] id_imm;
    always @(*) begin
        if (is_store) id_imm = {{20{id_inst[31]}}, id_inst[31:25], id_inst[11:7]};
        else          id_imm = {{20{id_inst[31]}}, id_inst[31:20]}; // R/I/Load
    end

    // ------------------------------------
    // EX1 Stage (ALU Start & Aging Injection Point)
    // ------------------------------------
    reg [31:0] ex1_pc;
    reg [31:0] ex1_rs1_val;
    reg [31:0] ex1_rs2_val;
    reg [31:0] ex1_imm;
    reg [4:0]  ex1_rd;
    reg        ex1_is_r_type, ex1_is_i_type, ex1_is_load, ex1_is_store;
    reg        ex1_valid;
    
    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            ex1_pc <= 0; ex1_rs1_val <= 0; ex1_rs2_val <= 0; ex1_imm <= 0;
            ex1_rd <= 0; ex1_is_r_type <= 0; ex1_is_i_type <= 0; ex1_is_load <= 0;
            ex1_is_store <= 0; ex1_valid <= 0;
        end else begin
            ex1_pc <= id_pc; ex1_rs1_val <= id_rs1_val; ex1_rs2_val <= id_rs2_val;
            ex1_imm <= id_imm; ex1_rd <= rd;
            ex1_is_r_type <= is_r_type; ex1_is_i_type <= is_i_type;
            ex1_is_load <= is_load; ex1_is_store <= is_store;
            ex1_valid <= id_valid;
        end
    end

    // The raw ALU logic happens here physically, but we route it OUT 
    // to the top-level aging wrapper so we can inject simulated delay into the combinational result
    // before it gets registered into EX2.
    assign critical_alu_in_a = ex1_rs1_val;
    assign critical_alu_in_b = ex1_is_r_type ? ex1_rs2_val : ex1_imm;
    assign ex1_valid_flag    = ex1_valid;
    
    // ------------------------------------
    // EX2 Stage (Result Capture)
    // ------------------------------------
    reg [31:0] ex2_pc;
    reg [31:0] ex2_alu_res;
    reg [31:0] ex2_rs2_val;
    reg [4:0]  ex2_rd;
    reg        ex2_is_load, ex2_is_store, ex2_reg_we;
    reg        ex2_valid;

    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            ex2_pc <= 0; ex2_alu_res <= 0; ex2_rs2_val <= 0; ex2_rd <= 0;
            ex2_is_load <= 0; ex2_is_store <= 0; ex2_reg_we <= 0; ex2_valid <= 0;
        end else begin
            ex2_pc <= ex1_pc;
            // Capture the response returned from the external aging/compensation network
            ex2_alu_res <= compensated_alu_out; 
            ex2_rs2_val <= ex1_rs2_val;
            ex2_rd <= ex1_rd;
            ex2_is_load <= ex1_is_load;
            ex2_is_store <= ex1_is_store;
            ex2_reg_we <= (ex1_is_r_type || ex1_is_i_type || ex1_is_load);
            ex2_valid <= ex1_valid;
        end
    end

    // ------------------------------------
    // MEM Stage (Data Cache Access)
    // ------------------------------------
    assign dmem_addr  = ex2_alu_res;
    assign dmem_wdata = ex2_rs2_val;
    assign dmem_we    = ex2_is_store;
    assign dmem_req   = (ex2_is_load || ex2_is_store) && ex2_valid;
    assign dmem_be    = 4'b1111;

    reg [31:0] mem_pc, mem_alu_res;
    reg [4:0]  mem_rd;
    reg        mem_is_load, mem_reg_we, mem_valid;
    
    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            mem_pc <= 0; mem_alu_res <= 0; mem_rd <= 0; 
            mem_is_load <= 0; mem_reg_we <= 0; mem_valid <= 0;
        end else begin
            // Assuming no stalls for memory (Round Robin Ack happens 1 cycle later naturally)
            mem_pc <= ex2_pc;
            mem_alu_res <= ex2_alu_res;
            mem_rd <= ex2_rd;
            mem_is_load <= ex2_is_load;
            mem_reg_we <= ex2_reg_we;
            mem_valid <= ex2_valid;
        end
    end

    // ------------------------------------
    // WB Stage (Register Write)
    // ------------------------------------
    reg [31:0] wb_pc, wb_res;
    reg [4:0]  wb_rd;
    reg        wb_reg_we, wb_valid;

    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            wb_pc <= 0; wb_res <= 0; wb_rd <= 0; wb_reg_we <= 0; wb_valid <= 0;
        end else begin
            wb_pc <= mem_pc;
            wb_res <= mem_is_load ? dmem_rdata : mem_alu_res;
            wb_rd <= mem_rd;
            wb_reg_we <= mem_reg_we;
            wb_valid <= mem_valid;
        end
    end
    
    always @(posedge clk) begin
        if (wb_valid && wb_reg_we && (wb_rd != 0)) begin
            regfile[wb_rd] <= wb_res;
        end
    end

    assign inst_retired = wb_valid;

endmodule

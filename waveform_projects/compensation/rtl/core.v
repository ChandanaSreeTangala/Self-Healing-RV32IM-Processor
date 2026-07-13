`timescale 1ns / 1ps

module core (
    input  wire        clk,
    input  wire        rst_n,
    input  wire        aging_enable,  // Board switch toggling the aging simulator
    
    output wire [31:0] pc_out,
    output wire [31:0] final_alu_result,
    output wire        pipeline_valid, // Will stay 1 because of healing
    output wire        monitor_flag,
    output wire        guardband_swap
);

    // Instruction Memory interface
    wire [31:0] instr;
    instr_mem u_imem(
        .clk(clk),
        .addr(pc_out),
        .instr(instr)
    );

    reg [31:0] pc_reg;
    reg [31:0] next_pc;
    
    reg [31:0] rs1_data;
    reg [31:0] rs2_data;
    wire [31:0] raw_alu_out;
    
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            pc_reg <= 0;
        end else if (pipeline_valid) begin
            pc_reg <= next_pc;
        end
    end
    
    // Simplistic decode
    always @(*) begin
        next_pc = pc_reg + 4;
        
        if (instr[6:0] == 7'h13) begin
            rs1_data = {20'b0, instr[31:20]};
            rs2_data = 32'h00000000;
        end else if (instr[6:0] == 7'h33) begin
            rs1_data = pc_reg * 2; 
            rs2_data = pc_reg * 3;
        end else begin
            rs1_data = 0;
            rs2_data = 0;
        end
    end
    
    assign raw_alu_out = rs1_data + rs2_data;
    
    // --- HEALING ARCHITECTURE BEGIN --- //
    
    wire [31:0] degraded_alu_out;
    wire        main_valid_timing;
    
    // 1. Main Path (Suffers from Aging)
    aging_model u_main_path(
        .clk(clk),
        .rst_n(rst_n),
        .aging_enable(aging_enable),
        .alu_in(raw_alu_out),
        .alu_out_delayed(degraded_alu_out),
        .valid_timing(main_valid_timing)
    );
    
    // 2. The Canary Monitor (5% faster to fail)
    replica_delay_monitor u_canary(
        .clk(clk),
        .rst_n(rst_n),
        .aging_enable(aging_enable),
        .monitor_flag(monitor_flag)
    );
    
    // 3. The Guardband Controller (Listens to Canary)
    guardband_controller u_gbc(
        .clk(clk),
        .rst_n(rst_n),
        .monitor_flag(monitor_flag),
        .swap_active(guardband_swap)
    );
    
    // 4. The Assist ALU Backup Path
    wire [31:0] assist_alu_out;
    assist_alu u_assist(
        .alu_in(raw_alu_out),
        .assist_out(assist_alu_out)
    );
    
    // 5. The Hardware Multiplexer
    // If the controller swaps, we ignore the main path and steal the valid backup data
    assign final_alu_result = guardband_swap ? assist_alu_out : degraded_alu_out;
    
    // The pipeline validity is preserved if we swapped to the backup path!
    assign pipeline_valid   = guardband_swap ? 1'b1 : main_valid_timing;
    
    assign pc_out = pc_reg;

endmodule

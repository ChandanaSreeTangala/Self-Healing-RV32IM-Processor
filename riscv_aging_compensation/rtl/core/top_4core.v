`timescale 1ns / 1ps

module top_4core (
    input  wire        clk,
    input  wire        rst_n,
    
    // Performance monitors
    output wire [3:0]  inst_retired
);

    // Core 0 Inteface
    wire [31:0] c0_imem_addr;   wire [31:0] c0_imem_rdata;  wire c0_imem_req;  wire c0_imem_ack;
    wire [31:0] c0_dmem_addr;   wire [31:0] c0_dmem_wdata;  wire [31:0] c0_dmem_rdata;
    wire        c0_dmem_we;     wire [3:0]  c0_dmem_be;     wire c0_dmem_req;  wire c0_dmem_ack;

    // Core 1 Inteface
    wire [31:0] c1_imem_addr;   wire [31:0] c1_imem_rdata;  wire c1_imem_req;  wire c1_imem_ack;
    wire [31:0] c1_dmem_addr;   wire [31:0] c1_dmem_wdata;  wire [31:0] c1_dmem_rdata;
    wire        c1_dmem_we;     wire [3:0]  c1_dmem_be;     wire c1_dmem_req;  wire c1_dmem_ack;

    // Core 2 Inteface
    wire [31:0] c2_imem_addr;   wire [31:0] c2_imem_rdata;  wire c2_imem_req;  wire c2_imem_ack;
    wire [31:0] c2_dmem_addr;   wire [31:0] c2_dmem_wdata;  wire [31:0] c2_dmem_rdata;
    wire        c2_dmem_we;     wire [3:0]  c2_dmem_be;     wire c2_dmem_req;  wire c2_dmem_ack;

    // Core 3 Inteface
    wire [31:0] c3_imem_addr;   wire [31:0] c3_imem_rdata;  wire c3_imem_req;  wire c3_imem_ack;
    wire [31:0] c3_dmem_addr;   wire [31:0] c3_dmem_wdata;  wire [31:0] c3_dmem_rdata;
    wire        c3_dmem_we;     wire [3:0]  c3_dmem_be;     wire c3_dmem_req;  wire c3_dmem_ack;

    // Core 0 Instantiation
    core #(.CORE_ID(0)) core0 (
        .clk(clk), .rst_n(rst_n),
        .imem_addr(c0_imem_addr), .imem_rdata(c0_imem_rdata), .imem_req(c0_imem_req), .imem_ack(c0_imem_ack),
        .dmem_addr(c0_dmem_addr), .dmem_wdata(c0_dmem_wdata), .dmem_rdata(c0_dmem_rdata),
        .dmem_we(c0_dmem_we), .dmem_be(c0_dmem_be), .dmem_req(c0_dmem_req), .dmem_ack(c0_dmem_ack),
        .inst_retired(inst_retired[0])
    );

    // Core 1 Instantiation
    core #(.CORE_ID(1)) core1 (
        .clk(clk), .rst_n(rst_n),
        .imem_addr(c1_imem_addr), .imem_rdata(c1_imem_rdata), .imem_req(c1_imem_req), .imem_ack(c1_imem_ack),
        .dmem_addr(c1_dmem_addr), .dmem_wdata(c1_dmem_wdata), .dmem_rdata(c1_dmem_rdata),
        .dmem_we(c1_dmem_we), .dmem_be(c1_dmem_be), .dmem_req(c1_dmem_req), .dmem_ack(c1_dmem_ack),
        .inst_retired(inst_retired[1])
    );

    // Core 2 Instantiation
    core #(.CORE_ID(2)) core2 (
        .clk(clk), .rst_n(rst_n),
        .imem_addr(c2_imem_addr), .imem_rdata(c2_imem_rdata), .imem_req(c2_imem_req), .imem_ack(c2_imem_ack),
        .dmem_addr(c2_dmem_addr), .dmem_wdata(c2_dmem_wdata), .dmem_rdata(c2_dmem_rdata),
        .dmem_we(c2_dmem_we), .dmem_be(c2_dmem_be), .dmem_req(c2_dmem_req), .dmem_ack(c2_dmem_ack),
        .inst_retired(inst_retired[2])
    );

    // Core 3 Instantiation
    core #(.CORE_ID(3)) core3 (
        .clk(clk), .rst_n(rst_n),
        .imem_addr(c3_imem_addr), .imem_rdata(c3_imem_rdata), .imem_req(c3_imem_req), .imem_ack(c3_imem_ack),
        .dmem_addr(c3_dmem_addr), .dmem_wdata(c3_dmem_wdata), .dmem_rdata(c3_dmem_rdata),
        .dmem_we(c3_dmem_we), .dmem_be(c3_dmem_be), .dmem_req(c3_dmem_req), .dmem_ack(c3_dmem_ack),
        .inst_retired(inst_retired[3])
    );

    // L2 Shared Cache / Memory Interface
    l2_cache_interface l2_inst (
        .clk(clk), .rst_n(rst_n),
        .c0_imem_addr(c0_imem_addr), .c0_imem_rdata(c0_imem_rdata), .c0_imem_req(c0_imem_req), .c0_imem_ack(c0_imem_ack),
        .c0_dmem_addr(c0_dmem_addr), .c0_dmem_wdata(c0_dmem_wdata), .c0_dmem_rdata(c0_dmem_rdata), .c0_dmem_we(c0_dmem_we), .c0_dmem_be(c0_dmem_be), .c0_dmem_req(c0_dmem_req), .c0_dmem_ack(c0_dmem_ack),
        
        .c1_imem_addr(c1_imem_addr), .c1_imem_rdata(c1_imem_rdata), .c1_imem_req(c1_imem_req), .c1_imem_ack(c1_imem_ack),
        .c1_dmem_addr(c1_dmem_addr), .c1_dmem_wdata(c1_dmem_wdata), .c1_dmem_rdata(c1_dmem_rdata), .c1_dmem_we(c1_dmem_we), .c1_dmem_be(c1_dmem_be), .c1_dmem_req(c1_dmem_req), .c1_dmem_ack(c1_dmem_ack),
        
        .c2_imem_addr(c2_imem_addr), .c2_imem_rdata(c2_imem_rdata), .c2_imem_req(c2_imem_req), .c2_imem_ack(c2_imem_ack),
        .c2_dmem_addr(c2_dmem_addr), .c2_dmem_wdata(c2_dmem_wdata), .c2_dmem_rdata(c2_dmem_rdata), .c2_dmem_we(c2_dmem_we), .c2_dmem_be(c2_dmem_be), .c2_dmem_req(c2_dmem_req), .c2_dmem_ack(c2_dmem_ack),
        
        .c3_imem_addr(c3_imem_addr), .c3_imem_rdata(c3_imem_rdata), .c3_imem_req(c3_imem_req), .c3_imem_ack(c3_imem_ack),
        .c3_dmem_addr(c3_dmem_addr), .c3_dmem_wdata(c3_dmem_wdata), .c3_dmem_rdata(c3_dmem_rdata), .c3_dmem_we(c3_dmem_we), .c3_dmem_be(c3_dmem_be), .c3_dmem_req(c3_dmem_req), .c3_dmem_ack(c3_dmem_ack)
    );

endmodule

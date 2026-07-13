`timescale 1ns / 1ps

// Simple shared L2 interface acting as an arbiter and memory model.
module l2_cache_interface #(
    parameter MEM_SIZE = 16384 // 16KB default
)(
    input  wire        clk,
    input  wire        rst_n,

    // Core 0 Interface
    input  wire [31:0] c0_imem_addr,
    output reg  [31:0] c0_imem_rdata,
    input  wire        c0_imem_req,
    output reg         c0_imem_ack,

    input  wire [31:0] c0_dmem_addr,
    input  wire [31:0] c0_dmem_wdata,
    output reg  [31:0] c0_dmem_rdata,
    input  wire        c0_dmem_we,
    input  wire [3:0]  c0_dmem_be,
    input  wire        c0_dmem_req,
    output reg         c0_dmem_ack,

    // Core 1 Interface
    input  wire [31:0] c1_imem_addr,
    output reg  [31:0] c1_imem_rdata,
    input  wire        c1_imem_req,
    output reg         c1_imem_ack,

    input  wire [31:0] c1_dmem_addr,
    input  wire [31:0] c1_dmem_wdata,
    output reg  [31:0] c1_dmem_rdata,
    input  wire        c1_dmem_we,
    input  wire [3:0]  c1_dmem_be,
    input  wire        c1_dmem_req,
    output reg         c1_dmem_ack,

    // Core 2 Interface
    input  wire [31:0] c2_imem_addr,
    output reg  [31:0] c2_imem_rdata,
    input  wire        c2_imem_req,
    output reg         c2_imem_ack,

    input  wire [31:0] c2_dmem_addr,
    input  wire [31:0] c2_dmem_wdata,
    output reg  [31:0] c2_dmem_rdata,
    input  wire        c2_dmem_we,
    input  wire [3:0]  c2_dmem_be,
    input  wire        c2_dmem_req,
    output reg         c2_dmem_ack,

    // Core 3 Interface
    input  wire [31:0] c3_imem_addr,
    output reg  [31:0] c3_imem_rdata,
    input  wire        c3_imem_req,
    output reg         c3_imem_ack,

    input  wire [31:0] c3_dmem_addr,
    input  wire [31:0] c3_dmem_wdata,
    output reg  [31:0] c3_dmem_rdata,
    input  wire        c3_dmem_we,
    input  wire [3:0]  c3_dmem_be,
    input  wire        c3_dmem_req,
    output reg         c3_dmem_ack

    // Note: In a real FPGA, this connects to an actual Memory Controller (like MIG).
    // Here we implement an internal BRAM block for simplicity and synthesizability.
);

    // Simplified Memory Array
    reg [31:0] mem_array [0:(MEM_SIZE/4)-1];

    always @(posedge clk) begin
        // Reset acks
        c0_imem_ack <= 1'b0; c0_dmem_ack <= 1'b0;
        c1_imem_ack <= 1'b0; c1_dmem_ack <= 1'b0;
        c2_imem_ack <= 1'b0; c2_dmem_ack <= 1'b0;
        c3_imem_ack <= 1'b0; c3_dmem_ack <= 1'b0;

        if (rst_n) begin
            // Simplified Round-Robin / Priority Arbitration (Zero-Wait for simplicity in this model)
            // Core 0
            if (c0_imem_req) begin
                c0_imem_rdata <= mem_array[c0_imem_addr[15:2]];
                c0_imem_ack   <= 1'b1;
            end
            if (c0_dmem_req) begin
                if (c0_dmem_we) mem_array[c0_dmem_addr[15:2]] <= c0_dmem_wdata; // ignoring byte-enable for basic sim
                c0_dmem_rdata <= mem_array[c0_dmem_addr[15:2]];
                c0_dmem_ack   <= 1'b1;
            end

            // Core 1
            if (c1_imem_req) begin
                c1_imem_rdata <= mem_array[c1_imem_addr[15:2]];
                c1_imem_ack   <= 1'b1;
            end
            if (c1_dmem_req) begin
                if (c1_dmem_we) mem_array[c1_dmem_addr[15:2]] <= c1_dmem_wdata;
                c1_dmem_rdata <= mem_array[c1_dmem_addr[15:2]];
                c1_dmem_ack   <= 1'b1;
            end

            // Core 2
            if (c2_imem_req) begin
                c2_imem_rdata <= mem_array[c2_imem_addr[15:2]];
                c2_imem_ack   <= 1'b1;
            end
            if (c2_dmem_req) begin
                if (c2_dmem_we) mem_array[c2_dmem_addr[15:2]] <= c2_dmem_wdata;
                c2_dmem_rdata <= mem_array[c2_dmem_addr[15:2]];
                c2_dmem_ack   <= 1'b1;
            end

            // Core 3
            if (c3_imem_req) begin
                c3_imem_rdata <= mem_array[c3_imem_addr[15:2]];
                c3_imem_ack   <= 1'b1;
            end
            if (c3_dmem_req) begin
                if (c3_dmem_we) mem_array[c3_dmem_addr[15:2]] <= c3_dmem_wdata;
                c3_dmem_rdata <= mem_array[c3_dmem_addr[15:2]];
                c3_dmem_ack   <= 1'b1;
            end
        end
    end

endmodule

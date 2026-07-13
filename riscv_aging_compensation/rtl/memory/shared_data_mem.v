`timescale 1ns / 1ps

// Shared Data Memory Controller (BRAM-based)
// Features strict Round-Robin arbitration between 4 cores
module shared_data_mem #(
    parameter MEM_DEPTH = 8192 // 32KB default
)(
    input  wire        clk,
    input  wire        rst_n,

    // Core 0 Interface
    input  wire [31:0] c0_addr,
    input  wire [31:0] c0_wdata,
    input  wire [3:0]  c0_be,
    input  wire        c0_we,
    input  wire        c0_req,
    output reg  [31:0] c0_rdata,
    output reg         c0_ack,

    // Core 1 Interface
    input  wire [31:0] c1_addr,
    input  wire [31:0] c1_wdata,
    input  wire [3:0]  c1_be,
    input  wire        c1_we,
    input  wire        c1_req,
    output reg  [31:0] c1_rdata,
    output reg         c1_ack,

    // Core 2 Interface
    input  wire [31:0] c2_addr,
    input  wire [31:0] c2_wdata,
    input  wire [3:0]  c2_be,
    input  wire        c2_we,
    input  wire        c2_req,
    output reg  [31:0] c2_rdata,
    output reg         c2_ack,

    // Core 3 Interface
    input  wire [31:0] c3_addr,
    input  wire [31:0] c3_wdata,
    input  wire [3:0]  c3_be,
    input  wire        c3_we,
    input  wire        c3_req,
    output reg  [31:0] c3_rdata,
    output reg         c3_ack
);

    // Corrected BRAM Inference Block
    // Memory uses a standard 1-port synchronous approach. 
    (* ram_style = "block" *) reg [31:0] mem [0:MEM_DEPTH-1];
    
    reg        mem_en;
    reg        mem_we;
    reg [3:0]  mem_be;
    reg [31:0] mem_addr;
    reg [31:0] mem_wdata;
    reg [31:0] mem_rdata_out;

    // Use only necessary bits for addressing (assuming MEM_DEPTH is a power of 2, 8192 = 13 bits)
    wire [12:0] mem_idx = mem_addr[14:2];

    always @(posedge clk) begin
        if (mem_en) begin
            if (mem_we) begin
                if (mem_be[0]) mem[mem_idx][7:0]   <= mem_wdata[7:0];
                if (mem_be[1]) mem[mem_idx][15:8]  <= mem_wdata[15:8];
                if (mem_be[2]) mem[mem_idx][23:16] <= mem_wdata[23:16];
                if (mem_be[3]) mem[mem_idx][31:24] <= mem_wdata[31:24];
            end
            mem_rdata_out <= mem[mem_idx];
        end
    end

    // Simple Round-Robin Arbiter State
    reg [1:0] turn;
    reg [3:0] ack_pending;

    always @(posedge clk) begin // Synchronous reset applied for optimal BRAM mapping
        if (!rst_n) begin
            turn <= 2'b00;
            ack_pending <= 4'b0;
            c0_ack <= 0; c1_ack <= 0; c2_ack <= 0; c3_ack <= 0;
            c0_rdata <= 0; c1_rdata <= 0; c2_rdata <= 0; c3_rdata <= 0;
            
            mem_en <= 0; mem_we <= 0; mem_be <= 0; mem_addr <= 0; mem_wdata <= 0;
        end else begin
            // Deliver Acks and Read Data from memory output (Pipelines the BRAM read correctly)
            c0_ack <= ack_pending[0];
            if (ack_pending[0]) c0_rdata <= mem_rdata_out;
            
            c1_ack <= ack_pending[1];
            if (ack_pending[1]) c1_rdata <= mem_rdata_out;
            
            c2_ack <= ack_pending[2];
            if (ack_pending[2]) c2_rdata <= mem_rdata_out;
            
            c3_ack <= ack_pending[3];
            if (ack_pending[3]) c3_rdata <= mem_rdata_out;
            
            ack_pending <= 4'b0;
            mem_en <= 1'b0; // Default off

            // Multiplex into the BRAM port based on turn
            case (turn)
                2'b00: begin
                    if (c0_req) begin
                        mem_en <= 1'b1;
                        mem_we <= c0_we;
                        mem_be <= c0_be;
                        mem_addr <= c0_addr;
                        mem_wdata <= c0_wdata;
                        ack_pending[0] <= 1'b1;
                    end
                    turn <= 2'b01;
                end
                2'b01: begin
                    if (c1_req) begin
                        mem_en <= 1'b1;
                        mem_we <= c1_we;
                        mem_be <= c1_be;
                        mem_addr <= c1_addr;
                        mem_wdata <= c1_wdata;
                        ack_pending[1] <= 1'b1;
                    end
                    turn <= 2'b10;
                end
                2'b10: begin
                    if (c2_req) begin
                        mem_en <= 1'b1;
                        mem_we <= c2_we;
                        mem_be <= c2_be;
                        mem_addr <= c2_addr;
                        mem_wdata <= c2_wdata;
                        ack_pending[2] <= 1'b1;
                    end
                    turn <= 2'b11;
                end
                2'b11: begin
                    if (c3_req) begin
                        mem_en <= 1'b1;
                        mem_we <= c3_we;
                        mem_be <= c3_be;
                        mem_addr <= c3_addr;
                        mem_wdata <= c3_wdata;
                        ack_pending[3] <= 1'b1;
                    end
                    turn <= 2'b00;
                end
            endcase
        end
    end

endmodule

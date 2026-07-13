`timescale 1ns / 1ps

// Simple UART Transmitter for logging metrics
// Fixed at 115200 baud for 100MHz clock (100000000 / 115200 = 868)
module uart_tx (
    input  wire       clk,
    input  wire       rst_n,
    
    input  wire [7:0] tx_data,
    input  wire       tx_start,
    output reg        tx_busy,
    output reg        tx_out
);

    localparam CLKS_PER_BIT = 868;

    reg [3:0]  state;
    reg [15:0] clk_count;
    reg [2:0]  bit_index;
    reg [7:0]  tx_data_reg;

    localparam S_IDLE  = 4'd0;
    localparam S_START = 4'd1;
    localparam S_DATA  = 4'd2;
    localparam S_STOP  = 4'd3;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            state <= S_IDLE;
            tx_out <= 1'b1; // Idle high
            tx_busy <= 1'b0;
            clk_count <= 0;
            bit_index <= 0;
            tx_data_reg <= 0;
        end else begin
            case (state)
                S_IDLE: begin
                    tx_out <= 1'b1;
                    tx_busy <= 1'b0;
                    clk_count <= 0;
                    bit_index <= 0;
                    if (tx_start) begin
                        tx_busy <= 1'b1;
                        tx_data_reg <= tx_data;
                        state <= S_START;
                    end
                end
                
                S_START: begin
                    tx_out <= 1'b0;
                    if (clk_count < CLKS_PER_BIT - 1) begin
                        clk_count <= clk_count + 1;
                    end else begin
                        clk_count <= 0;
                        state <= S_DATA;
                    end
                end
                
                S_DATA: begin
                    tx_out <= tx_data_reg[bit_index];
                    if (clk_count < CLKS_PER_BIT - 1) begin
                        clk_count <= clk_count + 1;
                    end else begin
                        clk_count <= 0;
                        if (bit_index < 7) begin
                            bit_index <= bit_index + 1;
                        end else begin
                            state <= S_STOP;
                        end
                    end
                end
                
                S_STOP: begin
                    tx_out <= 1'b1;
                    if (clk_count < CLKS_PER_BIT - 1) begin
                        clk_count <= clk_count + 1;
                    end else begin
                        clk_count <= 0;
                        state <= S_IDLE;
                    end
                end
                
                default: state <= S_IDLE;
            endcase
        end
    end

endmodule

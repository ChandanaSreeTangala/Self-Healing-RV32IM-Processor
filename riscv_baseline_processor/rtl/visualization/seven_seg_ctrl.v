`timescale 1ns / 1ps

// Artix-7 8-Digit 7-Segment Display Controller
// Multiplexes 8 digits using a refresh timer.
module seven_seg_ctrl (
    input  wire        clk,
    input  wire        rst_n,
    
    // 32-bit data input (8 Hex digits)
    // For this context, we display average system aging percentage and total faults
    input  wire [31:0] display_data,
    
    // Output to Artix-7 pins (Anodes active low, Cathodes active low)
    output reg  [7:0]  anode,
    output reg  [7:0]  cathode // {DP, g, f, e, d, c, b, a}
);

    // Refresh rate counter (~1kHz refresh across 8 digits requires ~8kHz tick from 100MHz = ~12500)
    reg [16:0] refresh_counter;
    reg [2:0]  digit_select;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            refresh_counter <= 0;
            digit_select <= 0;
        end else begin
            if (refresh_counter == 17'd12500) begin
                refresh_counter <= 0;
                digit_select <= digit_select + 1;
            end else begin
                refresh_counter <= refresh_counter + 1;
            end
        end
    end

    reg [3:0] hex_val;

    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            anode <= 8'hFF;
            cathode <= 8'hFF;
            hex_val <= 4'h0;
        end else begin
            // Multiplexing Anodes and Data
            anode <= 8'hFF; // default
            case (digit_select)
                3'b000: begin anode <= 8'b11111110; hex_val <= display_data[3:0];   end
                3'b001: begin anode <= 8'b11111101; hex_val <= display_data[7:4];   end
                3'b010: begin anode <= 8'b11111011; hex_val <= display_data[11:8];  end
                3'b011: begin anode <= 8'b11110111; hex_val <= display_data[15:12]; end
                3'b100: begin anode <= 8'b11101111; hex_val <= display_data[19:16]; end
                3'b101: begin anode <= 8'b11011111; hex_val <= display_data[23:20]; end
                3'b110: begin anode <= 8'b10111111; hex_val <= display_data[27:24]; end
                3'b111: begin anode <= 8'b01111111; hex_val <= display_data[31:28]; end
            endcase
            
            // Hex to 7-Segment Decoder (active low)
            // Note: Since hex_val is assigned on the same edge, this uses the OLD hex_val, creating a 1-cycle pipeline.
            case (hex_val)
                4'h0: cathode <= 8'b11000000;
                4'h1: cathode <= 8'b11111001;
                4'h2: cathode <= 8'b10100100;
                4'h3: cathode <= 8'b10110000;
                4'h4: cathode <= 8'b10011001;
                4'h5: cathode <= 8'b10010010;
                4'h6: cathode <= 8'b10000010;
                4'h7: cathode <= 8'b11111000;
                4'h8: cathode <= 8'b10000000;
                4'h9: cathode <= 8'b10010000;
                4'hA: cathode <= 8'b10001000;
                4'hB: cathode <= 8'b10000011;
                4'hC: cathode <= 8'b11000110;
                4'hD: cathode <= 8'b10100001;
                4'hE: cathode <= 8'b10000110;
                4'hF: cathode <= 8'b10001110;
                default: cathode <= 8'b11111111;
            endcase
        end
    end

endmodule

`timescale 1ns / 1ps

// VGA Dashboard structural rendering engine
// Draws boxes, graphs, and indicators using coordinate comparisons rather than BRAM.
module vga_dashboard (
    input  wire        clk_25mhz,
    input  wire        rst_n,
    
    // Pixel coordinate from VGA timing
    input  wire        video_on,
    input  wire [9:0]  pixel_x,
    input  wire [9:0]  pixel_y,
    
    // System Telemetry Data
    input  wire [31:0] sys_ipc_scaled,
    input  wire [31:0] sys_aging_pct,
    input  wire [11:0] sys_temp_raw,
    input  wire [3:0]  comp_active_status,
    
    // VGA 12-bit Output (4 bits per color)
    output reg  [3:0]  vga_r,
    output reg  [3:0]  vga_g,
    output reg  [3:0]  vga_b
);

    // Simple structural checks for drawing layout boxes
    // PIPELINING FIX: Changed from combinational wires to registered inputs to break timing paths.
    reg is_header, is_core_box1, is_core_box2, is_core_box3, is_core_box4, is_graph_box;
    reg is_ipc_bar, is_aging_bar;
    
    // Using simple registered math to relieve timing constraints
    always @(posedge clk_25mhz) begin
        is_header    <= (pixel_y > 10 && pixel_y < 50 && pixel_x > 20 && pixel_x < 620);
        is_core_box1 <= (pixel_y > 80 && pixel_y < 200 && pixel_x > 20 && pixel_x < 300);
        is_core_box2 <= (pixel_y > 80 && pixel_y < 200 && pixel_x > 340 && pixel_x < 620);
        is_core_box3 <= (pixel_y > 220 && pixel_y < 340 && pixel_x > 20 && pixel_x < 300);
        is_core_box4 <= (pixel_y > 220 && pixel_y < 340 && pixel_x > 340 && pixel_x < 620);
        is_graph_box <= (pixel_y > 360 && pixel_y < 460 && pixel_x > 20 && pixel_x < 620);
        
        // Structural Bar Graph Logic for system level IPC (Scaled to fit the screen)
        // Max IPC is 4000. 4000 >> 3 = 500 pixels wide (Perfectly fits inside the 580px box boundary)
        is_ipc_bar   <= is_graph_box && (pixel_y > 380 && pixel_y < 400) && (pixel_x > 40 && pixel_x < 40 + (sys_ipc_scaled >> 3));
        
        // Structural Bar Graph for System Aging (Scaled to make it highly visible)
        // Max aging is 100%. 100 << 2 = 400 pixels wide.
        is_aging_bar <= is_graph_box && (pixel_y > 420 && pixel_y < 440) && (pixel_x > 40 && pixel_x < 40 + (sys_aging_pct << 2));
    end

    // The color assignments now pull from registers instead of calculating on the fly
    always @(posedge clk_25mhz or negedge rst_n) begin
        if (!rst_n) begin
            vga_r <= 0; vga_g <= 0; vga_b <= 0;
        end else if (video_on) begin
            // Default background
            vga_r <= 4'h1; vga_g <= 4'h1; vga_b <= 4'h2; // dark blue tint
            
            if (is_header) begin
                vga_r <= 4'hD; vga_g <= 4'hD; vga_b <= 4'hE;
            end else if (is_core_box1) begin
                vga_r <= comp_active_status[0] ? 4'hF : 4'h3;
                vga_g <= comp_active_status[0] ? 4'h5 : 4'h3;
                vga_b <= 4'h3;
            end else if (is_core_box2) begin
                vga_r <= comp_active_status[1] ? 4'hF : 4'h3;
                vga_g <= comp_active_status[1] ? 4'h5 : 4'h3;
                vga_b <= 4'h3;
            end else if (is_core_box3) begin
                vga_r <= comp_active_status[2] ? 4'hF : 4'h3;
                vga_g <= comp_active_status[2] ? 4'h5 : 4'h3;
                vga_b <= 4'h3;
            end else if (is_core_box4) begin
                vga_r <= comp_active_status[3] ? 4'hF : 4'h3;
                vga_g <= comp_active_status[3] ? 4'h5 : 4'h3;
                vga_b <= 4'h3;
            end else if (is_ipc_bar) begin
                vga_r <= 4'h2; vga_g <= 4'hE; vga_b <= 4'h2; // Green bar
            end else if (is_aging_bar) begin
                vga_r <= 4'hE; vga_g <= 4'h8; vga_b <= 4'h2; // Orange bar
            end else if (is_graph_box) begin
                vga_r <= 4'h2; vga_g <= 4'h2; vga_b <= 4'h2;
            end
        end else begin
            vga_r <= 0; vga_g <= 0; vga_b <= 0; // Blanking
        end
    end

endmodule

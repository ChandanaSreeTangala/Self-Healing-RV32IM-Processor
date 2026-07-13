`timescale 1ns / 1ps

// Master Baseline System Testbench
module tb_baseline_system;

    reg sys_clk;
    reg rst_btn_n;
    reg sw_aging_en;
    
    wire [3:0] led_core_stalled;
    wire [7:0] anode, cathode;
    wire       hsync, vsync;
    wire [3:0] vga_r, vga_g, vga_b;
    wire       tx_out;

    // Instantiate Baseline Top Level
    top_system_baseline u_top (
        .sys_clk(sys_clk),
        .rst_btn_n(rst_btn_n),
        .sw_aging_en(sw_aging_en),
        .led_core_stalled(led_core_stalled),
        .anode(anode), .cathode(cathode),
        .hsync(hsync), .vsync(vsync),
        .vga_r(vga_r), .vga_g(vga_g), .vga_b(vga_b),
        .tx_out(tx_out)
    );

    // Clock Generator (100MHz)
    initial begin
        sys_clk = 0;
        forever #5 sys_clk = ~sys_clk;
    end

    // Test Scenario
    initial begin
        $display("=======================================================================");
        $display("Starting BASELINE Quad-Core RV32IM System Simulation");
        $display("This version WILL SUFFER performance losses under simulated aging.");
        $display("=======================================================================");
        
        rst_btn_n = 0;
        sw_aging_en = 0;
        #100;
        
        rst_btn_n = 1;
        $display("Time: %0t | Normal Run - Full 1.0 IPC Expected.", $time);
        
        // Let pipeline run cleanly for a while
        #5000;
        
        // Assert Synthetic Aging Enable
        // This will allow the aging_model to accrue drift simulated by the synthetic temp/load
        sw_aging_en = 1;
        $display("Time: %0t | System Aging Injection ENABLED. Component degrading...", $time);
        
        // Wait for margins to erode. In this baseline, there is NO HEALING.
        // Once degradation hits 50%, the baseline MUST insert pipeline stalls.
        #7000;
        
        if (led_core_stalled == 4'b1111) begin
             $display("Time: %0t | FAILURE SIMULATED: All cores physically stalling to wait for slow math calculations.", $time);
        end 
        
        // Let it run while stalled to let the IPC average plummet
        #5000;
        
        if (!u_top.u_pm.throughput_stable) begin
            $display("Time: %0t | VALIDATION: Baseline IPC correctly dropped massively below threshold. The aging was fatal to performance.", $time);
        end else begin
            $display("Time: %0t | ERROR: IPC stayed stable.", $time);
        end

        $display("=======================================================================");
        $display("Baseline failure Simulation Complete.");
        $display("=======================================================================");
        
        $finish;
    end

endmodule

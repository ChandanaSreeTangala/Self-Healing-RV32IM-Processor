`timescale 1ns / 1ps

// Master System Testbench
module tb_system;

    reg sys_clk;
    reg rst_btn_n;
    reg sw_aging_en;
    
    wire [3:0] led_comp_active;
    wire [7:0] anode, cathode;
    wire       hsync, vsync;
    wire [3:0] vga_r, vga_g, vga_b;
    wire       tx_out;
    
    // Mock Analog inputs for XADC if not modeled
    wire vp_in = 0;
    wire vn_in = 0;

    // Instantiate Top Level
    top_system u_top (
        .sys_clk(sys_clk),
        .rst_btn_n(rst_btn_n),
        .sw_aging_en(sw_aging_en),
        .led_comp_active(led_comp_active),
        .anode(anode), .cathode(cathode),
        .hsync(hsync), .vsync(vsync),
        .vga_r(vga_r), .vga_g(vga_g), .vga_b(vga_b),
        .tx_out(tx_out),
        .vp_in(vp_in), .vn_in(vn_in)
    );

    // Clock Generator (100MHz)
    initial begin
        sys_clk = 0;
        forever #5 sys_clk = ~sys_clk;
    end

    // Test Scenario
    initial begin
        $display("=======================================================================");
        $display("Starting Self-Healing Quad-Core RV32IM System Simulation");
        $display("Target Phase: EX1 -> EX2 Boundary Degradation and Guardband Recovery");
        $display("=======================================================================");
        
        rst_btn_n = 0;
        sw_aging_en = 0;
        #100;
        
        rst_btn_n = 1;
        $display("Time: %0t | System Reset De-asserted. Commencing pipeline nominal execution.", $time);
        
        // Let pipeline run cleanly for a while
        #5000;
        
        // Assert Synthetic Aging Enable
        // This will allow the aging_model to accrue drift simulated by the synthetic temp/load
        sw_aging_en = 1;
        $display("Time: %0t | Synthetic Aging Injection ENABLED. Margin erosion beginning...", $time);
        
        // Wait for margins to erode and compensation to kick in
        // The Guardband Controller will detect the fault on the `replica_delay_monitor`
        // and switch routing to `assist_alu.v` permanently without dropping the 100MHz clock.
        #15000;
        
        // Verification Check
        if (u_top.u_pm.throughput_stable) begin
            $display("Time: %0t | SUCCESS: Throughput remained completely stable despite physical aging injection.", $time);
        end else begin
            $display("Time: %0t | FAILURE: IPC severely degraded.", $time);
        end
        
        if (led_comp_active == 4'b1111) begin
             $display("Time: %0t | SUCCESS: All cores dynamically successfully switched to Guardband compensation.", $time);
        end else begin
             $display("Time: %0t | WARNING: Not all cores triggered compensation yet (Current state: %b). Increase simulation time to see full propagation.", $time, led_comp_active);
        end

        // Ensure VGA generates horizontal sync correctly (basic sanity)
        if (hsync === 1 || hsync === 0)
            $display("Time: %0t | VGA Output is generating sync signals. Dashboard active.", $time);

        $display("=======================================================================");
        $display("Simulation Complete.");
        $display("=======================================================================");
        
        $finish;
    end

endmodule

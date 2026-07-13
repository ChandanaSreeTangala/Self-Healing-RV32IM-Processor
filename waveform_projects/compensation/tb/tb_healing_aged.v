`timescale 1ns / 1ps

module tb_healing_aged();

    reg clk;
    reg rst_n;
    reg aging_enable;
    
    wire [31:0] pc_out;
    wire [31:0] alu_result;
    wire        pipeline_valid;
    wire        monitor_flag;
    wire        guardband_swap;
    
    core dut (
        .clk(clk),
        .rst_n(rst_n),
        .aging_enable(aging_enable),
        .pc_out(pc_out),
        .final_alu_result(alu_result),
        .pipeline_valid(pipeline_valid),
        .monitor_flag(monitor_flag),
        .guardband_swap(guardband_swap)
    );
    
    always #5 clk = ~clk; // 10ns clock
    
    initial begin
        $dumpfile("healing_aged.vcd");
        $dumpvars(0, tb_healing_aged);
        
        clk = 0;
        rst_n = 0;
        aging_enable = 0; // START NORMAL
        
        #20 rst_n = 1;
        
        #50;
        
        // BOOM: Turn on aging delay.
        // EXPECTED TRACE BEHAVIOR:
        // 1. monitor_flag goes HIGH instantly (Canary warns).
        // 2. Next cycle: guardband_swap goes HIGH (Controller acts).
        // 3. pipeline_valid REMAINS HIGH perfectly (Unlike the baseline).
        // 4. pc_out continues counting perfectly (Unlike the baseline).
        aging_enable = 1'b1;
        
        #100;
        
        $finish;
    end
endmodule

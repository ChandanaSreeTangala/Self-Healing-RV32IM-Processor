`timescale 1ns / 1ps

module tb_healing_normal();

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
        $dumpfile("healing_normal.vcd");
        $dumpvars(0, tb_healing_normal);
        
        clk = 0;
        rst_n = 0;
        aging_enable = 0; // NORMAL CONDITIONS
        
        #20 rst_n = 1;
        
        // Let it run. Expected: valid=1, monitor=0, swap=0.
        #100;
        
        $finish;
    end
endmodule

`timescale 1ns / 1ps

module tb_baseline_normal();

    reg clk;
    reg rst_n;
    reg aging_enable;
    
    wire [31:0] pc_out;
    wire [31:0] alu_result;
    wire        pipeline_valid;
    
    core dut (
        .clk(clk),
        .rst_n(rst_n),
        .aging_enable(aging_enable),
        .pc_out(pc_out),
        .alu_result(alu_result),
        .pipeline_valid(pipeline_valid)
    );
    
    always #5 clk = ~clk; // 10ns clock
    
    initial begin
        $dumpfile("baseline_normal.vcd");
        $dumpvars(0, tb_baseline_normal);
        
        clk = 0;
        rst_n = 0;
        aging_enable = 0; // NORMAL CONDITIONS (SWITCH = 0)
        
        #20 rst_n = 1;
        
        // Let it run for a while normally
        #100;
        
        $finish;
    end
endmodule

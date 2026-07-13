`timescale 1ns / 1ps

module tb_baseline_aged();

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
        $dumpfile("baseline_aged.vcd");
        $dumpvars(0, tb_baseline_aged);
        
        clk = 0;
        rst_n = 0;
        aging_enable = 0; // START NORMAL
        
        #20 rst_n = 1;
        
        // Let it run for a bit
        #50;
        
        // BOOM: Turn on the switch. Inject 10-years of physical aging delay.
        // Because there is no compensation, pipeline_valid will drop to 0.
        // The PC will stall. The waveform will graphically show the processor dying.
        aging_enable = 1'b1;
        
        // Let it run while stalled
        #100;
        
        $finish;
    end
endmodule

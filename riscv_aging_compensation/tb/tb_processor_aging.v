`timescale 1ns / 1ps

module tb_processor_aging;

    reg clk;
    reg rst_n;
    
    // Monitors
    wire [3:0] inst_retired;
    wire       ipc_failed;

    // Processor Top Level
    top_4core u_top_4core (
        .clk(clk),
        .rst_n(rst_n),
        .inst_retired(inst_retired)
    );

    // Performance Verifier
    // Checking IPC over 100-cycle intervals for quicker simulation feedback
    perf_verifier #(.CHECK_INTERVAL(100)) u_perf_verifier (
        .clk(clk),
        .rst_n(rst_n),
        .inst_retired(inst_retired),
        .ipc_failed(ipc_failed)
    );

    // Clock Generation
    initial begin
        clk = 0;
        forever #5 clk = ~clk; // 100 MHz
    end

    // Test Stimulus and Aging Simulation Orchestration
    initial begin
        $display("Starting RV32IM 4-Core Aging Compensation Simulation...");
        rst_n = 0;
        
        // Initialize memory with basic instructions (NOPs or simple independent ADDs)
        // For actual RV32IM testing, a compiled RISC-V ELF would be loaded here.
        // For this architecture test, we just want continuous pipeline movement.
        $display("Loading simple mock program...");
        u_top_4core.l2_inst.mem_array[0] = 32'h00100093; // addi x1, x0, 1
        u_top_4core.l2_inst.mem_array[1] = 32'h00108133; // add  x2, x1, x1
        u_top_4core.l2_inst.mem_array[2] = 32'h002101b3; // add  x3, x2, x2
        u_top_4core.l2_inst.mem_array[3] = 32'hff1ff06f; // j -16 (Loop back)
        
        // Reset sequence
        #100;
        rst_n = 1;
        
        // Let it run natively for a while
        $display("Time: %0t | Running processor under nominal conditions...", $time);
        #5000;
        
        // Simulate aggressive aging by manipulating the environment variables we added
        // Since we embedded `temp_acceleration` inside `core.v` -> `delay_model`,
        // we use a hierarchical reference (in a real testbench, these would be top-level inputs).
        $display("Time: %0t | Injecting Thermal Stress (Accelerated Aging)...", $time);
        
        // We artificially boost the "temp_acceleration" internal wire in the testbench
        // using force statements for demonstration.
        force u_top_4core.core0.temp_acceleration = 32'd50;
        force u_top_4core.core1.temp_acceleration = 32'd50;
        force u_top_4core.core2.temp_acceleration = 32'd50;
        force u_top_4core.core3.temp_acceleration = 32'd50;

        // Run until the aging triggers the Slack Recovery Controller
        #10000;
        
        $display("Time: %0t | Checking Compensated Performance...", $time);
        if (ipc_failed) begin
            $display("TEST FAILED: IPC dropped due to aging.");
        end else begin
            $display("TEST PASSED: Processor successfully compensated for aging drift without clock throttling or pipeline stalls.");
        end

        // Dump waveforms (assuming iverilog or similar)
        // $dumpfile("tb_processor_aging.vcd");
        // $dumpvars(0, tb_processor_aging);

        #1000;
        $finish;
    end

endmodule

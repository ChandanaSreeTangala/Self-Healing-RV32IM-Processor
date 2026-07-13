`timescale 1ns / 1ps

// Performance Integrity Verifier
// Continuously monitors the IPC (Instructions Per Cycle) of each core.
// The processor constraints require that IPC does NOT drop when aging compensation kicks in.
// This module provides a hard failure assertion in simulation if IPC falls below
// the expected baseline (indicating stalls were used instead of dynamic path routing).
module perf_verifier #(
    parameter CHECK_INTERVAL = 1000 // Cycles to average IPC over
)(
    input  wire        clk,
    input  wire        rst_n,
    
    // Retired instruction signals from the 4 cores
    input  wire [3:0]  inst_retired,
    
    // Status
    output reg         ipc_failed
);

    reg [31:0] cycle_count;
    reg [31:0] retired_count [0:3];
    
    integer i;
    
    // Baseline expected instructions retired per interval (assuming ideal pipelining without memory stalls)
    // For a 5-stage pipeline, ideally close to CHECK_INTERVAL. Let's aim realistically for > 0.8 IPC.
    localparam EXPECTED_MIN_IPC = (CHECK_INTERVAL * 8) / 10;
    
    always @(posedge clk or negedge rst_n) begin
        if (!rst_n) begin
            cycle_count <= 0;
            ipc_failed  <= 1'b0;
            for (i=0; i<4; i=i+1) retired_count[i] <= 0;
        end else begin
            cycle_count <= cycle_count + 1;
            
            for (i=0; i<4; i=i+1) begin
                if (inst_retired[i]) retired_count[i] <= retired_count[i] + 1;
            end
            
            // Periodically check IPC
            if (cycle_count == CHECK_INTERVAL) begin
                cycle_count <= 0;
                
                // If any core dropped its IPC below the threshold during the interval,
                // fail the test. Compensation is supposed to adapt structurally, not stall.
                for (i=0; i<4; i=i+1) begin
                    if (retired_count[i] < EXPECTED_MIN_IPC) begin
                        ipc_failed <= 1'b1;
                        $display("Performance Integrity FAULT: Core %0d IPC dropped to %0d/%0d during aging compensation!", i, retired_count[i], CHECK_INTERVAL);
                    end else begin
                        $display("Performance Integrity PASS: Core %0d retired %0d insts (Expected > %0d)", i, retired_count[i], EXPECTED_MIN_IPC);
                    end
                    // Reset counters for next window
                    retired_count[i] <= 0;
                end
            end
        end
    end

endmodule

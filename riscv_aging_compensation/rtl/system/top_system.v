`timescale 1ns / 1ps

// Artix-7 Top Level Wrapper
// Combines 4 7-stage RV32IM cores, BRAM memory controllers, aging injection network, and peripherals.
module top_system (
    input  wire        sys_clk,    // 100MHz physical oscillator
    input  wire        rst_btn_n,  // Active low reset button
    
    // Switches
    input  wire        sw_aging_en, // Enable aging accumulation
    
    // LEDs
    output wire [3:0]  led_comp_active, // 1 per core indicating guardband routing active
    
    // 7-Segment
    output wire [7:0]  anode,
    output wire [7:0]  cathode,
    
    // VGA 12-bit
    output wire        hsync,
    output wire        vsync,
    output wire [3:0]  vga_r,
    output wire [3:0]  vga_g,
    output wire [3:0]  vga_b,
    
    // UART
    output wire        tx_out,

    // XADC Dual Analog Inputs (Mocked for generic synthesis here if actual Xilinx macro not instantiated)
    input  wire        vp_in,
    input  wire        vn_in
);

    // ------------------------------------------------------------------
    // Clocking & Reset
    // ------------------------------------------------------------------
    // Simplified logic for simulation portability. 
    // In physical Vivado implementation, instantiate `MMCME2_ADV` here to map 100MHz to 100MHz core and 25.175MHz VGA.
    wire clk_100mhz = sys_clk; 
    
    // Generate 25MHz VGA clock directly from a 2-bit counter MSB (Divide by 4)
    reg [1:0] div_cnt = 0;
    always @(posedge sys_clk) begin
        div_cnt <= div_cnt + 1;
    end
    wire clk_25mhz = div_cnt[1]; // Toggles at exactly 25MHz without complex routing
    
    wire rst_n = rst_btn_n;

    // ------------------------------------------------------------------
    // Telemetry and Status Buses
    // ------------------------------------------------------------------
    wire [31:0] aging_pct [0:3];
    wire [11:0] temp_raw [0:3];
    wire [3:0]  comp_active;
    wire [3:0]  inst_retired_pulse;
    wire [31:0] ipc_scaled;
    wire [31:0] total_retired;
    
    assign led_comp_active = comp_active;

    // ------------------------------------------------------------------
    // Shared Memory Controller (D-Cache Alternative)
    // ------------------------------------------------------------------
    wire [31:0] c0_daddr, c0_dwdata, c0_drdata; wire [3:0] c0_dbe; wire c0_dwe, c0_dreq, c0_dack;
    wire [31:0] c1_daddr, c1_dwdata, c1_drdata; wire [3:0] c1_dbe; wire c1_dwe, c1_dreq, c1_dack;
    wire [31:0] c2_daddr, c2_dwdata, c2_drdata; wire [3:0] c2_dbe; wire c2_dwe, c2_dreq, c2_dack;
    wire [31:0] c3_daddr, c3_dwdata, c3_drdata; wire [3:0] c3_dbe; wire c3_dwe, c3_dreq, c3_dack;

    shared_data_mem #(.MEM_DEPTH(1024)) u_ssram (
        .clk(clk_100mhz), .rst_n(rst_n),
        .c0_addr(c0_daddr), .c0_wdata(c0_dwdata), .c0_be(c0_dbe), .c0_we(c0_dwe), .c0_req(c0_dreq), .c0_rdata(c0_drdata), .c0_ack(c0_dack),
        .c1_addr(c1_daddr), .c1_wdata(c1_dwdata), .c1_be(c1_dbe), .c1_we(c1_dwe), .c1_req(c1_dreq), .c1_rdata(c1_drdata), .c1_ack(c1_dack),
        .c2_addr(c2_daddr), .c2_wdata(c2_dwdata), .c2_be(c2_dbe), .c2_we(c2_dwe), .c2_req(c2_dreq), .c2_rdata(c2_drdata), .c2_ack(c2_dack),
        .c3_addr(c3_daddr), .c3_wdata(c3_dwdata), .c3_be(c3_dbe), .c3_we(c3_dwe), .c3_req(c3_dreq), .c3_rdata(c3_drdata), .c3_ack(c3_dack)
    );

    // ------------------------------------------------------------------
    // Quad-Core Generation mapped with EX Aging modules
    // ------------------------------------------------------------------
    genvar i;
    generate
        for (i = 0; i < 4; i = i + 1) begin : core_gen
        
            // I-Mem
            wire [31:0] iaddr, irdata;
            instr_mem #(.MEM_DEPTH(1024)) u_imem (
                .clk(clk_100mhz), .addr(iaddr), .rdata(irdata)
            );
            
            // Extracted Core Critical Path hooks
            wire [31:0] alu_in_a, alu_in_b, comp_alu_res;
            wire        ex1_valid;
            
            // D-Mem routing based on index
            wire [31:0] daddr, dwdata, drdata;
            wire [3:0]  dbe;
            wire        dwe, dreq, dack;
            
            if (i==0) begin
                assign c0_daddr = daddr; assign c0_dwdata = dwdata; assign drdata = c0_drdata;
                assign c0_dbe = dbe; assign c0_dwe = dwe; assign c0_dreq = dreq; assign dack = c0_dack;
            end else if (i==1) begin
                assign c1_daddr = daddr; assign c1_dwdata = dwdata; assign drdata = c1_drdata;
                assign c1_dbe = dbe; assign c1_dwe = dwe; assign c1_dreq = dreq; assign dack = c1_dack;
            end else if (i==2) begin
                assign c2_daddr = daddr; assign c2_dwdata = dwdata; assign drdata = c2_drdata;
                assign c2_dbe = dbe; assign c2_dwe = dwe; assign c2_dreq = dreq; assign dack = c2_dack;
            end else begin
                assign c3_daddr = daddr; assign c3_dwdata = dwdata; assign drdata = c3_drdata;
                assign c3_dbe = dbe; assign c3_dwe = dwe; assign c3_dreq = dreq; assign dack = c3_dack;
            end

            core #(.CORE_ID(i)) u_core (
                .clk(clk_100mhz), .rst_n(rst_n),
                .imem_addr(iaddr), .imem_rdata(irdata),
                .dmem_addr(daddr), .dmem_wdata(dwdata), .dmem_rdata(drdata),
                .dmem_we(dwe), .dmem_be(dbe), .dmem_req(dreq), .dmem_ack(dack),
                .critical_alu_in_a(alu_in_a), .critical_alu_in_b(alu_in_b),
                .compensated_alu_out(comp_alu_res), .ex1_valid_flag(ex1_valid),
                .inst_retired(inst_retired_pulse[i])
            );
            
            // XADC / Temp (Mocked as rising linearly per core for demonstration)
            // In physical hardware, instantiate Xilinx XADC macro here.
            assign temp_raw[i] = 12'h0F0 + (i * 10);
            
            // Aging & Guardband Subsystem
            wire [31:0] degraded_alu_res;
            wire        margin_warn;
            wire [31:0] assist_res;
            
            aging_model #(.MAX_DELAY(10)) u_aging (
                .clk(clk_100mhz), .rst_n(rst_n),
                .xadc_temp_raw(temp_raw[i]),
                .process_offset(32'h0),
                .synthetic_aging_en(sw_aging_en),
                .alu_in_a(alu_in_a), .alu_in_b(alu_in_b), .valid_in(ex1_valid),
                .alu_res_degraded(degraded_alu_res), .valid_out(),
                .accumulated_drift(aging_pct[i])
            );
            
            replica_delay_monitor #(.DATA_WIDTH(32)) u_rdm (
                .clk(clk_100mhz), .rst_n(rst_n),
                .degraded_path_in(degraded_alu_res),
                .margin_warning(margin_warn),
                .main_data_out() // Used natively by core, ignored here
            );
            
            assist_alu u_assist (
                .in_a(alu_in_a), .in_b(alu_in_b), .result(assist_res)
            );
            
            guardband_controller #(.DATA_WIDTH(32)) u_guardband (
                .clk(clk_100mhz), .rst_n(rst_n),
                .margin_warning(margin_warn),
                .nominal_alu_res(degraded_alu_res),
                .assist_alu_res(assist_res),
                .compensated_res(comp_alu_res),
                .compensation_active(comp_active[i])
            );
            
        end
    endgenerate

    // ------------------------------------------------------------------
    // Global Performance Monitor
    // ------------------------------------------------------------------
    perf_monitor #(.IPC_WINDOW_SHIFT(12)) u_pm (
        .clk(clk_100mhz), .rst_n(rst_n),
        .inst_retired(inst_retired_pulse[0] | inst_retired_pulse[1] | inst_retired_pulse[2] | inst_retired_pulse[3]), // Aggregate 
        .compensation_active(comp_active[0]),
        .aging_percentage(aging_pct[0]),
        .total_retired(total_retired),
        .current_ipc_scaled(ipc_scaled),
        .comp_activations(),
        .throughput_stable()
    );

    // ------------------------------------------------------------------
    // 7-Segment Controller
    // ------------------------------------------------------------------
    // Display Average Aging & Total retired
    wire [31:0] avg_aging = (aging_pct[0][21:16] + aging_pct[1][21:16] + aging_pct[2][21:16] + aging_pct[3][21:16]) / 4;
    seven_seg_ctrl u_7seg (
        .clk(clk_100mhz), .rst_n(rst_n),
        .display_data({avg_aging[15:0], ipc_scaled[15:0]}),
        .anode(anode), .cathode(cathode)
    );

    // ------------------------------------------------------------------
    // VGA Dashboard
    // ------------------------------------------------------------------
    wire video_on;
    wire [9:0] px, py;
    
    vga_controller u_vga_ctrl (
        .clk_25mhz(clk_25mhz), .rst_n(rst_n),
        .hsync(hsync), .vsync(vsync), .video_on(video_on),
        .pixel_x(px), .pixel_y(py)
    );
    
    vga_dashboard u_vga_dash (
        .clk_25mhz(clk_25mhz), .rst_n(rst_n),
        .video_on(video_on), .pixel_x(px), .pixel_y(py),
        .sys_ipc_scaled(ipc_scaled),
        .sys_aging_pct(avg_aging),
        .sys_temp_raw(temp_raw[0]),
        .comp_active_status(comp_active),
        .vga_r(vga_r), .vga_g(vga_g), .vga_b(vga_b)
    );

    // ------------------------------------------------------------------
    // UART Transmitter (Debugging)
    // ------------------------------------------------------------------
    // Send a periodic heartbeat out UART for validation
    reg [23:0] hm_cnt;
    always @(posedge clk_100mhz) hm_cnt <= hm_cnt + 1;
    
    uart_tx u_uart (
        .clk(clk_100mhz), .rst_n(rst_n),
        .tx_data(8'h41), // 'A'
        .tx_start(hm_cnt == 0),
        .tx_busy(), .tx_out(tx_out)
    );

endmodule

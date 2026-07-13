from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_professional_presentation():
    prs = Presentation()
    
    # -------------------------------------------------------------
    # Define Corporate/Academic Colors and Styles
    # -------------------------------------------------------------
    PRIMARY = RGBColor(0, 51, 102)      # Deep Corporate Blue
    SECONDARY = RGBColor(64, 64, 64)    # Charcoal Gray
    ACCENT_RED = RGBColor(192, 0, 0)    # Deep Red for errors/degradation
    ACCENT_GREEN = RGBColor(34, 139, 34)  # Forest Green for recovery/success
    
    title_layout = prs.slide_layouts[0]
    bullet_layout = prs.slide_layouts[1]
    two_content_layout = prs.slide_layouts[3]
    
    def add_title_slide(title_text, subtitle_text):
        slide = prs.slides.add_slide(title_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        title.text_frame.paragraphs[0].font.bold = True
        subtitle.text = subtitle_text
        subtitle.text_frame.paragraphs[0].font.color.rgb = SECONDARY
        return slide

    def add_slide(title_text, content_list, title_color=PRIMARY):
        slide = prs.slides.add_slide(bullet_layout)
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = title_color
        
        tf = slide.placeholders[1].text_frame
        for i, pt in enumerate(content_list):
            if isinstance(pt, tuple):
                text, level = pt
            else:
                text, level = pt, 0
                
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = text
            p.level = level
        return slide

    # =========================================================================
    # SECTION 1: INTRODUCTION & OBJECTIVES (Slides 1-5)
    # =========================================================================
    add_title_slide(
        "Self-Healing Quad-Core RV32IM Processor",
        "Adaptive Guardband Recovery and Aging Compensation on Xilinx Artix-7\n\nArchitectural Analysis and FPGA Implementation Details"
    )

    add_slide("Presentation Agenda", [
        "1. Project Objectives and Scope",
        "2. The Core Problem: Silicon Degradation (NBTI)",
        "3. RV32IM System Architecture Overview",
        "4. The 7-Stage Execution Pipeline",
        "5. Memory Hierarchy and Arbitration",
        "6. Adaptive Self-Healing Network Mechanisms",
        "7. Performance Telemetry and Hardware Proof (IPC)",
        "8. FPGA Synthesis, DRC Resolution, and XDC Constraints",
        "9. Baseline Comparison and Scientific Control"
    ])

    add_slide("Project Objectives", [
        "Primary Objective:",
        ("Design and implement a fault-tolerant, Quad-Core RISC-V processor capable of mathematical self-healing against physical silicon wear-out.", 1),
        "Key Deliverables:",
        ("1. Implementation of a compliant RV32IM 7-stage pipelined internal architecture.", 1),
        ("2. Hardware injection of synthetic propagation delay to emulate extreme aging.", 1),
        ("3. Implementation of sub-cycle predictive failure monitoring.", 1),
        ("4. Execution path hot-swapping via combinational routing to maintain constant Instructions Per Cycle (IPC).", 1),
        ("5. Zero-Error physical deployment on Xilinx Artix-7 using strict synthesis constraints.", 1)
    ])

    add_slide("The Core Problem: Silicon Aging", [
        "Physical silicon transistors degrade over extended operational periods.",
        "Primary Mechanism: Negative Bias Temperature Instability (NBTI).",
        ("Prolonged high voltage and thermal stress trap physical charges within the silicon-dioxide dielectric layer.", 1),
        ("This trapped charge drastically alters the threshold voltage (Vth) required to activate the transistor.", 1),
        "Symptom: Delay Degradation.",
        ("Over 5 to 10 years, the switching speed of the logic gates physically increases.", 1),
        ("A combinational logic path that originally propagated in 8.0ns may degrade to 11.0ns.", 1)
    ], ACCENT_RED)

    add_slide("Impact on Synchronous Logic: Setup Violations", [
        "Digital logic relies on strict static timing analysis, governed by the system clock period.",
        "System Clock: 100 MHz (10.0ns Period).",
        "Setup Time Constraint:",
        ("Data must propagate through combinational logic and stabilize at the receiving register's input before the triggering clock edge.", 1),
        "The Failure Event:",
        ("If aging stretches the arithmetic logic unit (ALU) propagation delay beyond 10.0ns, the capturing register (EX2) latches metastable or entirely incorrect binary data.", 1),
        ("This Setup Violation corrupts the software execution state, necessitating a pipeline flush or systemic crash.", 1)
    ], ACCENT_RED)

    add_slide("Limitations of Traditional Mitigation Strategies", [
        "Industry-standard mitigation strategies involve significant performance compromises:",
        "1. Static Guardbanding:",
        ("Manufacturers under-clock the processor out-of-the-box, providing a wide timing margin (e.g., 5.0ns padding) to absorb future aging.", 1),
        ("Drawback: Reduces system throughput on day one, wasting viable silicon potential.", 1),
        "2. Dynamic Voltage and Frequency Scaling (DVFS) / Clock Throttling:",
        ("The system globally lowers the clock frequency (e.g., from 100MHz to 50MHz) upon detecting operational instability.", 1),
        ("Drawback: Directly degrades user performance and Instructions Per Cycle over the device's lifespan.", 1),
        "Proposed Solution: Maintain maximum frequency (100MHz) continuously, bypassing degraded logic paths on-the-fly rather than throttling."
    ])


    # =========================================================================
    # SECTION 2: ARCHITECTURE & PIPELINE (Slides 6-13)
    # =========================================================================
    add_slide("System Architecture Overview", [
        "The system centers around a Quad-Core structural implementation.",
        "Included Subsystems:",
        ("1. Processing Core: Four independent 7-stage RV32IM pipelines.", 1),
        ("2. Instruction Memory: Dedicated, private 4KB block RAM structures per core.", 1),
        ("3. Data Memory: A centrally arbitrated, synthesized dual-port Shared Memory Controller.", 1),
        ("4. Compensation Network: Pre-ALU delay injector, Replica Monitor, Guardband Controller, and Assist ALU per core.", 1),
        ("5. Telemetry & Display: Hardware mathematical IPC tracker and procedural VGA dashboard output.", 1)
    ])

    add_slide("Instruction Set Architecture: RISC-V RV32IM", [
        "Rationale for adopting RV32IM:",
        ("Provides a modernized, industry-standard, unencumbered instruction set.", 1),
        "Architectural Identifiers:",
        ("'RV32': 32-bit register width, standardized addressing space.", 1),
        ("'I': Integer Baseline. Includes fundamental arithmetic, logical, load, and store instructions.", 1),
        ("'M': Standard Hardware Multiply/Divide Extension.", 1),
        "Hardware Justification:",
        ("The inclusion of the 'M' extension allows the synthesis of Xilinx DSP48E1 slices, maximizing hardware efficiency for dense mathematics without utilizing sprawling fabric logic LUTs.", 1)
    ])

    add_slide("The 7-Stage Pipelined Datapath", [
        "To achieve a 10.0ns clock period at structural complexity, an extensive pipelined architecture was deployed.",
        "Stages:",
        ("1. IF1 (Instruction Fetch 1): Address Generation and Memory Initiation.", 1),
        ("2. IF2 (Instruction Fetch 2): Instruction Capture (absorbing BRAM read latency).", 1),
        ("3. ID (Instruction Decode): Opcode parsing and Register File extraction.", 1),
        ("4. EX1 (Execute 1): Primary arithmetic logic / degradation injection bound.", 1),
        ("5. EX2 (Execute 2): Output capture and combinatorial bypass boundary.", 1),
        ("6. MEM (Memory Access): Shared Data Controller interaction.", 1),
        ("7. WB (Write Back): Register File retirement.", 1)
    ])

    add_slide("Fetch and Decode Operations (IF1, IF2, ID)", [
        "IF1 (Address Generation):",
        ("Routes the Program Counter (PC) directly into the instruction BRAM address port.", 1),
        ("Pre-calculates PC + 4 for sequential operational flow.", 1),
        "IF2 (Latency Absorption):",
        ("Accounts for the strict 1-cycle synchronous read latency required by physical Block RAM inference. Captures the 32-bit instruction.", 1),
        "ID (Decode):",
        ("Combinatorially slices the instruction into opcodes, direct register addresses (rs1, rs2, rd), and extracts sign-extended immediate values.", 1),
        ("Fetches physical quantities from the 32x32-bit internal computational register file.", 1)
    ])

    add_slide("The Execution Path (EX1 & EX2)", [
        "The ALU (Arithmetic Logic Unit) spans the Execution boundary.",
        "Critical Path Analysis:",
        ("The ALU contains the deepest combinatorial logic cone in the entire processor (adders, shifters, multiplexers).", 1),
        ("Consequently, the EX1 stage contains the longest propagation delay wire routing.", 1),
        ("This makes EX1 the ultimate bottleneck for clock scaling and the primary vulnerability point for NBTI aging.", 1),
        "EX2 Stage Capture:",
        ("At the culmination of the 10.0ns cycle, the EX2 registers strictly latch the ALU output.", 1),
        ("This boundary is exactly where our architectural Self-Healing intervention takes place.", 1)
    ], ACCENT_RED)

    add_slide("Memory and Write-Back Stages (MEM & WB)", [
        "MEM Stage Actions:",
        ("Evaluates if the decoded instruction is a Load or Store operational code.", 1),
        ("If affirmative, it submits the calculated memory address and source data payload to the `shared_data_mem.v` macro.", 1),
        ("Otherwise, it acts as a passive pass-through buffer to maintain pipeline alignment.", 1),
        "WB (Write Back) Stage:",
        ("The culmination of the instruction lifecycle.", 1),
        ("The final computed or retrieved value is forcefully committed back into the target register within the Register File.", 1),
        ("This stage toggles the `inst_retired` bus wire, confirming architectural execution without fault.", 1)
    ])

    # =========================================================================
    # SECTION 3: MEMORY HIERARCHY (Slides 14-17)
    # =========================================================================
    add_slide("Memory Hierarchy Architecture", [
        "A multi-core system requires stringent memory management to avoid electrical collisions and data incoherency.",
        "Private Code Space (`instr_mem.v`):",
        ("Each of the 4 cores is assigned a dedicated, isolated 4-Kilobyte instruction ROM array.", 1),
        ("This guarantees non-blocking, simultaneous code fetching across all execution threads.", 1),
        "Shared Data Space (`shared_data_mem.v`):",
        ("A singular, globally accessible 1-Kilobyte memory array utilized for inter-core communication and persistent variable storage.", 1)
    ])

    add_slide("BRAM Inference vs. LUT Logic Fabrication", [
        "Constraint Justification:",
        "Xilinx FPGAs supply dedicated hardware blocks known as Block RAM (BRAM).",
        ("BRAMs are extremely dense, power-efficient, and capable of high-frequency operation.", 1),
        "The Risk of Distributed LUT RAM:",
        ("If Verilog memory arrays are not coded with strict adherence to synthesis guidelines (e.g., proper synchronous reads), Vivado synthesizes the memory using standard Look-Up Tables (LUTs).", 1),
        ("Deploying Kilobytes of memory in LUTs consumes immense routing resources, degrades overall chip timing, and multiplies dynamic power consumption severely.", 1),
        "Our Implementation: Structurally aligns all memory accesses to single-cycle synchronous pipelines to guarantee pure BRAM exploitation."
    ])

    add_slide("Architecting Shared Memory Arbitration", [
        "The Collision Problem:",
        ("A single monolithic dual-port BRAM cannot service 4 simultaneous write requests originating from 4 separate 100MHz cores.", 1),
        ("Attempting this results in catastrophic multi-driver net contention.", 1),
        "The Structural Solution:",
        ("We developed an internal state-machine Arbiter to govern access to the BRAM ports.", 1),
        ("Methodology: Round-Robin Scheduling.", 1)
    ])

    add_slide("Round-Robin Arbitration Logic", [
        "Mechanism Details:",
        ("The Arbiter contains a 2-bit state tracking register iterating every clock cycle (00 -> 01 -> 10 -> 11).", 1),
        ("State 00: Evaluate Core 0's request wire. If asserted, map Core 0's payload to the BRAM input bus and assert the Core 0 Acknowledge wire. If not, bypass.", 1),
        ("This cyclical polling guarantees 100% deterministic fairness. No single core can monopolize the data bus.", 1),
        "Architectural Benefit:",
        ("By handling memory arbitration entirely within the fabric RTL, we bypassed the extreme complexity and latency associated with integrating external DDR memory controllers (MIGs).", 1)
    ])

    # =========================================================================
    # SECTION 4: THE AGING AND COMPENSATION NETWORK (Slides 18-24)
    # =========================================================================
    add_slide("The Adaptive Compensation Network", [
        "Core thesis: Detect impending path failure before setup violation occurs, and physically route the datapath to intact silicon.",
        "Three Specialized Modules Introduced:",
        ("1. `aging_model.v`: The synthetic delay injection environment.", 1),
        ("2. `replica_delay_monitor.v`: The sub-cycle predictive failure telemetry unit.", 1),
        ("3. `guardband_controller.v` + `assist_alu.v`: The rapid recovery routing engine and parallel execution hardware.", 1)
    ], ACCENT_GREEN)

    add_slide("Module 1: Synthetic Delay Injection (`aging_model.v`)", [
        "Purpose: Act as a testing proxy for physical NBTI degradation.",
        "Mechanism:",
        ("Because observing true silicon decay requires years of continuous operational stress, we built an instantaneous bypass switch mapped to the FPGA board (`sw_aging_en`).", 1),
        ("Upon assertion, the module intercepts the EX1 ALU output vector and passes it through an extensive series of cascaded logical buffers/multiplexers.", 1),
        ("This forcefully increases the combinational propagation delay significantly past the 10.0ns boundary.", 1),
        ("This provides a reliable, repeatable platform to prove the efficacy of the recovery system under extreme duress.", 1)
    ])

    add_slide("Module 2: Shadow Timing Monitor (`replica_delay_monitor.v`)", [
        "Purpose: Provide predictive telemetry indicating margin collapse.",
        "Architecture:",
        ("A secondary, parallel logic path installed alongside the primary ALU.", 1),
        ("The Critical Distinction: This shadow path is synthetically calibrated to be marginally (approximately 5%) slower than the main processing path.", 1),
        "Operational Value:",
        ("As overall silicon conditions degrade (heat, voltage drop, aging), the overall delay rises.", 1),
        ("Because the Replica Monitor is structurally slower, it violates the 10.0ns clock threshold BEFORE the main ALU does.", 1),
        ("Upon failure, it asserts a digital `margin_warning` flag, signaling imminent systemic failure.", 1)
    ])

    add_slide("Module 3: Parallel Execution Hardware (`assist_alu.v`)", [
        "Purpose: Serve as the clean repository for instruction execution.",
        "Architecture:",
        ("A secondary, standalone Arithmetic Logic Unit localized adjacent to the EX pipeline stages.", 1),
        ("Because this unit has remained dormant and power-gated during standard operations, its physical silicon has avoided extensive NBTI decay.", 1),
        ("It retains its original factory switching velocity, capable of resolving arithmetic operations well inside the 10.0ns constraint.", 1)
    ])

    add_slide("Module 4: The Recovery Engine (`guardband_controller.v`)", [
        "Purpose: Execute physical logic rerouting without pipeline interruption.",
        "The Logic Matrix:",
        ("1. Constantly sample the `margin_warning` flag from the Replica Monitor.", 1),
        ("2. Utilize a multi-cycle debouncing register to prevent false positives from transient electromagnetic noise.", 1),
        ("3. If the warning is sustained, assert `compensation_active = 1`.", 1),
        "The Rerouting Action:",
        ("At the input multiplexer of Stage 5 (EX2), the controller severs the physical data link from the primary ALU.", 1),
        ("It connects the data link to the output of the `assist_alu.v`.", 1)
    ])

    add_slide("Zero-Latency Combinational Swapping", [
        "The Engineering Milestone:",
        ("A standard architectural reaction to hardware fault involves raising an Interrupt trigger.", 1),
        ("Interrupts require halting the instruction stream, flushing the pipeline completely, pushing state to memory, handling the error, and restoring state—costing hundreds of clock cycles and decimating IPC.", 1),
        "Our Solution's Advantage:",
        ("The Guardband Controller manipulates physical multiplexers purely combinationally within the single 10.0ns execution window.", 1),
        ("The EX2 capture register latches clean data from the new wire without dropping a single clock pulse.", 1),
        ("Software state remains completely uncorrupted and unaware of the hardware trauma.", 1)
    ], ACCENT_GREEN)


    # =========================================================================
    # SECTION 5: TELEMETRY AND PROOF (Slides 25-30)
    # =========================================================================
    add_slide("Quantitative Hardware Verification", [
        "Analytical assertions regarding zero-latency recovery require strict, mathematically pure verification in hardware.",
        "To achieve this, we rely on the primary metric of computational efficiency:",
        "Instructions Per Cycle (IPC).",
        "Equation: IPC = (Total Instructions Successfully Retired) / (Total Elapsed Clock Cycles).",
        "A continuously active, non-stalling, single-issue processing core must display a continuous IPC of 1.00.",
        "We implemented the `perf_monitor.v` module to calculate this metric on-silicon in real-time."
    ])

    add_slide("Implementation of the Performance Monitor", [
        "Tracking Methodology:",
        ("A dedicated bus wire (`inst_retired`) is tapped directly outputting from the final Stage 7 (Write Back) of the pipeline.", 1),
        ("The monitor accumulates these positive pulses over a defined observation window.", 1),
        "The Division Bottleneck:",
        ("Calculating IPC inherently requires mathematical division.", 1),
        ("Standard binary hardware division algorithms (e.g., restoring division) are iterative and highly latent, requiring dozens of clock cycles and severely violating our strict 10.0ns timing budget.", 1)
    ])

    add_slide("Mathematical Optimization: Division via Bit-Shifting", [
        "To overcome the routing latency of division, we utilized base-2 optimizations.",
        "Algorithm Adjustment:",
        ("Instead of dividing by an arbitrary cycle count, we rigidly locked the observation window to exactly 4,096 clock cycles.", 1),
        ("4,096 is mathematically represented as $2^{12}$.", 1),
        "Execution:",
        ("To divide any binary integer by $2^{12}$, the hardware simply performs a logical right-shift by 12 positions (`retired_count >> 12`).", 1),
        ("Bit-shifting requires zero logic gates and zero nanoseconds of propagation delay; it is purely a physical rewiring of the bus indices.", 1),
        ("This structural decision allowed the IPC calculator to synthesize seamlessly into the 100MHz domain.", 1)
    ])

    add_slide("The Telemetry Visulization Engine (`vga_controller.v`)", [
        "Purpose: Interfacing internal telemetry mathematics with standard visual display hardware without excessive overhead.",
        "Standard Requirements (640x480 @ 60Hz):",
        ("Requires an industry-standard 25.175 MHz pixel clock derived from the main 100MHz system clock.", 1),
        ("Maintains rigid horizontal and vertical synchronization (HSYNC/VSYNC) pulse counters to align the physical monitor's electron beam scanning.", 1)
    ])

    add_slide("Procedural UI Dashboard (`vga_dashboard.v`)", [
        "The Memory Constraint Problem:",
        ("Traditional graphical processing units (GPUs) utilize a Frame Buffer—a massive, dedicated contiguous block of RAM storing the color value for every individual pixel.", 1),
        ("A 640x480 internal framebuffer dramatically exceeds the localized memory capacity of the Artix-7 fabric.", 1),
        "The Mathematical Solution:",
        ("The VGA dashboard operates completely procedurally.", 1),
        ("Pixel colors are calculated continuously using combinational logic bounds testing against the coordinate parameters (e.g., `if (x > 100 && x < 200) rgb = color_x`).", 1),
        ("This achieves zero-byte memory utilization while rendering real-time, 60fps bar graphs for IPC, Aging metrics, and Quad-Core health statistics.", 1)
    ])

    # =========================================================================
    # SECTION 6: SCIENTIFIC CONTROL - THE BASELINE (Slides 30-34)
    # =========================================================================
    add_slide("Scientific Methodology: The Control Group", [
        "To empirically validate the architectural benefits of the Guardband Compensation Network, a parallel control system is required.",
        "The Baseline Uncompensated Processor project was synthesized in isolation.",
        "Architectural Deductions:",
        ("1. Removal of the `replica_delay_monitor.v` sub-system.", 1),
        ("2. Removal of the `guardband_controller.v` logic matrix.", 1),
        ("3. Deletion of the `assist_alu.v` hardware arrays.", 1),
        "The result is a standard, ubiquitous pipelined processor featuring an un-protected, fragile critical execution path."
    ])

    add_slide("Behavioral Mechanics of the Baseline Failure", [
        "Initiation:",
        ("Assertion of the `sw_aging_en` switch routes ALU logic into the synthetic delay line, immediately stretching propagation past the 10.0ns upper bound limit.", 1),
        "Hardware Consequence:",
        ("Lacking a predictive telemetry monitor, Stage 5 (EX2) forcefully latches combinationally unstable data at the clock edge.", 1),
        ("Internal pipeline verification architectures detect the timing metadata corruption.", 1),
        ("To arrest catastrophic logical state pollution from writing to the main memory or register files, the pipeline forces the instruction's `valid` logic bit to false.", 1)
    ], ACCENT_RED)

    add_slide("Cascading Throughput Failure (IPC Collapse)", [
        "The systematic destruction of the execution pipeline:",
        ("By dropping the validity of instructions in the EX stage, the data never reaches Stage 7 (Write Back).", 1),
        ("The `inst_retired` pulse ceases activity.", 1),
        ("The Hardware Performance Monitor sequentially logs zero completed events over the 4096-cycle tracking observation window.", 1),
        "Dashboard Visulization:",
        ("The system operator visibly witnesses the real-time procedural IPC bar graph plummeting exponentially toward zero.", 1),
        ("The Core status indicators remain neutral as no compensatory action can be taken.", 1),
        ("The core goes into terminal logic stall.", 1)
    ], ACCENT_RED)

    add_slide("Validating the Proposed Architecture", [
        "Applying the exact identical environmental disruption (`sw_aging_en` assertion) to the Self-Healing Architectural implementation:",
        "Execution Trajectory:",
        ("1. The structurally slower Replica Monitor violates setup timing marginally ahead of the main datapath.", 1),
        ("2. The Guardband Controller identifies the flag and instantly multiplexes EX data onto the Assist ALU bypass.", 1),
        ("3. Visual Output: The procedural dashboard illuminates the Active Compensation flags (Core Green status).", 1),
        ("4. Quantitative Output: The real-time IPC calculation Bar Graph remains perfectly stable at the 1.00 ceiling.", 1),
        ("Empirical proof of continuous throughput maintenance under physical stress.", 1)
    ], ACCENT_GREEN)


    # =========================================================================
    # SECTION 7: FPGA SYNTHESIS AND CLOSING (Slides 35-43)
    # =========================================================================
    add_slide("Physical Validation: FPGA Implementation", [
        "Simulation provides theoretical confirmation, but true functional validation relies upon synthesizing the logical network into copper layout mapping.",
        "Target Platform: Xilinx Artix-7 XC7A100T-1CSG324C.",
        "Primary Synthesis Engine: Vivado Design Suite.",
        "Xilinx Design Constraints (XDC) mapping guarantees that pure logical assignments coordinate strictly with physical board oscillators, voltage configurations, and I/O layout paths."
    ])

    add_slide("Resolving Constraint Warning: Voltage Topology", [
        "Issue: `CFGBVS-1` (Configuration Bank Voltage Select).",
        ("Vivado Implementation rules mandate explicit declaration of the voltage topology driving the configuration banks. Omitting this triggers high-severity structural warnings.", 1),
        "The Resolution Strategy:",
        ("Implementation of explicit physical parameters within `artix7_constraints.xdc`.", 1),
        ("Code: `set_property CFGBVS VCCO [current_design]`", 2),
        ("Code: `set_property CONFIG_VOLTAGE 3.3 [current_design]`", 2),
        ("This unequivocally links the synthesis metadata directly with the physical 3.3V infrastructure of the Nexys A7 substrate.", 1)
    ])

    add_slide("Synthesizing Multiple Clock Domains (TIMING-17)", [
        "The Setup:",
        ("The system architecture requires a 100MHz primary execution clock and a separate 25MHz synchronization clock for VGA output.", 1),
        "The Issue: Clock Domain Crossing ambiguity.",
        ("Without direction, Vivado views two distinct clock regimes as fully asynchronous, generating severe WNS (Worst Negative Slack) violations if data interacts across those specific domains.", 1),
        "The Resolution Strategy:",
        ("Rather than implementing complex FPGA clock management tiles (MCMM/PLL), the 25MHz signal was tapped directly out of the MSB of a simple 2-bit counter driven by the main clock.", 1),
        ("We then asserted the `create_generated_clock -divide_by 4` XDC command, which mathematically bound the two structural trees, entirely silencing trace exceptions.", 1)
    ])

    add_slide("Physical BRAM Inference Hurdles (REQP-1839 / 1840)", [
        "The Issue: Block RAM Addressing Design Rule Checks.",
        ("The core processor originally implemented standard 'Asynchronous Reset' registers `always @(posedge clk or negedge rst_n)` throughout the pipeline registers driving RAM inputs.", 1),
        ("Xilinx BRAM hardware macro cells physically do not support asynchronous reset pathways on their internal address registers.", 1),
        ("Vivado alerts that continuing will force the BRAM inferences into vast networks of inefficient, high-latency LUT logic.", 1)
    ], ACCENT_RED)

    add_slide("The BRAM Synchronization Protocol Fix", [
        "The Resolution Strategy: Total Synchronous Reworking.",
        ("Architectural review identified all combinatorial and sequential pathways feeding critical data boundaries.", 1),
        ("Refactored all primary logic cells throughout `core.v` and `shared_data_mem.v` to utilize exclusively 'Synchronous Resets', asserting `always @(posedge clk)` paradigms globally.", 1),
        "Outcomes:",
        ("1. Total elimination of structural DRC corruption warnings.", 1),
        ("2. Perfect logic absorption into dedicated RAM macros.", 1),
        ("3. Significant conservation of physical logic area and dynamic power dissipation.", 1)
    ], ACCENT_GREEN)

    add_slide("I/O False Path Exemptions (TIMING-16)", [
        "The Setup Timing Challenge:",
        ("Vivado timing static analysis treats every individual input and output port identically, fighting strictly to enforce a 10.0ns launch-to-capture path even traversing across sluggish external PCB copper logic.", 1),
        ("This predictably caused major negative slack failure tracking directly to the visual 7-segment and LED components.", 1),
        "The Engineering Deduction:",
        ("Status LEDs are pure visual diagnostic tools. The standard human perceptible visual refresh rate is roughly an order of milliseconds.", 1),
        ("Applying strict 10 nanosecond sub-cycle constraint tolerances to a multi-millisecond visual system is computationally illogical.", 1),
        ("Resolution: Applied `set_false_path` XDC commands strictly to all visual LED and UART components, fully absolving the hardware router and closing all outstanding timing loop failures.", 1)
    ])

    add_slide("Conclusion and Strategic Impact", [
        "Project Milestones Validated:",
        ("1. Implemented a fully structural Quad-Core RV32IM multi-processor system.", 1),
        ("2. Demonstrated continuous hardware tracking of sub-cycle combinational metrics.", 1),
        ("3. Verified cycle-accurate, software-transparent, adaptive data redirection mitigating physical threshold variation.", 1),
        ("4. Maintained continuous IPC maximums mathematically verified by hardware.", 1),
        ("5. Achieved pure physical synthesis closure on commercial FPGA tooling.", 1),
        "The architecture offers a scalable paradigm for long-lifetime, high-reliability commercial datacenters fighting silicon degradation thresholds."
    ])

    add_slide("Questions and Technical Discussion", [
        "Floor open for structural, analytical, or architectural inquiries:",
        "",
        "- RV32IM Instruction Decode methodologies.",
        "- Multiplicative hardware mapping (DSP48E1 implementation specifics).",
        "- Procedural VGA logic vs Framebuffer rendering economics.",
        "- Advanced Xilinx Toolchain Constraints Analysis."
    ], PRIMARY)

    prs.save("D:/Project/Professional_Engineering_Presentation.pptx")
    print("Professional Presentation saved to D:/Project/Professional_Engineering_Presentation.pptx")

if __name__ == '__main__':
    create_professional_presentation()

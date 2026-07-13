from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_master_presentation():
    prs = Presentation()
    
    # Define colors
    PRIMARY = RGBColor(41, 128, 185)    # Blue
    SECONDARY = RGBColor(52, 73, 94)    # Dark Blue/Gray
    ACCENT = RGBColor(231, 76, 60)      # Red
    GREEN = RGBColor(39, 174, 96)       # Green
    
    # Layouts
    title_layout = prs.slide_layouts[0]
    bullet_layout = prs.slide_layouts[1]
    
    def add_title(title_text, subtitle_text):
        slide = prs.slides.add_slide(title_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        title.text_frame.paragraphs[0].font.bold = True
        subtitle.text = subtitle_text
        return slide

    def add_slide(title_text, content_list):
        slide = prs.slides.add_slide(bullet_layout)
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        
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
    # MODULE 1: INTRODUCTION & CORE PROBLEM (Slides 1-7)
    # =========================================================================
    add_title("Self-Healing Quad-Core RV32IM System", 
              "Master Project Deep Dive: Architecture, Aging, and FPGA Implementation\nA complete 40+ slide breakdown of internal conditions, physics, and routing.")
              
    add_slide("1. The Big Picture: What are we building?", [
        "A complete computer processor built from scratch in Verilog.",
        "It features four independent CPU cores working together (Quad-Core).",
        "It understands the RISC-V ISA (Instruction Set Architecture).",
        "The unique feature: It mathematically heals its own silicon degradation in real-time.",
        "Instead of crashing or slowing down when it gets old, it dynamically re-routes its own physical electricity to bypass the damaged areas."
    ])

    add_slide("2. Why do processors fail? The Physics", [
        "Transistors are microscopic electrical switches. They are not perfect.",
        "NBTI (Negative Bias Temperature Instability):",
        ("When a transistor is constantly held at a high voltage and high temperature, electrical charge gets permanently trapped in its silicon dioxide layer.", 1),
        ("This trapped charge physically prevents the transistor from turning on as quickly as it used to.", 1),
        ("Over 5 to 10 years, a switch that used to take 1 nanosecond to flip might now take 1.5 nanoseconds.", 1),
        "This is called 'Aging Delay'. It is inevitable in all modern electronics."
    ])

    add_slide("3. What is 'Failure' in Digital Logic?", [
        "Digital systems run on a strict heartbeat called a Clock.",
        "Our processor's clock runs at 100 MHz.",
        ("100,000,000 ticks per second means every tick is exactly 10 nanoseconds long.", 1),
        "Setup Time Requirements:",
        ("If the CPU asks for '2+2', the electrical signal must physically travel through the copper wires, do the math, and arrive at the 'Answer Box' (Register) BEFORE the 10ns clock ticks.", 1),
        ("If the answer arrives at 10.1 nanoseconds because the silicon aged, the clock captures garbage data (a 0 instead of a 1).", 1),
        ("This is a Setup Violation. The computer crashes.", 1)
    ])

    add_slide("4. Traditional Solutions vs Our Solution", [
        "The Industry Standard (Traditional):",
        ("Guardbanding: Manufacturers sell the chip at 3 GHz, even though it can run at 4 GHz when new. They leave a 1 GHz 'margin' so when it slows down over 10 years, it doesn't crash.", 1),
        ("Clock Throttling: When the chip detects it's getting old, it slows its own clock down. Your phone gets permanently slower.", 1),
        "Our Solution (Adaptive Self-Healing):",
        ("We run the chip at maximum speed with zero built-in margin.", 1),
        ("If a specific part gets too old, we instantly switch off that microscopic part and route the signal to a spare 'Assist' part.", 1),
        ("The overall clock speed never drops. Performance remains 100%.", 1)
    ])

    add_slide("5. What is RISC-V?", [
        "RISC-V is an open-source instruction set.",
        "Think of an Instruction Set Architecture (ISA) like a dictionary. It defines the exact binary words (0s and 1s) the hardware must understand.",
        "Why RV32IM?",
        ("RV: RISC-V.", 1),
        ("32: It processes 32-bit numbers at a time.", 1),
        ("I: The 'Integer' base set (Add, Subtract, Load, Store).", 1),
        ("M: The 'Multiply' extension. We built custom multipliers using the FPGA's physical DSP slices to do math in hardware rather than software.", 1),
        "Choosing RISC-V proves our concept works on a standard that companies like Google, Qualcomm, and Apple use."
    ])

    add_slide("6. Overall System Block Diagram", [
        "The complete system on the FPGA chip consists of:",
        ("4 x RV32IM CPU Cores (The brains)", 1),
        ("4 x Private Instruction Memories (The code books)", 1),
        ("1 x Shared Data Memory (The common scratchpad)", 1),
        ("1 x Guardband Compensation Network per core (The healers)", 1),
        ("1 x Performance Monitor (The accountant counting the speed)", 1),
        ("1 x VGA Visualizer (The graphical dashboard renderer)", 1),
        "All of this runs perfectly in parallel, driven by a 100MHz physical oscillator."
    ])

    # =========================================================================
    # MODULE 2: PIPELINE DEEP DIVE (Slides 8-15)
    # =========================================================================
    add_slide("7. Pipelining: The Assembly Line Concept", [
        "A CPU fetches code, decodes it, does math, and saves the answer.",
        "If you do all 4 steps in one clock cycle, the cycle must be very long (e.g., 40ns). The CPU becomes incredibly slow (25 MHz).",
        "Pipelining:",
        ("We slice the CPU into 7 separate stages.", 1),
        ("Each stage takes exactly 10ns.", 1),
        ("While Stage 7 is finishing Instruction 1, Stage 6 is working on Instruction 2, and Stage 1 is starting Instruction 7.", 1),
        ("This allows the clock to run at 100 MHz because the workload is divided into tiny pieces.", 1)
    ])

    add_slide("8. Stage 1: IF1 (Instruction Fetch 1)", [
        "Job: Calculate 'Where am I going?'",
        "The Program Counter (PC) register holds the current address of the code we are running.",
        "In IF1, the CPU takes the PC and simply routes it into the Instruction Memory's address port.",
        "It also calculates PC + 4 to prepare for the next instruction (since RV32 instructions are 4 bytes long).",
        "Internal Condition: 'always @(posedge clk)' updates the PC constantly unless the pipeline is stalled."
    ])

    add_slide("9. Stage 2: IF2 (Instruction Fetch 2)", [
        "Job: 'Wait for the RAM to answer.'",
        "Physical memory is not instantaneous. We use Xilinx Block RAMs (BRAM), which have exactly a 1-clock-cycle read latency.",
        "Because we asked for the data in IF1, we must wait empty-handed until IF2 for the memory to physically output the 32-bit binary instruction.",
        "The instruction (e.g., 32'h00108133) is captured into a register at the end of IF2.",
        "Why two Fetch stages? Because hiding the RAM's physical delay allows us to keep the 100MHz clock speed."
    ])

    add_slide("10. Stage 3: ID (Instruction Decode)", [
        "Job: 'Translate the Binary.'",
        "The CPU cuts the 32-bit word into specific pieces based on the RISC-V manual.",
        ("Bits [6:0] are the Opcode (Is this an ADD? A STORE?)", 1),
        ("Bits [11:7] are the Destination Register (rd).", 1),
        ("Bits [19:15] and [24:20] are the Source Registers (rs1, rs2).", 1),
        "The ID stage also physically reads the internal Register File (the 32 ultra-fast internal memory slots) to get the actual numbers we want to do math on.",
        "Immediate values (hardcoded numbers like '+5') are physically extracted and sign-extended here."
    ])

    add_slide("11. Stage 4: EX1 (Execute 1) - The Danger Zone", [
        "Job: 'Start the Math.'",
        "This is where the magic happens. The numbers from ID are fed into the ALU (Arithmetic Logic Unit).",
        "The ALU consists of thousands of logic gates (adders, shifters, XORs).",
        "Because electricity has to physically cascade through thousands of gates to calculate a 32-bit addition, the EX stage has the LONGEST WIRE PATH in the entire chip.",
        "This is our Vulnerability Point. Because the path is so long, an aged, slow transistor here will cause the signal to arrive too late for the next clock tick.",
        "In our project, we deliberately intercept the output of EX1 to run it through our Aging/Healing modules."
    ])

    add_slide("12. Stage 5: EX2 (Execute 2) - Capturing the Answer", [
        "Job: 'Catch the Math.'",
        "Since the EX1 math is so long, we give it a full clock cycle. At the end of that cycle, EX2 snaps shut, capturing whatever electrical state is present.",
        ("If the chip is healthy, the math finished by 8ns, and EX2 captures the correct answer at 10ns.", 1),
        ("If the chip is severely aged, the math is still calculating at 10ns. EX2 captures a corrupt half-finished bitwise voltage.", 1),
        "In our Self-Healing design, the EX2 register doesn't just listen to the raw ALU; it listens to the Guardband Controller, ensuring it only captures cleansed, verified data."
    ])

    add_slide("13. Stage 6: MEM (Memory Access)", [
        "Job: 'Talk to the outside world.'",
        "Not all instructions do math. A 'STORE' instruction takes data and puts it into the main Shared Data RAM.",
        "A 'LOAD' instruction takes data from the RAM and brings it into the CPU.",
        "In the MEM stage, the EX2 result (which is treated as a memory address) is blasted out to the `shared_data_mem.v` controller.",
        "If it is an ADD instruction, the MEM stage does absolutely nothing (it just passes the answer forward)."
    ])

    add_slide("14. Stage 7: WB (Write Back)", [
        "Job: 'Save the Work.'",
        "The final answer—whether it came from the ALU (EX2) or from the RAM (MEM)—is taken and driven deep back into the CPU's internal Register File.",
        "This officially 'Retires' the instruction.",
        "Once written back, the software state is permanently updated.",
        "We tap a wire off this exact stage named `inst_retired`. Every time this wire pulses, our Performance Monitor counts 1 completed instruction. This is how we prove the IPC."
    ])

    # =========================================================================
    # MODULE 3: MEMORY & SYNTHESIS (Slides 15-20)
    # =========================================================================
    add_slide("15. The Memory Challenge: BRAM vs LUTs", [
        "FPGA chips have two ways to store memory:",
        ("1. Look-Up Tables (LUTs): The generic fabric gates. Using these for RAM creates a massive spiderweb of wires across the chip. Very slow, burns huge power.", 1),
        ("2. Block RAM (BRAM): Solid, dedicated silicon blocks built perfectly for memory.", 1),
        "Our quad-core system needs 4x Instruction RAM and 1x Shared Data RAM.",
        "We had to strictly code our Verilog arrays (e.g. `reg [31:0] mem [0:1023]`) to force Vivado to use physical BRAM.",
        "If you violate BRAM physical rules, Vivado silently builds it out of LUTs, spiking power consumption to 60+ Watts and crashing the routing."
    ])

    add_slide("16. Fixing the BRAM Reset DRC (REQP-1839)", [
        "The Error: During synthesis, Vivado threw 40 'Critical' Design Rule Checks.",
        "The Cause:",
        ("Our CPU registers used 'Asynchronous Resets' -> always @(posedge clk or negedge rst_n).", 1),
        ("Physical Xilinx BRAMs absolutely do not have an asynchronous reset wire attached to their address pins.", 1),
        ("Vivado warned us that it was 'faking' the behavior using extra logic, risking massive data corruption.", 1),
        "The Fix:",
        ("We refactored EVERY SINGLE PIPELINE STAGE in `core.v` to use 'Synchronous Resets' -> always @(posedge clk).", 1),
        ("This allowed a flawless 1-to-1 mapping into physical silicon. 0 Errors." ,1)
    ])

    add_slide("17. Private vs Shared Memory", [
        "Instruction Memory (Private):",
        ("Each core has its own `instr_mem.v`. They never fight over code.", 1),
        ("They are pre-loaded via $readmemh with default instructions.", 1),
        "Data Memory (Shared):",
        ("All 4 cores share `shared_data_mem.v`. If Core 0 writes a variable, Core 3 can read it.", 1),
        ("This is incredibly dangerous. If Core 1 and Core 2 both try to write at 100MHz to address 0x0A, the memory explodes electrically.", 1),
        ("We need an Arbiter." ,1)
    ])

    add_slide("18. The Arbiter: Round-Robin in Hardware", [
        "Inside `shared_data_mem.v` is a cyclical state machine checking all 4 cores constantly.",
        "Internal Condition:",
        ("State 00: Check if Core 0 `req` is high. If yes, map Core 0 inputs to the BRAM.", 1),
        ("State 01: Check Core 1.", 1),
        ("It shifts focus every single clock cycle.", 1),
        "Why Round-Robin?",
        ("It is perfectly fair. No core can 'starve' the others.", 1),
        ("If all 4 cores beg for memory, they each get a slice exactly 25% of the time.", 1),
        ("This structural control entirely eliminated the need for external DDR RAM, keeping the project 100% inside the FPGA logic." ,1)
    ])

    # =========================================================================
    # MODULE 4: THE SELF-HEALING ENGINE (Slides 21-28)
    # =========================================================================
    add_slide("19. Synthesizing Time: aging_model.v", [
        "How do you test a 10-year physical aging problem on an FPGA you just turned on?",
        "You build a synthetic injector.",
        "`aging_model.v` physically snaps between the EX1 output and the EX2 input.",
        "When the user throws the physical toggle switch (`sw_aging_en`) on the Nexys board:",
        ("The module literally chains logic gates together to purposely slow the electrical signal down by nanoseconds.", 1),
        ("We simulate massive Transistor Threshold shifting instantly.", 1),
        ("The ALU result now arrives critically late.", 1)
    ])

    add_slide("20. The Canary: replica_delay_monitor.v", [
        "To 'heal' before crashing, you must know a crash is coming.",
        "The Replica Delay Monitor is a shadow circuit.",
        "It mimics the ALU logic path, but it is electrically designed to be EXACTLY 5% slower than the main path.",
        "As the whole chip ages, the Replica path will violate the 10ns clock while the main ALU still has a tiny shred of safety margin left.",
        "When the Replica fails, it throws a digital flag (`margin_warning = 1`).",
        "This is advanced predictive silicon telemetry."
    ])

    add_slide("21. The Clean Path: assist_alu.v", [
        "If the main ALU is permanently degraded, we need somewhere else to do the math.",
        "`assist_alu.v` is an entirely separate block of addition/subtraction logic.",
        "Crucially, it is physically partitioned and power-gated when not in use.",
        "Because it has not been calculating intensely for 10 years, its transistors are fresh. It can easily beat the 10ns clock limit.",
        "It sits dormant, waiting for a crisis."
    ])

    add_slide("22. The Brain: guardband_controller.v", [
        "The Guardband Controller watches the `margin_warning` flag from the Canary.",
        "Internal Decision Matrix:",
        ("If `margin_warning == 0`: Take the output of the main ALU and feed it to EX2.", 1),
        ("If `margin_warning == 1` continuously for 16 clock cycles (debouncing noise):", 1),
        ("   Activate `compensation_active = 1`", 1),
        ("   Physically cut the wire coming from the Main ALU.", 1),
        ("   Splice in the wire coming from the pristine `assist_alu.v`.", 1),
        "It performs a live heart transplant on the CPU without powering down."
    ])

    add_slide("23. Cycle-Accurate Preservation", [
        "Why is this specific pipeline routing so remarkable?",
        "Normally, an error means triggering an Interrupt. An interrupt forces the CPU to stop, flush 7 stages of instructions into the trash, save state to RAM, and restart.",
        "That costs hundreds of clock cycles per error. The phone freezes.",
        "Our Guardband Controller routes the logic *combinationally* entirely inside the 10ns window.",
        "The EX2 stage simply captures the answer from the 'Assist' wire instead of the 'Main' wire at exactly the same 10ns tick.",
        "Zero flushes. Zero dropped cycles. Complete transparency."
    ])

    # =========================================================================
    # MODULE 5: PROVING IT WORKS - TELEMETRY (Slides 29-33)
    # =========================================================================
    add_slide("24. The Accountant: perf_monitor.v", [
        "We can claim 'Zero dropped cycles' all day, but we need mathematical proof.",
        "The Performance Monitor taps the `inst_retired` wire from Stage 7 across all 4 cores.",
        "It counts how many instructions succeed every clock cycle.",
        "Instructions Per Cycle (IPC) = Retired / Total Clocks.",
        "If a processor stalls or flushes, the retired count pauses, and IPC mathematically drops below 1.0.",
        "Our monitor proves in hardware that the IPC stays perfectly flat during the trauma of the delay injection."
    ])

    add_slide("25. Mathematical Constraints in Hardware", [
        "To calculate IPC, we need division (Retired / Cycles).",
        "Hardware Division is extremely slow. It takes 30+ nanoseconds physically, meaning it violates our 10ns clock rule immediately.",
        "Our Engineering Solution:",
        ("Instead of dividing by a random number (e.g., 4000), we explicitly enforce a sample window of 4096 cycles (a power of 2).", 1),
        ("In binary, dividing by 4096 is just bit-shifting the number right by 12 spaces (`>> 12`).", 1),
        ("Bit-shifting takes exactly 0 nanoseconds (it is just moving a wire over).", 1),
        ("This allowed the Performance monitor to synthesize perfectly into the 100MHz domain." ,1)
    ])

    add_slide("26. VGA Controller Basics: vga_controller.v", [
        "We needed to display the IPC and Aging data to the user via a monitor.",
        "We targeted standard 640x480 resolution at 60 Frames Per Second.",
        "The VGA Standard requires a highly specific 'Pixel Clock' of 25.175 MHz.",
        "Since our board has a 100MHz clock, we divided it by 4 (25 MHz).",
        ("We built horizontal and vertical counters. They track the exact electron beam scanning across the monitor line by line.", 1),
        ("When the counters reach the 'Front Porch' or 'Sync Pulse', we toggle the physical HSYNC and VSYNC pins to keep the monitor aligned.", 1)
    ])

    add_slide("27. The Dashboard: Drawing without Memory", [
        "Standard computers use a 'Frame Buffer' (a massive RAM holding the color of every single pixel).",
        "At 640x480, a framebuffer requires over 1 Megabyte of BRAM. The Artix-7 chip does not have that much.",
        "Our Engineering Solution (vga_dashboard.v):",
        ("We draw geometrically using mathematical logic, not memory.", 1),
        ("Is the electron beam between pixel X=100 and X=200 AND Y=50 and Y=100? If True, output Green voltage.", 1),
        ("This means the entire UI (the core boxes, the text, the dynamic bar graphs representing IPC and Aging) are rendered procedurally on the fly at exactly 25MHz.", 1),
        ("This uses literally 0 Bytes of RAM." ,1)
    ])

    # =========================================================================
    # MODULE 6: PHYSICAL CLOSURE & BASELINE COMPARISON (Slides 34-42)
    # =========================================================================
    add_slide("28. Physical Copper: The XDC File", [
        "The Xilinx Design Constraints (XDC) file bridges our virtual Verilog to the physical Nexys A7 board.",
        "It defines which physical metal pin maps to which Verilog wire (e.g., Pin E3 is the 100MHz oscillator).",
        "Beyond mapping, it enforces strict Physical Rules that Vivado must obey when melting the bitstream.",
        "We spent immense engineering effort optimizing this file to achieve 'Zero Warnings'."
    ])

    add_slide("29. Closing DRCs: Voltage and Configs", [
        "CFGBVS-1 Warning Resolution:",
        ("Vivado warned us that the logic board's configuration voltage banks were undefined.", 1),
        ("If left undefined, the chip guesses, which can burn out I/O pins.", 1),
        ("We explicitly bound `set_property CONFIG_VOLTAGE 3.3` to guarantee the silicon matched the 3.3V copper traces on the Nexys board perfectly.", 1)
    ])

    add_slide("30. Closing Timing: Dual Clocks (TIMING-17)", [
        "We have two beating hearts: The 100MHz CPU clock and the 25MHz VGA clock.",
        "When data transfers between them, Vivado's physical router panicked because it couldn't guarantee setup times across two asynchronous domains.",
        "Our Solution:",
        ("We used the MSB of a 2-bit counter to divide 100MHz cleanly into 25MHz.", 1),
        ("We then used `create_generated_clock` in the XDC file.", 1),
        ("This officially told Vivado 'These clocks are mathematically locked to each other, you can trace them safely.'", 1),
        ("The routing tools subsequently achieved perfectly positive setup margins." ,1)
    ])

    add_slide("31. Closing I/O: The False Path Exemption", [
        "The final remaining Vivado warning was a -4.0ns failure on the visual LEDs and 7-Segment display.",
        "Why?",
        ("We applied standard 10ns board constraints to every output.", 1),
        ("Vivado struggled to route the physical copper to the LED pins in exactly 10ns.", 1),
        "The Logical Solution:",
        ("LEDs are purely visual. The human eye operates at roughly 10-20 Hz (milliseconds).", 1),
        ("It is physically impossible for a human to perceive if an LED turns on in 10ns vs 15ns.", 1),
        ("We added `set_false_path -to [get_ports {anode[*] cathode[*]}]`", 1),
        ("This absolves the router from fighting an impossible constraint on a non-critical pin, cementing the design as fundamentally synthesized flawlessly.", 1)
    ])

    add_slide("32. The Scientific Method: A Control Group", [
        "In physics and engineering, a solution is meaningless if you have nothing to compare it against.",
        "To prove the Self-Healing architecture mattered, we cloned the entire quad-core project.",
        "We created the 'Baseline Uncompensated Processor'.",
        "It lives in a separate Verilog environment with identical clock speeds and memory.",
        "The only difference? We completely deleted the Replica Monitor, the Assist ALU, and the Guardband logic."
    ])

    add_slide("33. Baseline Attrition: Under Load", [
        "When we flip the identical Aging Switch on the Baseline Processor:",
        "The `aging_model.v` injects the delay. The math arrives at 10.1ns instead of 9ns.",
        "Without a Canary or a Rescue path, the EX2 register captures literal garbage data.",
        "To prevent catastrophic binary corruption, the baseline core detects the timing violation and purposely 'Drops the Valid bit'.",
        "It legally throws the instruction into the trash."
    ])

    add_slide("34. The Stalling Waterfall", [
        "As the baseline throws the instruction away, that instruction never reaches the Write Back (WB) stage.",
        "The `inst_retired` wire stops pulsing.",
        "The Performance Monitor registers 0 retired instructions.",
        "The IPC mathematical calculation cascades toward 0.00.",
        "The processor physically stalls out under the thermal/aging load. It is dead in the water."
    ])

    add_slide("35. Visual Proof on the Dashboard", [
        "If you look at the VGA Dashboard for the Baseline Processor:",
        ("The 'Core Active' boxes remain static, unable to route to green assist paths.", 1),
        ("The System IPC Bar Graph physically visually plummets on the monitor screen in real-time.", 1),
        ("The 7-Segment Hex readouts show dropped throughput.", 1),
        "This provides undeniable, visual proof of what an aging processor looks like when it fails."
    ])

    add_slide("36. Visual Proof vs Self-Healing", [
        "If you boot the Main Self-Healing bitstream and flip the exact same switch:",
        ("The 'Core Active' boxes immediately light up GREEN, indicating the Guardband detected the failure and hot-swapped the ALUs.", 1),
        ("The System IPC Bar Graph remains PERFECTLY pegged at maximum.", 1),
        ("The Performance Monitor mathematically guarantees the pipeline didn't drop a single sequence.", 1),
        "The difference between the two systems on the same FPGA validates the core thesis of the research."
    ])

    add_slide("37. Architecture Impact on PPA", [
        "PPA stands for Power, Performance, and Area. The Holy Trinity of Chip Design.",
        "Performance: Maintained exactly at the theoretical maximum. (Win)",
        "Power: Since we didn't use wasteful LUT RAMs, and pipeline flushes are avoided, dynamic power remains stable. (Win)",
        "Area: We did spend extra transistors to build the Assist ALU and the Replica. This is the trade-off. We sacrificed roughly 5-10% more chip area to guarantee 100% eternal uptime.",
        "In mission-critical systems (Satellites, Data Centers), that area trade-off is absolutely worth it."
    ])

    add_slide("38. Summary of Verilog Innovations", [
        "1. Real-Time Hardware Aging Emulation.",
        "2. Sub-Cycle Predictive Failure Telemetry (The Replica).",
        "3. Live Hardware Execution Path Hot-Swapping.",
        "4. Non-Framebuffer Mathematical GUI Rendering.",
        "5. Pure Synchronous BRAM Structural Mapping.",
        "6. Division by Bit-Shifting for Nanosecond Profiling."
    ])

    add_slide("39. Final Project Status", [
        "Verilog RTL Codebase: Written from zero.",
        "Functional Simulation: Passed.",
        "Hardware Resource Mapping: Passed.",
        "Timing and Slack Validation (100MHz/10ns): Passed. (WNS perfectly positive after XDC constraints).",
        "Bitstream Generation: Cleared. Ready to hit the physical Nexys A7 FPGA copper."
    ])

    add_slide("40. Conclusion", [
        "We successfully designed, built, and physically constrained a cutting-edge processor resilience technique.",
        "It acts as a complete blueprint for how next-generation commercial CPUs might combat the slowing physics of Moore's Law and silicon degradation over 10+ year lifespans.",
        "",
        "End of Presentation."
    ])

    add_slide("41. Questions?", [
        "We are now opening the floor to any technical questions regarding:",
        "- The 7-Stage RV32IM Pipeline",
        "- The Delay Injection Mechanics",
        "- The Guardband Timing Limits",
        "- The Xilinx Artix-7 Board Constraints and Constraints Overrides",
        "Thank you for attending."
    ])

    prs.save("D:/Project/Master_Detailed_Project_Presentation.pptx")
    print("Master Presentation saved to D:/Project/Master_Detailed_Project_Presentation.pptx")

if __name__ == '__main__':
    create_master_presentation()

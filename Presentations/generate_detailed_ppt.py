from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_detailed_presentation():
    prs = Presentation()
    
    # -------------------------------------------------------------
    # Define Colors and Styles
    # -------------------------------------------------------------
    PRIMARY = RGBColor(41, 128, 185)    # Blue
    SECONDARY = RGBColor(52, 73, 94)    # Dark Blue/Gray
    ACCENT_RED = RGBColor(231, 76, 60)  # Red for aging/danger
    ACCENT_GREEN = RGBColor(39, 174, 96)# Green for success/healing
    WHITE = RGBColor(255, 255, 255)
    
    # Pre-fetch layouts
    title_layout = prs.slide_layouts[0]
    bullet_layout = prs.slide_layouts[1]
    two_content_layout = prs.slide_layouts[3]
    blank_layout = prs.slide_layouts[6]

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

    def add_content_slide(title_text, bullet_points, highlight_word=None):
        slide = prs.slides.add_slide(bullet_layout)
        title = slide.shapes.title
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        
        tf = slide.placeholders[1].text_frame
        for i, pt in enumerate(bullet_points):
            if type(pt) == tuple:
                text, level = pt
            else:
                text, level = pt, 0
                
            if i == 0:
                p = tf.paragraphs[0]
                p.text = text
            else:
                p = tf.add_paragraph()
                p.text = text
                p.level = level
                
        return slide

    def add_definition_slide(term, acronym, definition, importance):
        slide = prs.slides.add_slide(two_content_layout)
        title = slide.shapes.title
        title.text = f"Concept Definition: {term} ({acronym})"
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        
        left_tf = slide.placeholders[1].text_frame
        left_tf.text = "What is it?"
        p = left_tf.add_paragraph()
        p.text = definition
        p.level = 1
        
        right_tf = slide.placeholders[2].text_frame
        right_tf.text = "Why is it important to our project?"
        p = right_tf.add_paragraph()
        p.text = importance
        p.level = 1
        return slide

    # -------------------------------------------------------------
    # Section 1: Introduction & Basics
    # -------------------------------------------------------------
    add_title_slide(
        "Self-Healing Quad-Core RISC-V Processor",
        "A Comprehensive Deep Dive from Basic Concepts to FPGA Implementation\n\nUnderstand Every Block, Every Decision, Every Wire."
    )

    add_definition_slide(
        "Arithmetic Logic Unit", "ALU",
        "The digital circuit that performs arithmetic (addition, subtraction) and logical (AND, OR) operations. It is the 'calculator' heart of the CPU.",
        "In our processor, the ALU is where instructions are actually executed. It is the most complex logic block, meaning it has the longest electronic wires. This makes it the MOST vulnerable part of the chip to aging and delay."
    )

    add_definition_slide(
        "RISC-V Architecture", "RV32IM",
        "An open-standard Instruction Set Architecture (ISA) that defines how software talks to the hardware. '32' means 32-bit. 'I' means integer math. 'M' means hardware multiplication.",
        "We chose RV32IM because it is modern, open-source, and highly relevant in industry. Building a Quad-Core system proves our self-healing design scales to real-world, commercial-grade processor architectures."
    )
    
    add_content_slide("What is a Pipeline?", [
        "Imagine an automobile assembly line. Instead of building one car from start to finish before starting the next, you break the job into stages.",
        "Our Processor uses a 7-Stage Pipeline:",
        ("1. IF1 (Instruction Fetch 1): Ask memory for the next code.", 1),
        ("2. IF2 (Instruction Fetch 2): Receive the code from memory.", 1),
        ("3. ID (Instruction Decode): Figure out what the code means (e.g., 'Add x1 and x2').", 1),
        ("4. EX1 (Execute 1): Send the numbers into the ALU.", 1),
        ("5. EX2 (Execute 2): Capture the answer from the ALU.", 1),
        ("6. MEM (Memory Access): Save or load data from the RAM.", 1),
        ("7. WB (Write Back): Save the final answer back into the CPU registers.", 1),
        "Why 7 Stages? It breaks the work into smaller chunks, allowing the clock to tick much faster (100 Megahertz) because each step does less work per cycle."
    ])

    # -------------------------------------------------------------
    # Section 2: The Problem - Silicon Aging
    # -------------------------------------------------------------
    add_title_slide("The Problem: Silicon Degradation", "Why do chips fail over time?")

    add_definition_slide(
        "Negative Bias Temperature Instability", "NBTI",
        "A physical wear-out mechanism in silicon transistors. Over years of high temperature and high voltage use, trapped charges build up inside the microscopic transistors.",
        "NBTI causes the transistors to switch ON and OFF slower and slower. Because our EX1 -> EX2 ALU path is already the longest wire in the chip, this slow-down eventually causes the math result to arrive too late to be captured by the clock."
    )

    add_content_slide("The Consequence of Delay", [
        "In a digital system, everything is governed by a rhythmic Clock (e.g., ticking every 10 nanoseconds).",
        "The Setup Violation (Delay Failure):",
        ("If the ALU normally takes 8 nanoseconds to calculate 2+2, it safely beats the 10ns clock tick.", 1),
        ("If 10 years of NBTI aging slows those transistors down by 3 nanoseconds, the ALU now takes 11 nanoseconds.", 1),
        ("The EX2 register snaps shut at exactly 10ns, capturing garbage data instead of '4'.", 1),
        "The Traditional Solution (Bad):",
        ("Throttle the clock speed down (make the clock tick every 15ns). This slows down the entire computer.", 1),
        ("Flush the pipeline and re-calculate. This wastes massive amounts of power and time.", 1),
        "Our Project's Goal: Fix this without dropping speed or flushing the pipeline (Constant IPC)."
    ])

    # -------------------------------------------------------------
    # Section 3: The Project Solution - Core Modules
    # -------------------------------------------------------------
    add_title_slide("The Solution: Adaptive Self-Healing", "How we detect and route around physical damage.")
    
    add_content_slide("Module Breakdown: The Aging Network", [
        "We built three custom Verilog modules to implement the self-healing process:",
        ("1. aging_model.v (The Threat Generator)", 1),
        ("2. replica_delay_monitor.v (The Canary in the Coal Mine)", 1),
        ("3. assist_alu.v & guardband_controller.v (The Rescue Team)", 1)
    ])

    add_content_slide("1. The Aging Model (aging_model.v)", [
        "What it is: A module that artificially injects physical propagation delay into the processor's Execute stage.",
        "How it works:",
        ("It intercepts the wires between EX1 and EX2.", 1),
        ("We tied it to a physical switch on the FPGA board (sw_aging_en).", 1),
        ("When flipped, it simulates decades of silicon NBTI by purposely delaying the ALU result until it violates the 10ns clock.", 1),
        "Justification: We can't wait 10 years for our FPGA to break naturally. We had to build a controllable, synthetic delay injector to prove our healing circuit works on demand."
    ])

    add_content_slide("2. The Shadow Monitor (replica_delay_monitor.v)", [
        "What it is: A parallel diagnostic circuit running right next to the main ALU.",
        "How it works:",
        ("It has its own registers that are intentionally designed to be SLIGHTLY SLOWER than the main CPU.", 1),
        ("As aging slows down the whole chip, this 'Replica' path will fail its timing threshold BEFORE the main ALU fails.", 1),
        "Justification: This is the 'Canary in the Coal Mine'. By predicting failure milliseconds before it actually corrupts the main software execution, we can take action without ever losing a real calculation."
    ])
    
    add_content_slide("3. The Rescue Team (assist_alu.v & guardband_controller.v)", [
        "What is assist_alu.v?",
        ("A pristine, lightweight, parallel execute block that sits dormant next to the main ALU.", 1),
        "What is guardband_controller.v?",
        ("The 'brain' that watches the Replica Monitor. When the Monitor screams 'We are about to fail!', the Guardband Controller throws a digital switch.", 1),
        ("It instantly routes all future math into the pristine Assist ALU instead of the damaged main ALU.", 1),
        "Justification: By seamlessly routing logic into a parallel, un-aged block, the processor never drops a clock cycle. The software running on the processor has no idea the hardware beneath it just physically bypassed a failing transistor array."
    ])

    # -------------------------------------------------------------
    # Section 4: Memory Architecture
    # -------------------------------------------------------------
    add_title_slide("Memory Architecture", "Feeding the Quad-Core Beast")

    add_definition_slide(
        "Block RAM", "BRAM",
        "Dedicated, physically etched memory blocks scattered across a Xilinx FPGA chip. They are incredibly fast, localized hard-silicon RAM.",
        "If you write bad Verilog, the synthesizer will try to build memory out of thousands of tiny logic gates (LUTs). This eats massive space and burns huge power. We carefully coded our memory to map directly to physical BRAMs, keeping the chip cool and efficient."
    )

    add_content_slide("Shared Data Memory (shared_data_mem.v)", [
        "What it is: A central 4-Kilobyte Data RAM shared by all 4 CPU Cores.",
        "The Problem: What happens if Core 1 and Core 3 try to write to memory at the exact same nanosecond? Data corruption.",
        "The Solution: Round-Robin Arbitration.",
        ("A structural loop that rapidly checks Core 0, then 1, then 2, then 3.", 1),
        ("If a core wants to write, it gets access. The others have to wait one cycle.", 1),
        "Justification: By writing our own internal arbiter, we eliminated the need for complex external DDR memory controllers (MIGs). This keeps the design entirely self-contained, lightweight, and incredibly fast."
    ])

    # -------------------------------------------------------------
    # Section 5: Visualization & Telemetry
    # -------------------------------------------------------------
    add_title_slide("Visualization Engine", "Seeing the Invisible")

    add_definition_slide(
        "Instructions Per Cycle", "IPC",
        "The ultimate metric of processor performance. A perfect single-issue processor retires exactly 1.0 instructions every single clock cycle.",
        "Our system’s entire goal is to prove that during catastrophic aging, the IPC stays perfectly glued to 1.0 (no stalling, no pipeline flushes). The performance monitor tracks this natively in hardware."
    )

    add_content_slide("The Performance Monitor (perf_monitor.v)", [
        "What it is: A hardware accounting module.",
        "How it works:",
        ("Every time the WB (Write Back) stage finishes an instruction, it pulses a wire.", 1),
        ("The monitor counts these pulses over a 4096-cycle window (using lightning-fast bit-shifts instead of slow division).", 1),
        ("It calculates the exact real-time IPC and feeds it to the displays.", 1),
        "Justification: Software-based benchmarking is slow and alters the CPU state. A dedicated hardware monitor provides absolute, cycle-accurate, undeniable proof of our processor's efficiency."
    ])

    add_content_slide("The VGA Dashboard (vga_dashboard.v)", [
        "What it is: A 640x480 pixel hardware-driven graphical display.",
        "How it works:",
        ("It DOES NOT use a framebuffer (which would waste millions of memory bits).", 1),
        ("It natively calculates pixels mathematically on the fly (e.g., 'If X is between 100 and 200, draw green').", 1),
        "What it shows:",
        ("Four visual 'Cores'. As they age, they turn yellow. As they heal, they turn green.", 1),
        ("A real-time bar graph of the Average Chip Aging %.", 1),
        ("A real-time bar graph of the System IPC.", 1),
        "Justification: A live, 60fps hardware-generated dashboard proves to anyone instantly that the complex internal switching is working flawlessly."
    ])

    # -------------------------------------------------------------
    # Section 6: The FPGA Constraints & Fixes
    # -------------------------------------------------------------
    add_title_slide("Physical Synthesis & Xilinx DRCs", "Bridging the gap between Verilog and Physical Silicon.")
    
    add_content_slide("What is an XDC file? (artix7_constraints.xdc)", [
        "Verilog describes LOGIC. But the FPGA is a physical chip. The XDC file maps the logic to the actual copper pins on the board.",
        "Key Fixes We Implemented to Achieve 0 Warnings:",
        ("1. CFGBVS & CONFIG_VOLTAGE: We explicitly told Vivado the board uses 3.3 Volts. This prevents catastrophic I/O burnout.", 1),
        ("2. Generated Clocks: The VGA runs at 25MHz while the CPU runs at 100MHz. We built a hardware trace (create_generated_clock) so Vivado understands exactly how they sync up.", 1),
        ("3. Visual 'False Paths': We told Vivado to stop trying to precisely time the LED wires to 10 nanoseconds, since human eyes are millions of times slower. This instantly solved all timing violations.", 1)
    ])

    add_content_slide("The Synchronous Reset BRAM Fix", [
        "The Error: Vivado was screaming about REQP-1839 / REQP-1840.",
        "Why?",
        ("Initially, our CPU registers used Asynchronous Resets: if(!rst_n).", 1),
        ("Xilinx Block RAM physically cannot accept asynchronous resets on their address pins. Trying to force it corrupts data.", 1),
        "Our Fix:",
        ("We rewrote the ENTIRE processor pipeline to use exclusively Synchronous Resets: always @(posedge clk).", 1),
        ("This allowed Vivado to slide the registers perfectly into the physical BRAM macros, completely eliminating the errors and saving massive logic space.", 1)
    ])

    # -------------------------------------------------------------
    # Section 7: The Baseline Proof
    # -------------------------------------------------------------
    add_title_slide("The Baseline Project", "A Scientific Control Group")

    add_content_slide("Proving Our Worth: The Uncompensated Processor", [
        "In science, a solution means nothing without a control block for comparison.",
        "We built a parallel project named 'riscv_baseline_processor'.",
        "What we removed:",
        ("The Guardband Controller, Assist ALU, and Replica Monitor were entirely deleted.", 1),
        "What happens when we flip the Aging Switch on the Baseline?",
        ("The chip physically suffers. Because it cannot heal, the ALU fails its 10ns limit.", 1),
        ("The pipeline mathematically detects corruption and drops all 'Valid' bits.", 1),
        ("The processor stalls. The VGA Dashboard shows the IPC plummeting to zero.", 1),
        "Justification: By placing these two projects side-by-side on two FPGAs (or sequentially), the observer sees exactly what happens when silicon fails, and exactly how our self-healing design saves the system."
    ])

    # -------------------------------------------------------------
    # Section 8: Conclusion
    # -------------------------------------------------------------
    add_title_slide("Conclusion & Summary", "Project Success")

    add_content_slide("Final Achievements", [
        "1. Functionality: Fully realized a Quad-Core RV32IM architecture in hardware.",
        "2. Innovation: Real-time, cycle-accurate physical bypass of degraded silicon without software penalty or pipeline flushing.",
        "3. Transparency: Complete telemetry tracking via custom VGA engine, hardware IPC calculation, and 7-segment displays.",
        "4. Perfection: 0 Synthesis Warnings. 0 DRC Errors. Perfect BRAM mapping, perfect clock boundaries, and flawless FPGA pin assignments.",
        "",
        "Thank You. Questions?"
    ])

    prs.save("D:/Project/Detailed_Project_Presentation.pptx")
    print("Detailed Presentation saved to D:/Project/Detailed_Project_Presentation.pptx")

if __name__ == '__main__':
    create_detailed_presentation()

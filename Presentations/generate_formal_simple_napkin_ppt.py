from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_formal_simple_napkin_presentation():
    prs = Presentation()
    
    PRIMARY = RGBColor(0, 102, 204)      # Blue
    NAPKIN_PROMPT_COLOR = RGBColor(204, 0, 102) # Pink for Napkin AI image prompts
    
    title_layout = prs.slide_layouts[0]
    bullet_layout = prs.slide_layouts[1]
    
    def add_title_slide(title_text, subtitle_text):
        slide = prs.slides.add_slide(title_layout)
        title = slide.shapes.title
        subtitle = slide.placeholders[1]
        title.text = title_text
        title.text_frame.paragraphs[0].font.color.rgb = PRIMARY
        title.text_frame.paragraphs[0].font.bold = True
        subtitle.text = subtitle_text
        return slide

    def add_slide(title_text, content_list, napkin_prompt=None):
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
            
        if napkin_prompt:
            p = tf.add_paragraph()
            p.text = f"\n[NAPKIN AI IMAGE PLACEHOLDER]\nCategory: {napkin_prompt['category']}\nPrompt: {napkin_prompt['prompt']}"
            p.font.color.rgb = NAPKIN_PROMPT_COLOR
            p.font.bold = True
            p.font.italic = True
            p.font.size = Pt(14)
            
        return slide

    # =========================================================================
    # TITLE & ABSTRACT
    # =========================================================================
    
    add_title_slide(
        "Self-Healing Quad-Core Processor",
        "An Adaptive Architecture for Silicon Aging Compensation\n\nOptimized for Clear Engineering Communication"
    )

    add_slide("1. Abstract", [
        "Modern processors experience significant performance degradation due to physical aging effects (NBTI), execution delay variations, and thermal stress.",
        "This project proposes a self-healing processor architecture that continuously monitors physical execution delays along critical timing paths using a parallel replica monitor.",
        "Instead of reducing clock frequency to maintain stability, a Guardband Controller adaptively reroutes data to a fresh, standby Execution Unit (Assist ALU) the moment aging delays are detected.",
        "The proposed architecture is successfully implemented on a physical Xilinx Artix-7 FPGA, demonstrating 100% throughput retention and seamless aging compensation."
    ], napkin_prompt={
        "category": "Process",
        "prompt": "Show 4 steps: 1. Processors experience physical aging delays. 2. A replica monitor detects the slowing signals. 3. A controller automatically reroutes data to a backup processor unit. 4. The system maintains 100% speed without crashing."
    })

    # =========================================================================
    # INTRODUCTION
    # =========================================================================

    add_slide("2. Introduction: The Core of Computing", [
        "A processor (CPU) performs all the mathematical and logical operations required to run software.",
        "These operations are executed using microscopic electrical switches called transistors.",
        "The Arithmetic Logic Unit (ALU) is the specific module responsible for complex mathematics.",
        "Because the ALU contains the longest chains of transistors in the processor, it takes the longest amount of time for electrical signals to travel through it."
    ])

    add_slide("2. Introduction: The System Clock", [
        "A computational system operates on a strict timing cycle known as the Clock.",
        "Our designed processor runs at a frequency of 100 MHz.",
        "This means the processor executes a new cycle every 10 nanoseconds.",
        "The Fundamental Rule: Every mathematical operation in the processor must be physically completed before the 10-nanosecond cycle ends."
    ], napkin_prompt={
        "category": "Visual Metaphors",
        "prompt": "Show a visual of a strict timer (10 nanoseconds) and a data packet trying to pass through a gate before the timer reaches zero."
    })

    add_slide("2. Introduction: The RV32IM Standard", [
        "To process software, a CPU must understand a standardized instruction set.",
        "Our processor utilizes the RV32IM RISC-V Instruction Set Architecture.",
        "RISC-V is an open-source standard widely adopted by major technology companies.",
        "The 'M' extension specifically targets hardware multiplication, requiring complex, time-consuming arithmetic.",
        "By utilizing an industry-standard architecture, we ensure our self-healing design is applicable to real-world software."
    ])

    # =========================================================================
    # PROBLEM STATEMENT
    # =========================================================================

    add_slide("3. Problem Statement: Silicon Degradation", [
        "The primary challenge addressed by this project is Silicon Degradation (specifically Negative Bias Temperature Instability, or NBTI).",
        "Continuous electrical stress and high operating temperatures physically damage the transistors over the lifetime of a device.",
        "This damage causes the transistors to switch slower.",
        "As a result, electrical signals take longer to travel through the processor's pathways than they did when the device was new."
    ])

    add_slide("3. Problem Statement: The Setup Violation", [
        "When data paths become slower due to aging, the timing rules are broken.",
        ("A brand-new processor might complete complex math in 8 nanoseconds, safely under the 10-nanosecond limit.", 1),
        ("After significant aging, the damaged transistors cause the exact same math to take 11 nanoseconds.", 1),
        "Because the data arrives late, the processor registers capture incomplete or corrupted data.",
        "This is known as a 'Setup Violation', which results in an immediate system crash."
    ], napkin_prompt={
        "category": "Cause and Effect",
        "prompt": "Show a flow: 'Thermal and Electrical Stress over Years' causes 'Transistor Switching Delays', which causes 'Signal Path Exceeds 10ns Limit', which causes 'System Crash (Setup Violation)'."
    })


    # =========================================================================
    # NEED FOR THE SYSTEM
    # =========================================================================

    add_slide("4. Need for the System: Current Industry Limitations", [
        "Current solutions for silicon aging heavily penalize the consumer.",
        "Method 1: Guardbanding.",
        ("Manufacturers lock processors at artificially slow speeds on day one.", 1),
        ("This provides a massive 'safety buffer' for future aging, but prevents the user from accessing the hardware's true maximum performance.", 1)
    ])

    add_slide("4. Need for the System: Clock Throttling", [
        "Method 2: Clock Throttling (Dynamic Voltage and Frequency Scaling).",
        ("As a device ages, the operating system intentionally slows down the processor's clock frequency to prevent crashes.", 1),
        ("This results in lagging interfaces, slower applications, and decreased user productivity.", 1),
        "We need a hardware-level solution that protects against aging without ever requiring a reduction in processing speed."
    ], napkin_prompt={
        "category": "Comparison",
        "prompt": "Side by side. Left Side: 'Current Solutions' showing devices forced to run at slow speeds and lagging interfaces. Right Side: 'Proposed Solution' showing a device retaining 100% max speed throughout its entire lifecycle."
    })


    # =========================================================================
    # PROJECT OBJECTIVES
    # =========================================================================

    add_slide("5. Project Objectives", [
        "1. Develop a fully functional Quad-Core RV32IM Processor architecture.",
        "2. Implement a Shared Memory Arbiter to prevent data collisions between cores.",
        "3. Design an Aging Simulator to replicate 10 years of physical delay instantly.",
        "4. Create a specialized Timing Monitor to detect threshold delays.",
        "5. Design a Guardband Controller and backup ALU to automatically reroute operations.",
        "6. Validate the entire architecture on a physical Xilinx Artix-7 FPGA."
    ], napkin_prompt={
        "category": "Mindmap",
        "prompt": "A central node 'Project Objectives' branching into: Quad-Core Architecture, Shared Memory Arbiter, Aging Simulation Delay, Timing Monitor, Backup Rerouting System, and FPGA Hardware Validation."
    })


    # =========================================================================
    # SYSTEM OVERVIEW
    # =========================================================================

    add_slide("6. System Overview: Multi-Core Design", [
        "To handle complex workloads, the system utilizes four independent processing cores.",
        "Each core contains its own isolated Instruction Memory.",
        "Because instruction memory is private, the cores do not interfere with one another while fetching operational commands.",
        "This allows all four cores to operate perfectly in parallel."
    ])

    add_slide("6. System Overview: Shared Data Arbitration", [
        "While instructions are private, the cores must read and write to a centralized Shared Data Memory to collaborate.",
        "If multiple cores attempt to write to the memory addressing simultaneously, the data becomes corrupted.",
        "To prevent collisions, a Round-Robin Arbiter was implemented.",
        "The Arbiter acts as a hardware traffic controller, sequentially granting memory access to each core and queuing simultaneous requests fairly."
    ], napkin_prompt={
        "category": "Parts of a whole",
        "prompt": "Show 4 distinct 'Processor Core' blocks connecting to a single central 'Shared Data Memory' block with a 'Round-Robin Arbiter' module managing the traffic flow between them."
    })

    add_slide("6. System Overview: Memory Synthesis", [
        "The physical construction of the memory on the FPGA is critical.",
        "Standard logic gates (LUTs) create unorganized, slow routing paths.",
        "Our design enforces the use of Block RAM (BRAM).",
        "BRAM provides highly optimized, dedicated silicon storage blocks that operate efficiently at 100 MHz, significantly reducing power consumption and thermal output."
    ])


    # =========================================================================
    # SYSTEM ARCHITECTURE
    # =========================================================================

    add_slide("7. System Architecture: The Pipeline", [
        "A single core executes tasks using a 7-stage instruction pipeline.",
        "Pipelining divides a single complex operation into a sequence of smaller, extremely fast micro-operations.",
        "By dividing the work into 7 distinct stages, each stage easily completes its task well before the 10-nanosecond hardware clock terminates."
    ])

    add_slide("7. System Architecture: Data Retrieval", [
        "Stage 1 (Instruction Fetch 1): Computes the memory address of the next command.",
        "Stage 2 (Instruction Fetch 2): Waits for the synchronous BRAM to output the requested instruction data.",
        "Stage 3 (Instruction Decode): Translates the binary instruction into functional hardware controls and extracts necessary data from the registers."
    ], napkin_prompt={
        "category": "Process",
        "prompt": "Flowchart with 3 sequential boxes: Instruction Fetch 1 (Address Generation) -> Instruction Fetch 2 (Data Retrieval) -> Instruction Decode (Command Translation)."
    })

    add_slide("7. System Architecture: Execution Operations", [
        "Stage 4 (Execute 1): Routes the data into the Arithmetic Logic Unit to perform the required mathematical operations.",
        ("Because Stage 4 involves the heaviest logic and the longest electrical pathways, it is the most vulnerable point in the pipeline.", 1),
        ("This is the exact location where aging effects will cause a failure first.", 1),
        "Stage 5 (Execute 2): A dedicated waiting stage to ensure complex DSP multiplications complete successfully."
    ])

    add_slide("7. System Architecture: Finalization", [
        "Stage 6 (Memory Access): Transmits final calculations to the Shared Memory Arbiter for storage.",
        "Stage 7 (Write Back): Writes local calculations back into the processor's internal registers.",
        "Through pipelining, while one instruction finishes at Stage 7, a newly fetched instruction is simultaneously entering Stage 1."
    ], napkin_prompt={
        "category": "Hierarchy",
        "prompt": "Display all 7 stages of the pipeline. Graphically highlight 'Stage 4 (Execute 1)' with a warning designator, indicating it is the critical path most susceptible to aging."
    })


    # =========================================================================
    # DESIGN TOOLS
    # =========================================================================

    add_slide("8. Design Tools: Hardware Synthesis", [
        "This architecture was physically realized, not merely simulated in software.",
        "Software Framework: Xilinx Vivado Design Suite.",
        ("Used for comprehensive synthesis, mapping logic to physical silicon resources.", 1),
        "Hardware Description Language: Verilog HDL.",
        ("Utilized to program the explicit structural and behavioral electrical pathways.", 1),
        "Physical Target: Xilinx Artix-7 FPGA (Nexys A7).",
        ("A robust prototyping platform providing integrated temperature sensing and high-speed BRAM." , 1)
    ], napkin_prompt={
        "category": "Parts of a whole",
        "prompt": "Show three interconnected technology pillars: Vivado Design Suite (Synthesis Software), Verilog HDL (Hardware Programming), and Xilinx Artix-7 FPGA (Physical Hardware)."
    })


    # =========================================================================
    # FUNCTIONAL BLOCK DIAGRAM (THE HEALING)
    # =========================================================================

    add_slide("9. Functional Diagram: The Compensation Network", [
        "To protect the vulnerable Execution stage, four custom architectural blocks were engineered:",
        "1. Delay Injection Model (`aging_model.v`)",
        "2. Parallel Replica Monitor (`replica_delay_monitor.v`)",
        "3. Guardband Controller (`guardband_controller.v`)",
        "4. Assist ALU Bypass (`assist_alu.v`)"
    ])

    add_slide("9. Functional Diagram: Validating with Simulated Aging", [
        "To validate the system, extensive transistor degradation was simulated on-chip.",
        "The Delay Injection Model acts as a configurable synthetic stressor.",
        "When enabled via a physical hardware switch, it intentionally reroutes execution paths through dense, unoptimized logic gates.",
        "This instantly inflicts several nanoseconds of delay on passing signals, accurately replicating the effect of a decade of severe thermal and electrical stress."
    ])

    add_slide("9. Functional Diagram: The Replica Monitor", [
        "To predict failure before data corruption occurs, a specialized Timing Monitor was introduced.",
        "The Replica Monitor is an identical, but slightly elongated, parallel timing path running alongside the main Execution unit.",
        "It is engineered to be approximately 5% slower than the main data path.",
        "Therefore, as the overall system degrades over years of use, the elongated Replica Monitor will fail the 10-nanosecond clock rule slightly before the primary CPU fails."
    ])

    add_slide("9. Functional Diagram: Active Bypass Routing", [
        "When the Replica Monitor fails to meet the clock cycle, it asserts a prominent Warning Flag to the system.",
        "The Guardband Controller processes this flag immediately.",
        "It triggers high-speed hardware multiplexers to bypass the degraded main ALU entirely.",
        "All execution data is instantly rerouted to the Assist ALU—a fresh, unstressed backup unit.",
        "This action occurs seamlessly; the processor continues without a single stalled cycle."
    ], napkin_prompt={
        "category": "Process",
        "prompt": "Engineering Diagram showing: 1. Replica Monitor detects delayed signal -> 2. Controller activates Hardware Multiplexer -> 3. Degraded ALU is bypassed -> 4. Fresh Assist ALU takes over mathematical operations."
    })


    # =========================================================================
    # WITH AND WITHOUT COMPARISON
    # =========================================================================

    add_slide("10. Comparison: Calculating System Integrity", [
        "System stability is quantified using a Performance Integrity Checker.",
        "The metric tracked is IPC (Instructions Per Cycle).",
        ("An IPC of 1.0 represents a flawless, maximum-throughput condition.", 1),
        ("An IPC of 0.0 represents a total stall or critical system failure.", 1),
        "Because hardware division is resource-intensive, IPC is calculated dynamically using highly efficient bit-shifting logic."
    ])

    add_slide("10. Comparison: The Baseline Uncompensated System", [
        "A baseline processor without the compensation network was tested as a control group.",
        "1. The baseline processor executes normally.",
        "2. Simulated aging is applied via the hardware switch.",
        "3. The degraded execution path requires 11 nanoseconds to complete.",
        "4. The 10-nanosecond clock edge arrives, capturing invalid, corrupted data.",
        "5. Operations fail, resulting in an immediate system stall and a drop in IPC to 0.0."
    ], napkin_prompt={
        "category": "Cause and Effect",
        "prompt": "Show 'Baseline Processor (Without Project)'. Action: 'Simulated Aging Enabled'. Result: 'Signal misses clock deadline causing unrecoverable data corruption and system stall (IPC=0)'."
    })

    add_slide("10. Comparison: The Self-Healing System", [
        "The identical test is performed on the proposed architecture.",
        "1. The self-healing processor executes normally.",
        "2. Simulated aging is applied via the hardware switch.",
        "3. The Replica Monitor detects the threshold delay degradation.",
        "4. The Guardband Controller seamlessly shifts the physical routing to the Assist ALU.",
        "5. The pipeline retrieves the valid calculation within the 10-nanosecond cycle."
    ])

    add_slide("10. Comparison: Visualizing the Output", [
        "A custom VGA hardware controller was engineered to display real-time physical metrics.",
        "When the Baseline processor is stressed, the real-time IPC graph on the monitor collapses to zero.",
        "When the Proposed Architecture is stressed, the pipeline indicators illuminate to confirm dynamic rerouting, while the IPC graph remains absolutely stable at 1.0.",
        "The architecture successfully neutralizes critical hardware timing failures."
    ], napkin_prompt={
        "category": "Comparison",
        "prompt": "Graphical comparison. Left: 'Uncompensated Baseline' showing a system failure state with dropped throughput. Right: 'Self-Healing Architecture' showing active rerouting indicators with throughput flawlessly maintained at 100%."
    })


    # =========================================================================
    # CONCLUSION
    # =========================================================================

    add_slide("11. Conclusion: What We Achieved", [
        "Designed and synthesized a multi-core RISC-V implementation equipped with dynamic self-healing capabilities.",
        "Demonstrated a novel methodology for combating severe physical silicon degradation without reducing system clock frequencies.",
        "Validated that predictive hardware monitors can successfully trigger architectural interventions fast enough to prevent software crashes.",
        "The model actively improves reliability and extends the operational lifetime of complex microarchitectures."
    ])

    add_slide("11. Conclusion: Overcoming Constraints", [
        "Significant hardware challenges were resolved to achieve successful FPGA synthesis:",
        "1. Memory Integrity: Eliminated hazardous logic loops by ensuring all BRAM utilization utilized strict synchronous resets.",
        "2. Clock Domain Crossing: Safely transitioned data between the 100 MHz processor clock and the independent 25 MHz VGA driver clock.",
        "3. Constraint Optimization: Implemented false-path constraints (`set_false_path`) allowing non-critical components to compile efficiently."
    ])

    add_slide("11. Conclusion: Future Applications", [
        "The proposed aging-aware management system provides a foundational blueprint for high-reliability computing.",
        "Techniques demonstrated in this architecture are highly applicable to remote servers, aerospace systems, and infrastructure where physical maintenance is impossible.",
        "Thank you for your attention.",
        "",
        "Questions are welcome."
    ])

    prs.save("D:/Project/Formal_Simple_NapkinAI_Presentation.pptx")
    print("Presentation saved to D:/Project/Formal_Simple_NapkinAI_Presentation.pptx")

if __name__ == '__main__':
    create_formal_simple_napkin_presentation()

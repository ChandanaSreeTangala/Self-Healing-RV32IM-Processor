from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_napkin_presentation():
    prs = Presentation()
    
    # -------------------------------------------------------------
    # Define Colors and Styles
    # -------------------------------------------------------------
    PRIMARY = RGBColor(0, 102, 204)      # Blue
    NAPKIN_PROMPT_COLOR = RGBColor(204, 0, 102) # Pink/Red for Napkin AI image prompts
    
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
            
        return slide

    # =========================================================================
    # SLIDE CONTENT
    # =========================================================================
    
    add_title_slide(
        "Self-Healing Quad-Core Processor",
        "A Simple and Complete Explanation\n\nIncluding Hardware Design, Aging Solutions, and Field Comparisons"
    )

    add_slide("1. Abstract", [
        "What is this project about?",
        ("We built a computer brain (processor) that has 4 cores.", 1),
        ("As computer chips get older, they physically slow down. This is called 'silicon aging' (NBTI).", 1),
        ("If they slow down too much, the computer makes mistakes and crashes.", 1),
        "How did we fix it?",
        ("Our processor can detect when it is getting too old and slow.", 1),
        ("When it senses danger, it automatically switches the electrical work to a fresh, 'backup' path.", 1),
        ("It does this without stopping or crashing the computer.", 1)
    ])

    add_slide("2. Introduction", [
        "Processors are the main brains inside all modern electronics.",
        "They work on a very strict heartbeat called the 'Clock' (100 MHz, or 10 nanoseconds).",
        "The hardest math is done in a part called the ALU (Arithmetic Logic Unit).",
        "Because the ALU works so hard, the electrical pathways inside it get tired and worn out over years of use.",
        "In this project, we designed a RISC-V processor that solves this aging problem in hardware."
    ])

    add_slide("3. Problem Statement", [
        "The problem is 'Silicon Degradation'.",
        "Over 5 to 10 years of use, heat and electricity damage the tiny switches (transistors) inside the chip.",
        "The switches start taking longer to turn on and off.",
        "If a math problem takes longer than the 10-nanosecond heartbeat, the computer grabs the wrong answer. This is called a Setup Violation.",
        "A Setup Violation causes the software to completely crash."
    ], napkin_prompt={
        "category": "Problems and Solutions",
        "prompt": "Show the problem of 'Silicon Degradation (Aging)' leading to 'Slower Switches', which causes a 'Setup Violation Deadline Miss', resulting in the solution: 'System Crash'."
    })

    add_slide("4. Need for the System", [
        "Why do we need our specific solution?",
        "Current industry solutions are bad:",
        ("Option A: Companies sell you a fast chip but intentionally lock its speed so it has 'padding' for when it gets older.", 1),
        ("Option B: When your phone gets old, Apple/Android permanently slows down the clock, making everything laggy.", 1),
        "We need a system that does NOT slow down your phone.",
        "We need a system that runs at 100% maximum speed and heals itself seamlessly only when a break is about to happen."
    ], napkin_prompt={
        "category": "Visual Metaphors",
        "prompt": "Show three options: A car locked at a slow speed limit (Guardbanding), A car whose engine gets weaker over time (Throttling), and a cool sports car that swaps tires while driving without slowing down (Our Self-Healing System)."
    })

    add_slide("5. Project Objectives", [
        "1. Build a working computer brain (Quad-Core RV32IM RISC-V processor).",
        "2. Build a 'Simulator' to instantly fake 10 years of aging so we can test it.",
        "3. Build a 'Canary' (Monitor) that triggers a warning right before the chip breaks.",
        "4. Build a 'Rescue Controller' that instantly swaps the internal wires to a fresh backup. ALU.",
        "5. Prove it works on a real Xilinx Artix-7 FPGA circuit board."
    ], napkin_prompt={
        "category": "Mindmap",
        "prompt": "A cental node called 'Project Goals' branching out into: Build Quad-Core Processor, Simulate 10-Year Aging, Create Warning Monitor, Create Instant Wire Swap Controller, and Test on physical FPGA board."
    })

    add_slide("6. System Overview", [
        "Our system is made of four identical 'Cores' (brains) working together.",
        "They all talk to each other using a Shared Data Memory (a big whiteboard).",
        "To stop them from fighting over who writes on the whiteboard, we built a 'Referee' (Round-Robin Arbiter) that lets them take turns nicely.",
        "Each of the four cores has its own personal self-healing tools attached directly to it."
    ], napkin_prompt={
        "category": "Parts of a whole",
        "prompt": "Show a large system containing 4 identical blocks called 'Cores'. All 4 blocks connect to a central piece called 'Shared Data Memory Whiteboard' with a 'Referee Arbiter' standing in between them."
    })

    add_slide("7. System Architecture (The Pipeline)", [
        "How does a single core actually work?",
        "We use an Assembly Line called a 7-Stage Pipeline. Instead of doing all work at once, the job is broken into 7 tiny, fast steps:",
        ("1 & 2. Fetch: Grab the instruction from memory.", 1),
        ("3. Decode: Figure out what the command wants us to do.", 1),
        ("4 & 5. Execute: Do the heavy math in the ALU.", 1),
        ("6. Memory: Save the data if needed.", 1),
        ("7. Write Back: Put the final answer in our pocket.", 1)
    ], napkin_prompt={
        "category": "Process",
        "prompt": "A sequential flowchart showing 7 steps in order: Fetch 1 -> Fetch 2 -> Decode -> Execute 1 -> Execute 2 -> Memory -> Write Back."
    })

    add_slide("8. Design Tools", [
        "We didn't just write theory; we built real hardware.",
        "Software Tools:",
        ("Vivado Design Suite: Used to compile our code into a real physical circuit.", 1),
        "Hardware Tools:",
        ("Xilinx Artix-7 FPGA Board (Nexys A7): A blank microchip that we programmed to become our Quad-Core processor.", 1),
        "Programming Language:",
        ("Verilog HDL: A language used to describe physical electrical wires, not software programs.", 1)
    ])

    add_slide("9. Functional Block Diagram", [
        "Inside the Execute Stage (Stage 4 & 5), we placed our Healing Blocks:",
        "1. The Aging Simulator: A switch that blocks the main path and slows it down.",
        "2. The Shadow Monitor: A tiny clone path that is 5% slower. It fails first to warn us.",
        "3. The Guardband Controller: The brain that listens to the warning.",
        "4. The Assist ALU: The fresh, unused backup path.",
        "When the Monitor screams, the Controller flips a multiplexer switch, cutting off the main path and routing electricity through the Assist ALU."
    ], napkin_prompt={
        "category": "Hierarchy",
        "prompt": "A block diagram. At the top is the 'Execute Stage'. Below it are four interconnected boxes: Aging Simulator, Shadow Monitor, Guardband Controller, and Assist ALU Backup."
    })

    add_slide("10. System Without Our Project (The Baseline)", [
        "To prove our idea is amazing, we tested what happens to a normal processor.",
        "1. We run the normal, un-protected processor.",
        "2. We flip the Aging Simulator switch.",
        "3. The math gets delayed and misses the 10-nanosecond heartbeat.",
        "4. Because it has no warning monitor and no backup path, it captures garbage data.",
        "5. The computer panics, stops calculating, and the whole system stalls and dies."
    ], napkin_prompt={
        "category": "Cause and Effect",
        "prompt": "Show a chain reaction: 'Aging Simulator Switch Flipped' causes 'Math Misses 10ns Deadline', which causes 'Captures Garbage Data', which causes 'System Crash and Stall'."
    })

    add_slide("11. System With Our Project (The Healing Core)", [
        "Now we test our self-healing processor.",
        "1. We run our protected processor.",
        "2. We flip the exact same Aging Simulator switch.",
        "3. The Shadow Monitor detects the delay and throws a warning flag.",
        "4. Instantly, the Guardband Controller swaps the wires to the fresh Assist ALU backup.",
        "5. The pipeline never stops. The computer never crashes. The user never knows anything broke."
    ], napkin_prompt={
        "category": "Comparison",
        "prompt": "Side by side comparison. Left Side: 'Baseline Processor' showing a red 'Crashed/Stalled' state. Right Side: 'Self-Healing Processor' showing a green 'Seamless Swap, 100% Speed' state."
    })

    add_slide("12. How We Monitor Success (The Dashboard)", [
        "How do we mathematically prove it didn't slow down?",
        "We built a Performance Monitor that counts IPC (Instructions Per Cycle).",
        "If IPC = 1.0, the chip is running perfectly fast.",
        "If IPC = 0.0, the chip crashed.",
        "We draw a real-time graph on a physical VGA monitor.",
        "When aging hits our project, the IPC graph stays perfectly pegged at 1.0."
    ], napkin_prompt={
        "category": "Data",
        "prompt": "A simple bar chart graph. One bar labeled 'Normal Speed IPC' at 1.0. A second bar labeled 'Speed After 10 Years Aging' also perfectly stable at 1.0."
    })

    add_slide("13. Conclusion", [
        "We achieved our goals.",
        "We proved that computers do not have to be permanently slowed down to survive old age.",
        "By placing smart architectural monitors inside the chip, we can predict a break before it ruins data.",
        "By providing a parallel hardware backup path, we can swap broken wires instantly without interrupting the software.",
        "We successfully proved this on real Xilinx physical hardware without errors."
    ])

    prs.save("D:/Project/NapkinAI_Ready_Presentation.pptx")
    print("NapkinAI Presentation saved to D:/Project/NapkinAI_Ready_Presentation.pptx")

if __name__ == '__main__':
    create_napkin_presentation()

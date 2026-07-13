from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_massive_simple_napkin_presentation():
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
        "A Deep, Simple, and Complete Explanation\n\nIncluding Mandatory Sections and Napkin AI integration"
    )

    add_slide("1. Abstract: The Main Idea", [
        "In this project, we built a computer brain (a processor) with four cores from scratch.",
        "Over time, computer chips get old and slow down physically because of heat and electricity.",
        "If they slow down too much, the computer makes mistakes and crashes entirely.",
        "Our project solves this by adding a 'Self-Healing' superpower to the chip."
    ])

    add_slide("1. Abstract: The Magic Trick", [
        "Instead of crashing, our chip has tiny sensors that watch for signs of getting old.",
        "When the sensor sees the chip is about to fail, it automatically switches the electrical work to a fresh backup wire.",
        "It does this in less than 10 nanoseconds, without ever stopping the computer or pausing the software.",
        "We successfully built and proved this on a real physical microchip (FPGA)."
    ], napkin_prompt={
        "category": "Problems and Solutions",
        "prompt": "Show an old, slow computer wire about to break as the 'Problem'. Show an automatic fast switch routing to a fresh 'Backup Wire' as the 'Solution'."
    })

    # =========================================================================
    # INTRODUCTION
    # =========================================================================

    add_slide("2. Introduction: What is a Processor?", [
        "A processor (CPU) is the brain of your phone, computer, or car.",
        "It does not think like a human. It thinks by doing millions of math problems using electric switches called 'transistors'.",
        "The part of the brain that does the hardest math is called the ALU (Arithmetic Logic Unit).",
        "Because the ALU does so much work, it has the longest and most complicated wires in the whole chip."
    ])

    add_slide("2. Introduction: The Heartbeat (Clock)", [
        "A computer works on a very strict rhythm, like a heartbeat or a metronome.",
        "This heartbeat is called the 'Clock'.",
        "Our processor runs at 100 Megahertz. This means the heartbeat ticks 100,000,000 times a second.",
        "The time between each heartbeat is exactly 10 nanoseconds.",
        "The Golden Rule: Any math the computer does MUST finish before the next heartbeat."
    ], napkin_prompt={
        "category": "Visual Metaphors",
        "prompt": "Show a runner (Data) trying to cross a finish line (Stage Register) before a giant ticking stopwatch (Heartbeat Clock) runs out."
    })

    add_slide("2. Introduction: What is RISC-V?", [
        "Processors have to speak a language to understand software.",
        "Our processor speaks a language called RV32IM (or RISC-V).",
        "RISC-V is a modern, open-source language used by giant companies like Google and Apple.",
        "We also added the 'M' extension. This means our brain is specially trained to do heavy Multiplication instantly.",
        "By using RISC-V, we prove that our self-healing design can be used in the real world on real software."
    ])


    # =========================================================================
    # PROBLEM STATEMENT
    # =========================================================================

    add_slide("3. Problem Statement: Silicon Aging", [
        "The core problem in the computer industry is 'Silicon Degradation' (officially called NBTI).",
        "When electricity pushes through the tiny switches for years, they slowly get damaged by heat.",
        "This physical damage causes the switches to lose their speed. They become slow to turn on and off.",
        "This is exactly like a rubber band losing its snap after being stretched too many times."
    ])

    add_slide("3. Problem Statement: What is a Setup Violation?", [
        "What happens when the switches get slow?",
        ("When the chip is brand new, a math problem takes 8 nanoseconds. It beats the 10 nanosecond heartbeat easily.", 1),
        ("After 10 years of aging, the damaged switches make the exact same math problem take 11 nanoseconds.", 1),
        "Because it is late, the heartbeat strikes at 10 nanoseconds and captures empty or garbage data.",
        "This is called a 'Setup Violation'. The computer instantly crashes or corrupts the user's data."
    ], napkin_prompt={
        "category": "Cause and Effect",
        "prompt": "Show a flow: 'Heat and Electricity over Years' causes 'Damaged Transistor Switches', which causes 'Math Takes Too Long (11ns)', which causes 'Computer Crashes (Setup Violation)'."
    })

    add_slide("3. Problem Statement: The Impact of Heat", [
        "Aging doesn't just happen over 10 years. It gets worse rapidly if the computer is hot.",
        "Because we used a real Xilinx FPGA board, it has a built in thermometer (called XADC).",
        "Our project actually reads the physical temperature of the room.",
        "If the room gets very hot running a heavy video game, the wires get even slower and the setup violation happens much faster."
    ])


    # =========================================================================
    # NEED FOR THE SYSTEM
    # =========================================================================

    add_slide("4. Need for the System: Bad Industry Habits", [
        "Why do we need our specific, new healing system?",
        "Because the way big companies solve this aging problem today is terrible for the customer.",
        "Option A: Guardbanding.",
        ("Companies will build a super fast chip, but lock its speed from day one to give it a huge safety margin (padding).", 1),
        ("You pay for a Ferrari, but they force you to drive it like a Honda.", 1),
        ("This is a massive waste of human technology.", 1)
    ])

    add_slide("4. Need for the System: The Apple Controversy", [
        "Option B: Clock Throttling (Slowing down the heartbeat).",
        ("When your phone feels itself getting old and slow, it permanently slows down its own heartbeat to match.", 1),
        ("Your old phone starts lagging, pausing, and frustrating you when you open apps.", 1),
        "We need our system because it does NOT lock your speed on day one, and does NOT lag your phone when it gets old.",
        "Our system preserves 100% of its speed throughout its entire lifetime."
    ], napkin_prompt={
        "category": "Comparison",
        "prompt": "Side by side. Left Side: 'Bad Solutions' showing a heavily restricted slow car and a lagging phone. Right Side: 'Our Solution' showing a fast car driving at max speed with self-healing tires."
    })


    # =========================================================================
    # PROJECT OBJECTIVES
    # =========================================================================

    add_slide("5. Project Objectives", [
        "To fix this massive problem without slowing down the user, we set out with 6 major goals:",
        "1. Build a working computer brain (A Quad-Core RV32IM Processor).",
        "2. Safely organize the memory so the 4 brains do not fight.",
        "3. Build a Simulator to instantly fake 10 years of physical aging.",
        "4. Build a Monitor that can warn us right before the chip breaks.",
        "5. Build a Rescue Controller that instantly swaps internal wires to a fresh backup part.",
        "6. Prove the entire system mathematically works on a real Xilinx FPGA circuit board."
    ], napkin_prompt={
        "category": "Mindmap",
        "prompt": "A central node 'Objectives' branching out into: Quad-Core Processor, Shared Memory, Aging Simulator, Warning Monitor, Backup Swap Controller, and FPGA Board Testing."
    })


    # =========================================================================
    # SYSTEM OVERVIEW
    # =========================================================================

    add_slide("6. System Overview: The Quad-Core", [
        "Our system is not just one brain; it is four brains working together as a team.",
        "We call this a 'Quad-Core' system.",
        "Each of the 4 cores has its own 'Instruction Memory'. This is like its own personal textbook.",
        "Because every core has its own book, they never bump into each other when reading code. They are completely independent."
    ])

    add_slide("6. System Overview: Sharing the Whiteboard", [
        "While private books are great for reading, the 4 cores need to share their final answers with each other.",
        "They share a single 'Data Memory'. This is like a big central whiteboard.",
        "If Core 1 and Core 3 try to write on the whiteboard at the exact same split-second, the electricity crashes.",
        "This is called a 'Collision'."
    ])

    add_slide("6. System Overview: The Referee (Arbiter)", [
        "To stop them from fighting, we built a 'Referee' (Round-Robin Arbiter) in the middle of the whiteboard.",
        "The Referee points in a fast circle: Core 1? Core 2? Core 3? Core 4?",
        ("If Core 1 wants to write an answer, the Referee opens the door.", 1),
        ("If Core 1 and Core 3 both want to write, Core 1 goes first. Core 3 must wait in a tiny queue.", 1),
        "It guarantees perfectly fair turns so the answers are never corrupted."
    ], napkin_prompt={
        "category": "Parts of a whole",
        "prompt": "Show 4 blocks named 'Processor Core' connecting to a central block named 'Shared Memory Whiteboard'. Put a 'Referee Arbiter' standing between them organizing traffic."
    })

    add_slide("6. System Overview: Beautiful Memory vs Messy Memory", [
        "We had to choose how to physically build the memory on the chip.",
        "Option 1: LUTs (Loose Lego Bricks). If we build memory out of generic gates, it creates a massive spiderweb of wires that runs super hot and very slow.",
        "Option 2: BRAM (Pre-built Lego walls). These are solid, dedicated silicon blocks built perfectly for memory.",
        "We wrote very strict, perfectly aligned code to force the compiler software to build our memory out of BRAM.",
        "This kept the design small, cool, and blisteringly fast."
    ])


    # =========================================================================
    # SYSTEM ARCHITECTURE
    # =========================================================================

    add_slide("7. System Architecture: The Assembly Line", [
        "How is a single core built inside?",
        "If you want to build a car quickly, you don't use one guy. You use an assembly line.",
        "In computers, we call this a 'Pipeline'.",
        "Our core uses a 7-Stage Pipeline. We slice the job into 7 tiny, super-fast steps.",
        "Because the steps are tiny, they easily beat the 10 nanosecond heartbeat."
    ])

    add_slide("7. System Architecture: The Fetch Stages", [
        "Here are the first two steps of the pipeline:",
        "Stage 1 (Fetch 1): Address Generation.",
        ("The brain asks 'Where exactly in the memory book is the next instruction code living?'", 1),
        "Stage 2 (Fetch 2): Instruction Capture.",
        ("Because reading from the solid BRAM blocks physically takes 1 full heartbeat to finish, we added this stage just to patiently absorb the wait time.", 1),
        ("It successfully catches the binary code from the book.", 1)
    ])

    add_slide("7. System Architecture: The Decode Stage", [
        "Now that we have the code, we need to understand it.",
        "Stage 3 (Decode): Understanding the language.",
        ("The pipeline slices the binary code into tiny pieces.", 1),
        ("It asks: 'Does this code mean Add, Subtract, or Multiply?'", 1),
        ("It pulls the raw numbers out of the storage pockets (Registers) so the next stage can do the math.", 1)
    ], napkin_prompt={
        "category": "Process",
        "prompt": "Flowchart with 3 boxes in order: Fetch 1 (Finding Map) -> Fetch 2 (Grabbing Code) -> Decode (Understanding Code)."
    })

    add_slide("7. System Architecture: The Execute Stages", [
        "This is where the heavy lifting happens.",
        "Stage 4 (Execute 1): Sending data to the ALU.",
        ("It sends the numbers into the massive Arithmetic Logic Unit to do the difficult math.", 1),
        ("Because doing math requires electricity to flow through thousands of switches in a row, this stage has the longest wires in the chip.", 1),
        "Stage 5 (Execute 2): Catching the Answer.",
        ("It waits for the math to finish and catches the answer.", 1)
    ])

    add_slide("7. System Architecture: The Danger Zone", [
        "Out of all 7 stages, Stage 4 (Execute 1) is the most dangerous.",
        "Because it has the longest, most tangled wires, it is the slowest.",
        "Therefore, Stage 4 is always the very first stage to fail when the chip gets old.",
        "This is exactly where we placed our Self-Healing modules."
    ], napkin_prompt={
        "category": "Hierarchy",
        "prompt": "Show the 7 Pipeline Blocks. Highlight 'Stage 4 (Execute 1)' with a glowing red danger warning sign indicating it is the longest/most dangerous path."
    })

    add_slide("7. System Architecture: The Final Stages", [
        "Stage 6 (Memory):",
        ("Does this answer need to be written to the big main whiteboard? If yes, it talks to the Referee to get in line.", 1),
        "Stage 7 (Write Back):",
        ("Put the final answer safely back into the CPU's personal pocket.", 1),
        ("While one instruction is resting at Stage 7, a brand new instruction is already starting at Stage 1. This keeps it blazing fast!" , 1)
    ])


    # =========================================================================
    # DESIGN TOOLS
    # =========================================================================

    add_slide("8. Design Tools: Making it Real", [
        "We didn't just write math theories on a chalkboard. We physically built this computer chip.",
        "The Software: We used Xilinx Vivado.",
        ("This is a massive compiler that turns human code into a physical blueprint for mapping metal wires and switches.", 1),
        "The Language: We used Verilog HDL.",
        ("This is a hardware language. It doesn't run software; it actually literally dictates physical electric paths.", 1),
        "The Hardware: We used a Xilinx Artix-7 FPGA (Nexys A7).",
        ("This is a blank microchip that we melted our blueprint into.", 1)
    ], napkin_prompt={
        "category": "Parts of a whole",
        "prompt": "Show three pillars holding up the project: Vivado Compiler Software, Verilog Hardware Language, and the Xilinx Artix-7 FPGA physical board."
    })


    # =========================================================================
    # FUNCTIONAL BLOCK DIAGRAM (THE HEALING)
    # =========================================================================

    add_slide("9. Functional Diagram: The Healing Arsenal", [
        "To protect the dangerous Stage 4 Execute path, we built 4 incredible healing blocks:",
        "1. The Aging Simulator (`aging_model.v`)",
        "2. The Shadow Monitor (`replica_delay_monitor.v`)",
        "3. The Guardband Controller (`guardband_controller.v`)",
        "4. The Assist ALU Backup (`assist_alu.v`)"
    ])

    add_slide("9. Functional Diagram: The Aging Simulator", [
        "To test our healing powers, we needed to attack our own chip.",
        "Because we can't wait 10 years for it to get old, we built the 'Aging Simulator'.",
        "This is a block of useless, tangled logic gates we placed right in the middle of Stage 4.",
        "We connected it to a physical switch on the circuit board.",
        "When we flip the switch, it instantly slows down the electricity by several nanoseconds, perfectly faking 10 years of slow silicon aging."
    ])

    add_slide("9. Functional Diagram: The Canary Monitor", [
        "How do we know the main ALU is about to break?",
        "Miners used to carry a tiny Canary bird into mines. If the bird fainted, the miners knew there was poison gas, so they ran away before they got hurt.",
        "We built a 'Shadow Monitor' (Our Canary).",
        "It is a tiny, cloned ALU running blindly right next to the main one.",
        "The Secret Trick: We made the Monitor wires exactly 5% slower than the main CPU wires."
    ])

    add_slide("9. Functional Diagram: Screaming Danger", [
        "As the whole chip gets old over 10 years, all the wires get slower.",
        "Because the Canary Monitor was already 5% slower, it stretches past the 10-nanosecond heartbeat FIRST.",
        "When the Canary faints and misses the heartbeat, it throws a digital red flag.",
        "It screams: 'Warning! The main computer is 5% away from crashing completely!'"
    ], napkin_prompt={
        "category": "Visual Metaphors",
        "prompt": "Show a canary bird in a digital cage representing the 'Shadow Monitor'. Show the bird fainting and throwing a red warning flag to the rest of the processor."
    })

    add_slide("9. Functional Diagram: The Backup Path", [
        "The Canary screamed. The chip knows it will crash tomorrow. What happens?",
        "We built an 'Assist ALU'.",
        "This is a brand new, unused backup path right next to the main ALU.",
        "Because it has been sleeping for 10 years, it was never damaged by heat. Its wires are perfectly fast and shiny.",
        "It is our emergency lane on the highway."
    ])

    add_slide("9. Functional Diagram: The Rescue Controller", [
        "The Guardband Controller is the traffic cop.",
        "It sees the red flag from the Canary.",
        "Instantly, it flips an electrical switch (a multiplexer).",
        "It cuts off the dying main ALU, and routes all the math to the fresh backup path.",
        "The magic? It does this swap combinationally. We never stop the computer. We never pause the software. The user never notices. The chip is healed."
    ], napkin_prompt={
        "category": "Process",
        "prompt": "Flowchart showing: 1. Monitor Detects Delay -> 2. Controller Flips Switch -> 3. Old broken ALU cut off -> 4. Fresh Backup ALU takes over math."
    })


    # =========================================================================
    # WITH AND WITHOUT COMPARISON
    # =========================================================================

    add_slide("10. Comparison: How we measure success (IPC)", [
        "To prove this works mathematically, we built a Performance Monitor.",
        "It calculates IPC: Instructions Per Cycle.",
        ("If IPC = 1.0, the chip is blazing fast and healthy.", 1),
        ("If IPC drops to 0.0, the chip has crashed and stalled.", 1),
        "Because dividing math is slow on a chip, we use a trick called 'Bit-Shifting' to calculate IPC instantly without slowing down the clock."
    ])

    add_slide("10. Comparison: System Without Our Project", [
        "We must prove our idea is special by showing what happens to a normal processor.",
        "This is the 'Baseline Processor'. It has no Canary Monitor and no Rescue Backup.",
        "1. We run the normal processor.",
        "2. We flip the Aging Simulator switch.",
        "3. The damaged ALU takes 11 nanoseconds to do math.",
        "4. The 10-nanosecond heartbeat strikes. It catches garbage data.",
        "5. The pipeline panics. It throws the data in the trash.",
        "6. The computer physically stalls and dies."
    ])

    add_slide("10. Comparison: Visualizing the Baseline Failure", [
        "We built an advanced Dashboard on a physical VGA monitor without using a messy memory buffer.",
        "It draws shapes with pure math to show us what is happening inside the chip.",
        "When we flip the Aging Switch on the normal processor, you physically see the green IPC Graph shrink rapidly to zero.",
        "The computer is dead."
    ], napkin_prompt={
        "category": "Cause and Effect",
        "prompt": "Show 'Normal Processor'. Action: 'Flip Aging Switch'. Result: 'IPC Graph Drops to Zero AND Computer Stalls/Dies'."
    })

    add_slide("10. Comparison: System With Our Project", [
        "Now, we plug in our Hero Project: The Self-Healing Processor.",
        "1. We run the processor.",
        "2. We flip the exact same Aging Simulator switch.",
        "3. The Canary Monitor detects the delay BEFORE the data breaks.",
        "4. The Guardband Controller flawlessly swaps the data to the fresh Assist backup.",
        "5. The pipeline catches the perfect answer within the 10 nanoseconds."
    ])

    add_slide("10. Comparison: Visualizing the Hero Victory", [
        "We look at the VGA computer monitor.",
        "When we flip the Aging Switch on our self-healing project, our 4 quad-core boxes visually turn bright GREEN, proving they successfully healed.",
        "More importantly, the green IPC Performance Bar Graph remains absolutely securely locked at 1.0.",
        "The processor survived a massive physical hardware death event without slowing down for a single split-second."
    ], napkin_prompt={
        "category": "Comparison",
        "prompt": "Side by side. Left Side (Without Project): A red crashed computer with an IPC graph at zero. Right Side (With Project): A green perfectly running processor with the IPC graph rock solid at 1.0."
    })


    # =========================================================================
    # CONCLUSION
    # =========================================================================

    add_slide("11. Conclusion: What We Achieved", [
        "We successfully built an incredible, massive Quad-Core RV32IM computer brain from the ground up.",
        "We solved the largest problem in the silicon industry (chip aging) without forcing the customer to accept a slower phone or computer.",
        "By placing smart shadow monitors inside the chip, we proved hardware can predict its own death.",
        "By using high-speed multiplexers, we proved the hardware can completely rewire itself instantly to save the system."
    ])

    add_slide("11. Conclusion: Real World Constraints", [
        "To make this run flawlessly on the Xilinx board, we solved huge physical hurdles:",
        "1. BRAM Reset Errors: We fixed impossible warnings by rewriting all our memory code to strictly obey the heartbeat (Synchronous Resets).",
        "2. Multi-Heartbeat Issues: We safely locked a fast 100MHz clock and a slow 25MHz VGA clock together using perfect logic math.",
        "3. LED Delays: We told the compiler to ignore timing paths to simple LEDs because human eyes are too slow to notice 10 nanoseconds anyway."
    ])

    add_slide("11. Conclusion: The Future", [
        "Because of these fixes, we synthesized (melted) this completely onto commercial hardware without a single error.",
        "This project is the blueprint for how the next generation of huge data centers, servers, and space satellites will survive in harsh environments for decades.",
        "Thank you for your time.",
        "",
        "Any questions?"
    ])

    prs.save("D:/Project/Deep_Simple_NapkinAI_Presentation.pptx")
    print("Presentation saved to D:/Project/Deep_Simple_NapkinAI_Presentation.pptx")

if __name__ == '__main__':
    create_massive_simple_napkin_presentation()

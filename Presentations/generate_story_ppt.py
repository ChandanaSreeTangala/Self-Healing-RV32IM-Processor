from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def create_story_presentation():
    prs = Presentation()
    
    # -------------------------------------------------------------
    # Define Colors and Styles
    # -------------------------------------------------------------
    PRIMARY = RGBColor(41, 128, 185)    # Blue
    SECONDARY = RGBColor(52, 73, 94)    # Dark Blue/Gray
    STORY_ACCENT = RGBColor(142, 68, 173) # Purple for narrative themes
    VILLAIN_COLOR = RGBColor(192, 57, 43) # Red for aging/failure
    HERO_COLOR = RGBColor(39, 174, 96)    # Green for healing/success
    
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
    # CHAPTER 1: THE PROTAGONIST - THE MODERN PROCESSOR
    # =========================================================================
    add_title_slide(
        "A Story of Resilience: The Self-Healing Processor",
        "How we built a Quad-Core RISC-V computer that survives the test of time.\n\nA Step-by-Step Narrative."
    )

    add_slide("Chapter 1: The Invisible World", [
        "Welcome to the microscopic world inside your electronics.",
        "Every single action you take—sending a text, opening an app, driving a car—relies on a tiny silicon brain.",
        "That brain is called a Microprocessor (or CPU).",
        "It doesn't think with biology. It thinks with electricity.",
        "It channels tiny electrical currents through billions of microscopic gates.",
        "In this presentation, we are going to tell the story of one very special brain we built from scratch."
    ], STORY_ACCENT)

    add_slide("Meet the Protagonist: Our Processor", [
        "Our protagonist is a custom-built processor.",
        "It is not just one brain; it is four brains working together. We call this a 'Quad-Core'.",
        "Just like humans speak English, Spanish, or Mandarin, processors speak specific digital languages.",
        "Our protagonist speaks a language called 'RISC-V' (pronounced Risk-Five).",
        "Why RISC-V?",
        ("It is an open-source, global standard language.", 1),
        ("It is being adopted by massive companies like Google, Qualcomm, and Apple.", 1),
        ("By building our processor to speak RISC-V, we prove our design works for the real world.", 1)
    ])

    add_slide("The Anatomy of the Brain: The ALU", [
        "If the processor is a brain, the ALU is its mathematical calculator.",
        "ALU stands for 'Arithmetic Logic Unit'.",
        "Whenever your phone needs to calculate 2 + 2, or figure out where to draw a pixel on a screen, it sends those numbers into the ALU.",
        "The ALU is a massive maze of wires and switches.",
        ("Because it does heavy lifting, the electricity has to travel through thousands of gates in a row.", 1),
        ("This means the ALU contains the longest, most complicated electrical pathways in the entire chip.", 1),
        ("Remember this. Because it's the biggest, it's also the most vulnerable.", 1)
    ])

    add_slide("The Heartbeat: The Clock", [
        "A piece of silicon doesn't just 'do math' whenever it feels like it.",
        "It is fundamentally driven by a chaotic, relentless rhythm.",
        "We call this rhythm 'The Clock'. Think of it as a metronome or a heartbeat.",
        "Our processor's heartbeat beats at 100 Megahertz (100 MHz).",
        ("This means it beats 100,000,000 times a second.", 1),
        ("The time between beats is microscopic: exactly 10 nanoseconds.", 1)
    ])

    add_slide("The Golden Rule of Computers", [
        "Because of that 100 MHz heartbeat, the entire universe inside the processor operates under One Golden Rule:",
        "No matter what task the brain is given, it MUST finish before the next heartbeat.",
        "If it takes 8 nanoseconds to calculate a math problem, it succeeds.",
        ("The answer is safely stored at the 10 nanosecond heartbeat.", 1),
        "If it takes 11 nanoseconds, disaster strikes.",
        ("The heartbeat strikes at 10ns and captures empty garbage.", 1),
        ("This is called a 'Setup Violation'. The computer irreparably crashes.", 1)
    ])

    add_slide("Working Smarter: The Assembly Line", [
        "How can a computer possibly read a command, understand it, do the math, and save the answer all in 10 nanoseconds?",
        "It can't. If you try to build a whole car in 10 nanoseconds, you fail.",
        "So, Henry Ford invented the Assembly Line. In computer engineering, we call this a 'Pipeline'.",
        "Instead of one guy building a car, we slice the job into 7 tiny, easy steps.",
        "Each tiny step easily fits inside the 10 nanosecond heartbeat."
    ])

    add_slide("The 7-Stage Pipeline: Stepping Through Time", [
        "We built a '7-Stage Pipeline'. Here is the journey of one piece of code:",
        "Stage 1 (IF1): Look at the map. 'Where is the next instruction?'",
        "Stage 2 (IF2): Reach into the memory and pull out the code book.",
        "Stage 3 (ID - Decode): Read the code. 'Ah, this means ADD 5 and 10.'",
        "Stage 4 (EX1 - Execute 1): Send 5 and 10 into the massive ALU calculator.",
        "Stage 5 (EX2 - Execute 2): Catch the answer (15) as it comes out of the ALU.",
        "Stage 6 (MEM): Does this answer need to go to the main hard drive? (If yes, send it).",
        "Stage 7 (WB - Write Back): Put the final answer safely into the CPU's pocket."
    ])

    add_slide("The Beauty of the Pipeline", [
        "Because we sliced the job into 7 stages, the processor is incredibly fast.",
        "While Stage 7 is finishing Instruction #1...",
        "...Stage 6 is already working on Instruction #2...",
        "...and Stage 1 is picking up Instruction #7.",
        "This allows the CPU to 'Retire' (finish) one instruction every single heartbeat.",
        "This metric is called IPC (Instructions Per Cycle). A perfect processor has an IPC of exactly 1.0."
    ])

    # =========================================================================
    # CHAPTER 2: THE VILLAIN - TIME AND PHYSICS
    # =========================================================================
    add_slide("Chapter 2: The Villain Appears", [
        "Our protagonist is fast. It is perfectly rhythmic. It has an IPC of 1.0.",
        "But there is a silent, invisible villain attacking the processor every moment it is turned on.",
        "That villain is Time and Physics.",
        "Silicon chips are not magical. They physically wear out.",
        "We call this phenomenon 'Silicon Degradation' or 'Aging'."
    ], VILLAIN_COLOR)

    add_slide("What Exactly is Silicon Aging?", [
        "Inside the chip are microscopic electrical switches (Transistors).",
        "When you push electricity hard against these switches, they get hot.",
        "Over years of high temperature and high voltage, physical electrical charge gets permanently trapped inside the silicon.",
        "The scientific term for this is Negative Bias Temperature Instability (NBTI).",
        "The result? The switch loses its 'snap'. It becomes sluggish and takes slightly longer to turn on and off."
    ], VILLAIN_COLOR)

    add_slide("When the Villain Strikes: The Timeline", [
        "Let's look at the ALU (remember, it's the longest, most vulnerable wire).",
        "Year 1: A brand new phone.",
        ("The ALU does its math in 8 nanoseconds. It beats the 10ns heartbeat easily. The phone is blazing fast.", 1),
        "Year 5: The phone gets older.",
        ("The silicon degrades. The ALU now takes 9.5 nanoseconds. It's dangerously close, but it still beats the 10ns clock.", 1),
        "Year 10: The phone is ancient.",
        ("The switches are exhausted. The math now takes 11 nanoseconds.", 1)
    ], VILLAIN_COLOR)

    add_slide("The Tragic Consequence", [
        "At Year 10, the ALU takes 11 nanoseconds to finish 2+2.",
        "But the Heartbeat is relentless. It strikes exactly at 10 nanoseconds and slams the door shut.",
        "The door captures half-finished, corrupted electricity.",
        "The answer is wrong. The software reads garbage data.",
        "A Setup Violation occurs. The computer crashes, the screen goes black, and the data is lost."
    ], VILLAIN_COLOR)

    add_slide("Traditional 'Band-Aid' Solutions", [
        "How do trillion-dollar companies fix this today? Poorly.",
        "Solution A: Guardbanding (Robbing the Customer)",
        ("They build a chip capable of incredibly fast speeds, but intentionally handicap it out of the box so it has massive safety margins.", 1),
        ("You pay for a Ferrari, but they lock the engine to drive like a Honda.", 1),
        "Solution B: Clock Throttling (The Battery Scandal)",
        ("When the phone detects it is getting old, it permanently slows down the heartbeat (e.g., from 10ns to 20ns).", 1),
        ("Your old phone starts lagging when you open apps.", 1)
    ])

    add_slide("The Ultimatum", [
        "Traditional solutions all require sacrificing speed and performance.",
        "We asked a bold engineering question:",
        "What if we didn't sacrifice speed?",
        "What if we could run the processor extremely fast, with zero safety padding, and mathematically 'heal' the physical wires right before they fail?",
        "This birthed our project."
    ])

    # =========================================================================
    # CHAPTER 3: THE HERO'S JOURNEY - THE SELF HEALING ENGINE
    # =========================================================================
    add_slide("Chapter 3: The Hero's Journey (Our Solution)", [
        "To defeat the villain of aging, we designed the 'Adaptive Self-Healing Network'.",
        "We realized that the entire chip doesn't fail at once. Only the longest physical path (the ALU) fails first.",
        "We introduced three new characters into the processor's architecture to protect that path:",
        ("1. The Simulator (aging_model.v)", 1),
        ("2. The Canary (replica_delay_monitor.v)", 1),
        ("3. The Rescue Team (assist_alu.v & guardband_controller.v)", 1)
    ], HERO_COLOR)

    add_slide("Character 1: The Simulator (aging_model.v)", [
        "To test a healing network, you must inflict damage. But we are researchers; we cannot wait 10 years for a brand-new FPGA chip to physically decay.",
        "We had to build a Time Machine.",
        "We wrote a Verilog logic block called `aging_model.v`.",
        "We spliced this block right in the middle of our longest ALU wires.",
        "We mapped it to a physical switch on our circuit board (Switch 0)."
    ])

    add_slide("Injecting the Poison", [
        "When we physically toggle that switch...",
        "...the `aging_model` instantly routes the electrical signal through a massive maze of useless logic gates.",
        "This purposefully traps the electricity, delaying it by several nanoseconds.",
        "In one second, we perfectly simulate the physical delay of a decade of intense NBTI silicon aging.",
        "The math now takes 11 nanoseconds. The system is pushed to the brink of death."
    ])

    add_slide("Character 2: The Canary in the Coal Mine", [
        "A hundred years ago, miners carried canaries deep underground. If the canary fainted, the miners knew invisible poisonous gas was present, and they could escape before they died.",
        "We built a digital Canary: The `replica_delay_monitor.v`.",
        "It is a tiny, shadow ALU path running blindly right next to the main ALU.",
        "It calculates dummy data over and over."
    ], STORY_ACCENT)

    add_slide("The Secret Trick of the Canary", [
        "We intentionally designed the Canary's wires to be EXACTLY 5% slower than the main CPU's wires.",
        "As the villain (Aging) slowly degrades the entire silicon chip over 10 years...",
        "...the Canary will fail its 10ns heartbeat first.",
        "When the Canary misses the heartbeat, it throws a digital flag (`margin_warning = 1`).",
        "It screams: 'Warning! The main ALU is 5% away from catastrophic failure!'"
    ], STORY_ACCENT)

    add_slide("Character 3: The Rescue Team", [
        "The Canary screamed. The chip knows the main ALU is days away from corrupting the user's data. What now?",
        "Enter the `assist_alu.v`.",
        "We built a second, smaller, pristine ALU right next to the main one.",
        "Because this spare ALU has been asleep and power-gated for 10 years, its transistors are perfectly fresh.",
        "It can do math effortlessly in 5 nanoseconds.",
        "It serves as our Emergency Backup lane on the highway."
    ])

    add_slide("The Great Switch: The Guardband Controller", [
        "The `guardband_controller.v` is the traffic cop.",
        "It constantly watches the Canary. When the warning flag goes high, it takes swift action.",
        "It physically flips an electrical switch inside the pipeline.",
        ("It cuts the wire connecting to the dying main ALU.", 1),
        ("It seamlessly snaps the wire into the fresh Assist ALU.", 1),
        "It performs a live heart transplant on the CPU without ever pausing the computer."
    ], HERO_COLOR)

    add_slide("The Miracle of Cycle-Accuracy", [
        "Normally, if a computer detects a hardware error, it triggers an 'Interrupt'.",
        "It slams the brakes, throws all 7 stages of the pipeline into the trash (a Flush), saves the data, and restarts.",
        "This costs hundreds of clock cycles. Your phone freezes.",
        "Our Rescue Team does the swap combinationally entirely within the 10ns heartbeat.",
        "Stage 5 (EX2) simply catches the answer from the new wire instead of the old wire.",
        "Zero cycles lost. Zero pipeline flushes. Complete invisibility."
    ], HERO_COLOR)

    # =========================================================================
    # CHAPTER 4: THE SQUAD - QUAD CORE AND MEMORY
    # =========================================================================
    add_slide("Chapter 4: A Squad of Healers (Quad-Core)", [
        "Healing one brain is an achievement. Healing four working in tandem is revolutionary.",
        "We instantiated 4 identical CPU cores. Each has its own Canary, Rescue Team, and Pipeline.",
        "They all live on the same silicon chip.",
        "But 4 brains need to read code, and they need to write answers.",
        "We had to design an airtight Memory Architecture."
    ])

    add_slide("The Bookshelves: Private Instruction Memory", [
        "Imagine 4 chefs trying to read the same recipe book at the same time. Chaos.",
        "We solved this by giving each core its own Private Instruction Memory (`instr_mem.v`).",
        "It acts like a private bookshelf.",
        "Core 0 always knows exactly where its instructions are, and Core 3 never bumps into it.",
        "This keeps instruction fetching incredibly fast and conflict-free."
    ])

    add_slide("The Whiteboard: Shared Data Memory", [
        "While private books are great for reading, the cores need to share data.",
        "If Core 0 calculates your GPS coordinates, Core 1 might need to draw them on the screen.",
        "We built a Shared Data Memory (`shared_data_mem.v`). It is a giant central whiteboard.",
        "But this introduces extreme danger.",
        "What happens if Core 0 and Core 3 try to write a number into the exact same box at the exact same nanosecond?",
        "Electrical collision. Data scrambles. System crash."
    ], VILLAIN_COLOR)

    add_slide("The Referee: Round-Robin Arbitration", [
        "To let 4 fast brains write on 1 whiteboard safely, we built an 'Arbiter'—a hardware referee.",
        "We used a mathematically perfect strategy called 'Round-Robin'.",
        "The referee strictly points to the cores in a rapid circle every nanosecond: 'Core 0? Core 1? Core 2? Core 3?'",
        ("If Core 0 wants to write, the referee opens the door.", 1),
        ("If Core 0 and Core 3 both want to write, Core 0 goes first. Core 3 must wait in a tiny queue.", 1),
        "It guarantees 100% fairness and absolutely zero electrical collisions."
    ])

    add_slide("The Physical Medium: BRAM vs LUTs", [
        "We couldn't just build this whiteboard however we wanted. We had to obey physics.",
        "The FPGA chip has two ways to store memory:",
        ("1. LUTs (Loose Lego bricks): You can build memory out of generic gates, but it creates a massive spiderweb of wires that runs incredibly hot and slow.", 1),
        ("2. BRAM (Pre-built Lego walls): Solid, dedicated silicon blocks built perfectly for memory storage.", 1),
        "We wrote highly specific Verilog logic to force the compiler software (Vivado) to map our whiteboard directly into BRAM.",
        "This kept the design cool, small, and blisteringly fast."
    ])

    # =========================================================================
    # CHAPTER 5: THE REPORT CARD - PROVING IT WORKS
    # =========================================================================
    add_slide("Chapter 5: The Report Card", [
        "We have built a beautiful theory. But in engineering, a theory means nothing without mathematical proof.",
        "How do we prove to the world that our processor didn't slow down or drop instructions when we flipped the aging switch?",
        "We built a silent accountant.",
        "The Performance Monitor (`perf_monitor.v`) watches every single instruction that successfully finishes Stage 7 (Write Back).",
        "It calculates the ultimate truth: Instructions Per Cycle (IPC)."
    ], STORY_ACCENT)

    add_slide("The Math Problem: Division in Hardware", [
        "To calculate IPC, you have to divide: Total Instructions Retired ÷ Total Clock Ticks.",
        "There's a massive problem.",
        "Doing mathematical division in hardware is painfully slow. It takes 30 to 40 nanoseconds.",
        "If we tried to divide, we would violate our own 10ns heartbeat rule and crash our own chip."
    ])

    add_slide("The Clever Math Trick: Bit-Shifting", [
        "We used a time-honored engineering trick.",
        "We don't count forever and divide by a random number.",
        "We strictly count in a window of exactly 4096 clock cycles.",
        ("Why 4096? Because it is exactly 2 to the power of 12.", 1),
        "In binary, dividing by a power of 2 doesn't require complex math.",
        ("You just physically shift the wires over by 12 spaces (`>> 12`).", 1),
        ("This bit-shift takes exactly zero nanoseconds.", 1),
        "We calculate massive IPC division instantly, beating the 10ns clock effortlessly."
    ])

    add_slide("Building a Window: The VGA Dashboard", [
        "Having math in a black box doesn't help. We needed to show the human observers what the chip was doing.",
        "We built a hardware VGA Dashboard (`vga_dashboard.v`) to plug directly into a standard PC monitor.",
        "Standard computers use a 'Frame Buffer' (a gigabyte of memory storing every single pixel color).",
        "Our FPGA board doesn't have gigabytes. It has kilobytes.",
        "We had to draw a UI without using memory."
    ])

    add_slide("Drawing With Math, Not Memory", [
        "Our VGA controller draws shapes on the fly using pure procedural math.",
        "It mathematically tracks the invisible electron beam as it scans across the monitor.",
        "It constantly asks logical questions:",
        ("'Is the beam coordinates between X=100 and X=200? If yes, output Green voltage to the monitor wire.'", 1),
        "Because it renders entirely through mathematical logic, it uses 0 bytes of RAM.",
        "It successfully draws live Bar Graphs of the Core IPC, Aging Percentage, and box icons for all 4 cores at a smooth 60 Frames Per Second."
    ])

    # =========================================================================
    # CHAPTER 6: THE SCIENTIFIC METHOD - THE BASELINE
    # =========================================================================
    add_slide("Chapter 6: The Control Group", [
        "In physics and science, a brilliant solution is meaningless without a Control Group to compare it against.",
        "To prove the Self-Healing architecture worked, we cloned the entire project.",
        "We created the 'Baseline Uncompensated Processor'.",
        "It is exactly the same Quad-Core RV32IM processor, with one lethal difference:",
        ("We deleted the Canary (Replica).", 1),
        ("We deleted the Rescue Team (Assist ALU).", 1),
        "It is a normal, naked processor."
    ], VILLAIN_COLOR)

    add_slide("The Death of the Baseline", [
        "We boot up the Baseline Processor. We flip the Aging Switch.",
        "The Simulator wire-blocks the ALU. The math now arrives late, at 11ns.",
        "With no Canary to warn the system, Stage 5 (EX2) captures garbage data.",
        "The computer panics. To prevent saving corrupted garbage into memory, the pipeline hits the emergency brake.",
        "It intentionally drops the 'Valid' bit, effectively throwing the instruction in the trash."
    ], VILLAIN_COLOR)

    add_slide("The Stalling Waterfall", [
        "As the baseline throws instruction after instruction into the trash, they never reach Stage 7 (Write Back).",
        "The Performance Monitor accountant stops counting successes.",
        "Look at the VGA Monitor:",
        ("The 'Aging' bar hits maximum.", 1),
        ("The 'System IPC' bar visibly plummets to near zero.", 1),
        ("The Quad-Core boxes freeze.", 1),
        "The naked processor physically stalls and dies under the pressure of aging."
    ], VILLAIN_COLOR)

    add_slide("The Triumph of the Hero", [
        "Now, we boot up the Hero: The main Self-Healing Processor.",
        "We flip the exact same Aging Switch.",
        "The Canary screams. The Guardband Controller throws the switch.",
        "The logic seamlessly jumps to the fresh Assist ALUs.",
        "Look at the VGA Monitor:",
        ("The Quad-Core boxes instantly light up GREEN, proudly displaying they have safely re-routed.", 1),
        ("The System IPC Bar Graph remains PEGGED at 1.0 maximum.", 1),
        "The processor survived a lethal 10-year physical aging event without slowing down for a single nanosecond."
    ], HERO_COLOR)

    # =========================================================================
    # CHAPTER 7: BRINGING IT TO THE REAL WORLD
    # =========================================================================
    add_slide("Chapter 7: Making it Real (The FPGA Limits)", [
        "Simulating a computer in software is easy. Forcing real electricity through real copper is hard.",
        "We synthesized (melted) this design into a real Xilinx Artix-7 FPGA board.",
        "To do this, we used an XDC file (`artix7_constraints.xdc`).",
        "The XDC file tells the compiler software exactly which physical metal pins map to our logical wires.",
        "During this translation, we hit three massive walls of physics."
    ])

    add_slide("Hurdle 1: The BRAM Reset Blockade", [
        "The problem: We originally coded our pipeline registers with 'Asynchronous Resets'.",
        ("This acts like a global panic button that resets the wire instantly, ignoring the heartbeat.", 1),
        ("Physical BRAM blocks on the Xilinx chip DO NOT physically possess this panic button.", 1),
        ("The compiler screamed: 40 'Critical Errors', warning of data corruption because the silicon couldn't match the code.", 1),
        "The Heroic Fix:",
        ("We went back and rewrote every single pipeline stage to use 'Synchronous Resets'.", 1),
        ("By tying the reset strictly to the heartbeat, the compiler smoothly slid our memory directly into the physical blocks. 0 Errors." ,1)
    ])

    add_slide("Hurdle 2: The Two Heartbeats", [
        "The problem: We had two different heartbeats. The CPU runs at 100MHz. The VGA monitor requires 25MHz.",
        ("When data transfers between two different rhythms, the physical router software panics because it can't guarantee safety.", 1),
        "The Heroic Fix:",
        ("We simply tapped the 2nd bit of a 100MHz counter, generating a perfect math-locked Divide-by-4 (25MHz).", 1),
        ("We wrote a constraint (`create_generated_clock`) in the XDC file.", 1),
        ("This officially proved to the router that the heartbeats were mathematically locked together. The timing errors vanished.", 1)
    ])

    add_slide("Hurdle 3: Fighting Impossible Speed", [
        "The problem: The router threw massive timing failures trying to route copper to the physical status LEDs in under 10ns.",
        "The Heroic Fix: Engineering Common Sense.",
        ("An LED is purely a visual indicator for human eyes.", 1),
        ("Human eyes operate in milliseconds (millions of nanoseconds).", 1),
        ("It is physically impossible for a human to notice if an LED turns on in 10ns vs 200ns.", 1),
        ("We added a `set_false_path` constraint, telling the router to stop fighting physics on the LEDs.", 1),
        ("It cleared the final board warnings forever.", 1)
    ])

    # =========================================================================
    # CHAPTER 8: CONCLUSION
    # =========================================================================
    add_slide("Chapter 8: The Resolution", [
        "We set out to build a computer that survives the ravages of time.",
        "We successfully designed a Quad-Core RV32IM processor entirely from scratch.",
        "We introduced a microscopic shadow system capable of detecting failure before it strikes.",
        "We performed live, sub-10 nanosecond combinational routing to bypass damaged silicon without ever stopping the user's software.",
        "We verified its perfection mathematically with an IPC Performance Monitor.",
        "This is the blueprint for how the next generation of data centers and processors will survive in an aging world."
    ], HERO_COLOR)

    add_slide("The End", [
        "Thank you for listening to the story of the Self-Healing Processor.",
        "",
        "We would now be happy to dive into the deep technical specifics and answer any questions regarding:",
        "- The RV32IM DSP Multiplier inference.",
        "- Synthesis SLACK reporting and timing analysis.",
        "- Board voltage configurations and constraints."
    ], PRIMARY)

    prs.save("D:/Project/Ultimate_Story_Presentation.pptx")
    print("Story Presentation saved to D:/Project/Ultimate_Story_Presentation.pptx")

if __name__ == '__main__':
    create_story_presentation()

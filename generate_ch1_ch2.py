import docx
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Inches

print("Opening template...")
doc = docx.Document("D:/Project/Front_Pages_RISCV_Formatted.docx")

abstract_idx = -1
for i, p in enumerate(doc.paragraphs):
    if "ABSTRACT" in p.text.strip().upper():
        abstract_idx = i
        break

if abstract_idx != -1:
    print("Deleting old content...")
    for p in doc.paragraphs[abstract_idx:]:
        p._element.getparent().remove(p._element)

for tbl in list(doc.tables):
    tbl._element.getparent().remove(tbl._element)

def add_heading(text, level=1):
    try:
        h = doc.add_heading(text, level=level)
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER if level == 1 else WD_ALIGN_PARAGRAPH.LEFT
        for run in h.runs:
            run.font.color.rgb = docx.shared.RGBColor(0, 0, 0)
    except KeyError:
        h = doc.add_paragraph(text)
        h.style = 'Normal'
        for r in h.runs: r.bold = True
    return h

def add_para(text):
    p = doc.add_paragraph(text)
    # Don't try to inherit 'Normal' by string, default handles it perfectly based on template's settings
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

print("Writing Abstract & Chapters 1 & 2...")

add_heading("ABSTRACT", level=1)
add_para("As semiconductor fabrication technology advances deep into the nanometer regime, the physical reliability of silicon transistors has become a critical bottleneck in high-performance computing. Integrated circuits are increasingly susceptible to hardware degradation mechanisms, primarily Negative Bias Temperature Instability (NBTI), Hot Carrier Injection (HCI), and Time-Dependent Dielectric Breakdown (TDDB). Under continuous thermal and operational stress, these mechanisms gradually increase the threshold voltage of P-MOSFET transistors. Over years of operation, this physical degradation translates into increased critical path delays within the processor's combinational datapath. If these accumulated delays exceed the strictly defined clock period, timing violations occur. This manifests as catastrophic system failures, data corruption, and processor stalling, fundamentally limiting the operational lifespan of mission-critical embedded systems, edge computing devices, and datacenters.")
add_para("Traditional methodologies for mitigating silicon aging typically rely on worst-case 'voltage guardbanding'. In this classic approach, processors are supplied with excessively high operating voltages when they are brand new. This extra voltage provides a comfortable timing margin that guarantees the processor will continue to meet timing constraints even as it physically slows down over a decade of use. However, these static guardbands result in tremendous energetic waste, dramatically increasing dynamic and static power consumption. The resulting thermal dissipation further accelerates the exact aging mechanisms they are designed to mitigate, creating a destructive feedback cycle.")
add_para("To break this paradigm, this project presents the architectural design, Register Transfer Level (RTL) implementation, and physical field-programmable gate array (FPGA) validation of a deeply pipelined 'Self-Healing' Quad-Core RISC-V (RV32IM) Microprocessor. By abandoning static voltage guardbands, the proposed architecture introduces an intelligent, completely dynamic in-situ compensation framework. At the heart of this system lies a novel physical 'Replica Delay Monitor'—a shadow timing path explicitly synthesized into the Execution (EX) stages of the processor. This shadow path is meticulously engineered to be slightly slower than the processor's true critical arithmetic logic unit. Consequently, as the silicon physically degrades, the replica circuit fails first, acting as a highly sensitive temporal tripwire that detects structural wear out before it can corrupt the main processor execution.")
add_para("Upon detecting an imminent timing violation, the integrated Guardband Controller actively intercepts the executing instruction stream. Rather than globally halting the pipeline or increasing the voltage, the controller dynamically sheds thermal and logic loads by rerouting intensive, multi-cycle DSP operations away from the degraded cores. These operations are seamlessly executed by a dedicated, lightweight Assist ALU network. This dynamic load-shedding enables the degraded cores to complete their clock cycles safely within the remaining timing margin.")
add_para("The entire Quad-Core Self-Healing system was modeled in Verilog HDL and deployed onto the Xilinx Artix-7 (XC7A100T) FPGA platform on the Nexys A7 development board. Real-time metrics, including the physical Instructions Per Cycle (IPC) throughput, simulated aging accumulation, and instantaneous core stalling telemetry, are visually rendered via a structurally synthesized VGA graphics engine. Synthesis results corroborate the efficiency of the architecture, demonstrating a power consumption footprint of merely 0.177 Watts and zero failing timing endpoints with an aggressively optimized 100 MHz clock domain. Ultimately, this research provides a scalable, exceptionally fault-tolerant silicon architecture capable of autonomous self-preservation in extreme computing environments.")
doc.add_page_break()

add_heading("CHAPTER 1", level=1)
add_heading("INTRODUCTION TO RISC-V AND HARDWARE AGING", level=1)
add_heading("1.1 Evolution of Instruction Set Architectures", level=2)
add_para("The Instruction Set Architecture (ISA) serves as the fundamental boundary and communicative bridge between the software domain and the underlying hardware execution engine. Historically, the semiconductor industry has been dominated by proprietary, closed-source ISAs. The x86 architecture, initially developed by Intel and heavily expanded by AMD, established a near-monopoly in the desktop and server computational sectors. This Complex Instruction Set Computer (CISC) design paradigm utilizes highly intricate, variable-length instructions that perform multi-step operations in singular commands, heavily shifting the complexity burden onto the hardware decoder.")
add_para("Conversely, ARM (Advanced RISC Machines) pioneered the commercialization of proprietary Reduced Instruction Set Computer architectures. Leveraging fixed-length, simplified instructions, ARM processors revolutionized the mobile and embedded markets through exceptional power efficiency. However, the strict proprietary licensing models, extreme associated intellectual property (IP) costs, and the inability of academic researchers to structurally modify the core architectures heavily stagnated independent microprocessor innovation.")
add_para("The genesis of the RISC-V architecture in 2010 by researchers at the University of California, Berkeley, shattered these historical limitations. Unlike x86 and ARM, RISC-V is an open-standard, royalty-free architecture. Driven by the RISC-V International foundation, the ISA is characterized by its modularity, extreme simplicity, and limitless extensibility. The base specification (RV32I) defines a minimalist integer-only instruction set comprising fewer than 50 base instructions. Designers can arbitrarily append standardized extensions—such as 'M' for hardware integer Multiplication and Division, 'F' for single-precision Floating-Point operations, and 'A' for Atomic memory accesses—to tailor the silicon footprint perfectly to the target application. This open democratisation has positioned RISC-V as the unprecedented standard for academic research, government hardware security initiatives, and next-generation commercial high-performance silicon development.")

add_heading("1.2 The Physics of Silicon Degradation", level=2)
add_para("As Moore's Law relentlessly drives the miniaturization of Complementary Metal-Oxide-Semiconductor (CMOS) fabrication processes, the physical dimensions of transistors have scaled down to atomic boundaries. Modern FinFET and Gate-All-Around (GAA) architectures feature gate oxide dielectrics that are literally just a few atoms thick. Under continuous electrical operation, these extreme geometries are subjected to tremendous electric fields and thermal stress, leading to unavoidable physical degradation over the lifespan of the integrated circuit.")
add_para("The two catastrophic aging phenomena threatening modern silicon are Negative Bias Temperature Instability (NBTI) and Hot Carrier Injection (HCI). NBTI predominantly affects P-channel MOSFETs. When a negative bias voltage is applied to the gate under elevated operating temperatures, silicon-hydrogen (Si-H) bonds at the critical silicon-oxide interface strip apart. This generates physical 'interface traps'—microscopic defects that capture free charge carriers. As these charge carriers accumulate in the defects, they inherently resist the flow of current, permanently shifting the threshold voltage (Vth) of the transistor upwards.")
add_para("Similarly, HCI fundamentally damages the transistor structure when highly energized electrons ('hot' carriers) gain sufficient kinetic momentum to shatter the physical dielectric boundary and become permanently lodged in the gate oxide. Collectively, these physical defects severely degrade the transistor's drive current capability. From a digital timing perspective, a degraded drive current dictates that the logic gate requires more picoseconds to transition its output voltage from a logical 0 to a logical 1.")
add_para("In an aggressively clocked, high-performance microprocessor running at hundreds of megahertz or gigahertz, the timing budget is rigorously absolute. If the cumulative transition delays within a critical arithmetic logic unit cause the electronic signal to arrive at the capturing flip-flop even one picosecond after the rising edge of the system clock, a timing violation is formally registered. The flip-flop subsequently captures metastable, incorrect garbage data, immediately executing undefined behaviour that manifests as complete system failure, data corruption, and catastrophic software stalling.")

add_heading("1.3 Classical Mitigation: Voltage Guardbands", level=2)
add_para("The semiconductor industry has historically approached the existential threat of hardware aging through the implementation of rigid 'Voltage Guardbanding'. In this paradigm, pre-silicon timing analysis calculates the theoretical worst-case timing delay that the processor will experience at the end of its 10-year projected lifespan. To guarantee that the processor continues to operate during its final year, engineers permanently elevate the continuous supply voltage (VDD) delivered to the processor from the moment it is manufactured.")
add_para("While this brute-force approach guarantees timing margin, it is ruinously inefficient. Supplying excess voltage to pristine, brand-new silicon exponentially magnifies the dynamic and static power dissipation of the chip for years, generating significant unwarranted thermal output. Ironically, because temperature is the primary catalyst for NBTI and HCI degradation, this intense thermal output vastly accelerates the very physical aging mechanisms the guardband was implemented to protect against. This destructive cycle emphasizes the critical necessity for a dynamic, intelligent self-healing paradigm that abandons static guardbands entirely, detecting failures exactly as they unfold in the silicon substrate.")
doc.add_page_break()

add_heading("CHAPTER 2", level=1)
add_heading("LITERATURE REVIEW AND BASELINE METRICS", level=1)

add_heading("2.1 Review of Dynamic Voltage and Frequency Scaling (DVFS)", level=2)
add_para("Dynamic Voltage and Frequency Scaling (DVFS) represents the contemporary standard for runtime power management and indirect aging mitigation. In DVFS-enabled systems, external power management integrated circuits aggressively monitor the thermal and computational load of the processor. If thermal limits are breached, the DVFS controller artificially throttles the operating clock frequency. Because timing delays are proportionate to the clock period, a lowered frequency provides the processor with drastically more time to finish logic path computation, superficially 'fixing' aging delays.")
add_para("However, DVFS possesses critical functional drawbacks. Firstly, throttling the clock frequency globally reduces the Instructions Per Cycle (IPC) throughput of the entire integrated circuit, heavily penalizing system-wide performance. Secondly, DVFS operates entirely blindly—it relies on theoretical thermal models and external software heuristics rather than interrogating the actual physical condition of the combinational logic gates. Consequently, DVFS is fundamentally a reactive power-management tool rather than a precise, in-situ hardware compensation framework.")

add_heading("2.2 Concept of In-Situ Delay Monitoring", level=2)
add_para("In recent academic literature, 'in-situ' timing monitoring has emerged as a revolutionary approach to replacing blind voltage guardbands. Rather than assuming the processor will fail, in-situ methods deploy microscopic physical sensors directly alongside the most critical logical datapaths in the silicon. The most prominent iteration of this is the 'Shadow Latch' or 'Replica Path' architecture.")
add_para("In a standard processor, a critical computational path—such as a 32-bit Carry-Lookahead Adder within the Execution stage—culminates at a primary flip-flop. In an in-situ monitored processor, a secondary 'shadow' flip-flop is placed immediately adjacent to the primary flip-flop. The signal heading to this shadow flip-flop is artificially delayed by a precise sequence of dummy buffer gates. Therefore, if the silicon aging delay causes the logic signal to arrive dangerously late, it will correctly meet the timing requirements for the primary flip-flop but entirely fail to meet the requirements for the deliberately delayed shadow flip-flop. By performing an XOR operation between the output of the primary and shadow flip-flops, the hardware can instantaneously flag an 'Imminent Timing Violation' (ITV) warning signal exactly one clock cycle before a true catastrophic system failure takes place.")

add_heading("2.3 Execution Stage Complexities and Pipeline Stalls", level=2)
add_para("Once an ITV signal is generated, the processor must mitigate the impending delay. Standard literature typically dictates a 'Pipeline Replay' or 'Stall' methodology. If the shadow latch detects a delay, the central control unit halts the instruction fetch sequence, freezing the processor to allow the currently executing instruction an extra clock cycle to traverse the highly deteriorated datapath. While this successfully prevents mathematical corruption, it drastically destroys the performance of the system.")
add_para("In deeply pipelined micro architectures—such as the 7-stage design utilized in this project—inserting random, unpredicted hardware stalls generates severe pipeline bubbles. If an aging core is forced to stall the pipeline by 50% for complex instructions, its physical throughput is cleaved in half. Furthermore, structurally, stalling a core frequently disrupts standard bus protocols (like AXI4) and memory interconnects, causing cascading system instability in multi-core environments.")

add_heading("2.4 Objectives of the Proposed Architecture", level=2)
add_para("To decisively address the performance destruction caused by traditional DVFS throttling and conventional pipeline stalling, this technical project sets forth the following rigorous objectives:")
add_para("1. Design and synthesize a fully custom, extremely optimized 7-stage pipelined Quad-Core RV32IM processor, completely omitting static voltage guardbands.")
add_para("2. Implement physical, hardware-level Replica Delay Monitors directly on the critical execution pathways to autonomously flag instantaneous silicon degradation.")
add_para("3. Develop a novel Guardband Controller architecture that intercepts delay faults. Rather than stalling the processor, this controller will intelligently execute dynamic load-shedding, functionally rerouting highly intensive DSP operations to a cluster of secondary, unstressed Assist ALUs.")
add_para("4. Validate the self-healing capability of the processor natively on physical silicon by deploying the entire multi-core complex onto a Xilinx Artix-7 FPGA.")
add_para("5. Visually demonstrate the capability of the hardware using a real-time, procedurally generated VGA structural dashboard, rendering exact comparisons between the catastrophic stalls of an aging baseline processor and the fault-tolerant throughput of the Self-Healing design.")

add_para("\n\n[INSERT VIVADO RTL DIAGRAM HERE]")

doc.save("D:/Project/Final_Report_Part1_RISCV.docx")
print("Saved D:/Project/Final_Report_Part1_RISCV.docx")

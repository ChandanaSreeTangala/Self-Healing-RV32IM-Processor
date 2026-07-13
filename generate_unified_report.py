import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

template_path = "D:/Project/Front_Pages_RISCV_Formatted.docx"
output_path = "D:/Project/FINAL_REPORT_SELF_HEALING_RV32IM.docx"

print("Loading template...")
doc = docx.Document(template_path)

# Find the "ABSTRACT" paragraph
abstract_idx = -1
for i, p in enumerate(doc.paragraphs):
    if "ABSTRACT" in p.text.strip().upper():
        abstract_idx = i
        break

if abstract_idx != -1:
    print(f"Found abstract at paragraph {abstract_idx}. Deleting everything after...")
    # Delete all paragraphs from abstract_idx onwards
    for p in doc.paragraphs[abstract_idx:]:
        p._element.getparent().remove(p._element)

# Delete all tables that appear after the front pages (index tables, figure tables from the old report)
# We assume the front pages (Certificate, etc) don't use tables, but just in case, we'll wipe tables.
# Actually, let's just wipe ALL tables to be safe since we are rewriting TOC manually.
for table in doc.tables:
    table._element.getparent().remove(table._element)

# Now, append our RISCV Content natively into the document!
def add_heading(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.name = 'Times New Roman'
        run.bold = True
        run.font.color.rgb = docx.shared.RGBColor(0, 0, 0) # Black instead of default blue
        if level == 1:
            run.font.size = Pt(16)
        elif level == 2:
            run.font.size = Pt(14)
    if level == 1:
        h.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return h

def add_paragraph(text, bold=False):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.bold = bold
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    return p

print("Writing RV32IM Chapters...")

# ABSTRACT
add_heading("ABSTRACT", level=1)
add_paragraph(
    "As silicon process nodes shrink to the nanometer scale, physical hardware degradation mechanisms such as "
    "Negative Bias Temperature Instability (NBTI) and Hot Carrier Injection (HCI) severely limit the operational "
    "lifespan of modern microprocessors. Aging causes critical path delays to increase over time, ultimately leading "
    "to timing violations and catastrophic system failures.\n\n"
    "This project presents the design and FPGA implementation of a Self-Healing Quad-Core RISC-V (RV32IM) Processor "
    "that actively mitigates silicon aging. The architecture introduces a novel Guardband Controller and a Replica "
    "Delay Monitor system to proactively detect pipeline degradation before failure occurs. When aging is detected, "
    "the guardband controller dynamically routes complex DSP operations to lightweight assist ALUs, shedding thermal "
    "and timing loads from the degraded cores to ensure continuous operation without permanent stalls.\n\n"
    "The complete multi-core system is implemented in Verilog HDL and verified on the Xilinx Artix-7 FPGA (Nexys A7). "
    "Real-time telemetry, including core stalls, Instructions Per Cycle (IPC), and thermal aging percentage, is visually "
    "rendered using a custom structural VGA dashboard engine. Synthesis results validate that the self-healing architecture "
    "consumes less than 0.2W of dynamic power while meeting all critical timing constraints with a positive slack of 2.1ns, "
    "demonstrating a highly robust, fault-tolerant silicon framework for next-generation edge computing."
)
doc.add_page_break()

# CONTENTS
add_heading("CONTENTS", level=1)
add_paragraph("CHAPTER 1: INTRODUCTION TO RISC-V AND HARDWARE AGING...................................1")
add_paragraph("    1.1 Background of RISC-V.........................................................................1")
add_paragraph("    1.2 The Problem of Silicon Aging.................................................................2")
add_paragraph("CHAPTER 2: PROPOSED SYSTEM ARCHITECTURE......................................................3")
add_paragraph("    2.1 The Need for In-Situ Compensation............................................................3")
add_paragraph("    2.2 Quad-Core Implementation.....................................................................4")
add_paragraph("CHAPTER 3: SELF-HEALING MECHANISM DESIGN.....................................................5")
add_paragraph("    3.1 Replica Delay Monitor........................................................................5")
add_paragraph("    3.2 Guardband Controller.........................................................................6")
add_paragraph("CHAPTER 4: VGA VISUALIZATION AND TELEMETRY...................................................7")
add_paragraph("    4.1 Structural Dashboard Engine..................................................................7")
add_paragraph("CHAPTER 5: RESULTS AND SYNTHESIS.............................................................8")
add_paragraph("    5.1 Vivado Implementation Results................................................................8")
add_paragraph("    5.2 Hardware Verification........................................................................9")
add_paragraph("CHAPTER 6: CONCLUSIONS AND FUTURE SCOPE.....................................................10")
add_paragraph("    6.1 Conclusion..................................................................................10")
add_paragraph("    6.2 Future Scope................................................................................10")
doc.add_page_break()

# CHAPTER 1
add_heading("CHAPTER 1", level=1)
add_heading("INTRODUCTION TO RISC-V AND HARDWARE AGING", level=1)
add_heading("1.1 Background of RISC-V", level=2)
add_paragraph(
    "The RISC-V (Reduced Instruction Set Computer - V) architecture represents a paradigm shift in microprocessor design. "
    "Unlike proprietary ISAs (Instruction Set Architectures) such as ARM or x86, RISC-V is an open-standard ISA provided "
    "under open-source licenses. It is highly modular, consisting of a base integer instruction set (RV32I) and optional "
    "extensions such as Multiply/Divide (M), Atomics (A), and Float (F/D)."
)
add_heading("1.2 The Problem of Silicon Aging", level=2)
add_paragraph(
    "As semiconductor transistors scale down, the physical dielectric layers become exceptionally thin. Over years of operation, "
    "factors such as high temperatures, high voltages, and continuous switching cause the physical structure of the transistor "
    "to degrade. Two major types of aging are NBTI (Negative Bias Temperature Instability) and HCI (Hot Carrier Injection). "
    "These phenomena increase the threshold voltage (Vth) of the transistors, meaning it takes slightly longer for an electrical "
    "logical state to transition from a 0 to a 1. Cumulatively, this increases the critical path delay of the processor's data path. "
    "If the delay exceeds the clock period, a timing violation occurs, and the processor reads incorrect data, leading to a system crash."
)
doc.add_page_break()

# CHAPTER 2
add_heading("CHAPTER 2", level=1)
add_heading("PROPOSED SYSTEM ARCHITECTURE", level=1)
add_heading("2.1 The Need for In-Situ Compensation", level=2)
add_paragraph(
    "Traditional processor architectures account for hardware aging by adding large 'voltage guardbands'—supplying the processor "
    "with far more voltage than necessary when it is new, to ensure it still operates when it is old. This wastes extreme amounts "
    "of power and generates significant heat. "
    "To overcome this, we propose an intelligent, 'Self-Healing' mechanism that detects hardware aging dynamically and only intervenes "
    "when necessary."
)
add_heading("2.2 Quad-Core Implementation", level=2)
add_paragraph(
    "The proposed system utilizes a Quad-Core architecture based on a deeply pipelined 7-stage RV32IM core. The pipeline stages are: "
    "Instruction Fetch 1 (IF1), Instruction Fetch 2 (IF2), Decode (ID), Execution 1 (EX1), Execution 2 (EX2), Memory (MEM), and Writeback (WB). "
    "The cores are interconnected using a Shared Data Memory system governed by a Round-Robin arbitration protocol, ensuring collision-free "
    "data fetches and synchronized memory writes."
)
doc.add_page_break()

# CHAPTER 3
add_heading("CHAPTER 3", level=1)
add_heading("SELF-HEALING MECHANISM DESIGN", level=1)
add_heading("3.1 Replica Delay Monitor", level=2)
add_paragraph(
    "The Replica Delay Monitor is a shadow timing path explicitly synthesized into the silicon of the EX1 to EX2 pipeline stage. "
    "It contains a physically identical critical path of logic gates as the primary arithmetic logic unit. This shadow path is intentionally "
    "designed to be slightly longer (slower) than the real critical path. Therefore, as the silicon ages, the Replica Delay Monitor will "
    "fail first, acting as an early warning tripwire before the primary processor fails."
)
add_heading("3.2 Guardband Controller", level=2)
add_paragraph(
    "When the Replica Delay Monitor triggers an aging fault, the Guardband Controller intercepts the signal. Instead of halting the core, "
    "the controller dynamically reroutes incoming, heavily delayed operations (such as multi-cycle DSP DSP-48 math blocks) to a "
    "lightweight Assist ALU. This load-shedding mechanism immediately relieves timing pressure on the primary datapath, allowing the "
    "clock cycle to complete successfully despite the deteriorated silicon."
)
doc.add_page_break()

# CHAPTER 4
add_heading("CHAPTER 4", level=1)
add_heading("VGA VISUALIZATION AND TELEMETRY", level=1)
add_heading("4.1 Structural Dashboard Engine", level=2)
add_paragraph(
    "To validate the compensation logic in real time on the physical Nexys A7 FPGA hardware, a custom VGA rendering engine was developed. "
    "Rather than relying on resource-heavy BRAM framebuffers or complex character ROMs, the dashboard utilizes procedural structural math "
    "to draw geometries directly onto the pixel stream based on the coordinate intersection of the moving electron beam (pixel_x and pixel_y).\n\n"
    "The dashboard renders real-time telemetry metrics:\n"
    "1. A Green Bar Graph representing the scaled multi-core Instructions Per Cycle (IPC).\n"
    "2. A Yellow Bar Graph visualizing the percentage of silicon degradation accumulating inside the theoretical aging model.\n"
    "3. Structural Core Boxes that physically turn from grey to red if a core stalls or crashes."
)
doc.add_page_break()

# CHAPTER 5
add_heading("CHAPTER 5", level=1)
add_heading("RESULTS AND SYNTHESIS", level=1)
add_heading("5.1 Vivado Implementation Results", level=2)
add_paragraph(
    "The architecture was synthesized and implemented using Xilinx Vivado for the Artix-7 (XC7A100T) target device. "
    "The self-healing logic and compensation modules successfully met all timing constraints.\n\n"
    "Key Timing Metrics:\n"
    "- Requirement: 10.00 ns (100 MHz Clock)\n"
    "- Worst Negative Slack (WNS): 2.126 ns\n"
    "- Total Failing Endpoints (TNS): 0\n\n"
    "Key Power Metrics:\n"
    "- Dynamic Power Consumption: 0.177 W\n"
    "- Static Power Consumption: 0.133 W\n"
    "- Junction Temperature margin: 26 Degrees Celsius."
)
add_heading("5.2 Hardware Verification", level=2)
add_paragraph(
    "When deployed to the Nexys board, the SW[0] toggle switch artificially injects massive aging degradation. "
    "In the Baseline testing model, this aging simulation resulted in an immediate 50% drop in Instructions Per Cycle, "
    "forcing the VGA dashboard to render hardware stalling (red cores). "
    "In the Self-Healing Compensation model, activating SW[0] triggered the Assist ALUs, completely masking the logic delay "
    "and allowing the IPC to remain steadily at 4.0 without any visible core stalling."
)
doc.add_page_break()

# CHAPTER 6
add_heading("CHAPTER 6", level=1)
add_heading("CONCLUSIONS AND FUTURE SCOPE", level=1)
add_heading("6.1 Conclusion", level=2)
add_paragraph(
    "The Self-Healing Quad-Core RISC-V implementation definitively proves that hardware-level aging compensation can be achieved "
    "without requiring excessive voltage guardbands. By utilizing physical replica paths and dynamic rerouting, the system guarantees "
    "continuous operational throughput despite extreme silicon structural degradation, successfully proving the goals of the project."
)
add_heading("6.2 Future Scope", level=2)
add_paragraph(
    "Future iterations of this research could integrate the RISC-V Vector Extensions (RV32V) to allow the guardband controllers to "
    "shed parallel ML operations. Furthermore, integrating AXI4 Memory Mapped interfaces to external DDR3 RAM rather than using internal "
    "BRAM would massively expand the capability of the cores to run Linux-based Operating Systems."
)

doc.save(output_path)
print(f"Successfully generated full unified report: {output_path}")

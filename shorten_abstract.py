import docx

doc_path = "D:/Project/FINAL_BTECH_REPORT_SELF_HEALING_RV32IM.docx"
print("Loading document...")
doc = docx.Document(doc_path)

abstract_idx = -1
for i, p in enumerate(doc.paragraphs):
    if p.text.strip().upper() == "ABSTRACT":
        abstract_idx = i
        break

if abstract_idx != -1:
    print("Found Abstract, applying shortened version...")
    new_abstract = [
        "As semiconductor fabrication technology advances deep into the nanometer regime, physical degradation mechanisms like Negative Bias Temperature Instability (NBTI) and Hot Carrier Injection (HCI) critically limit microprocessor lifespan by increasing combinational path delays and causing fatal timing violations.",
        "To mitigate this without relying on thermally destructive and inefficient static voltage guardbands, this project presents the Register Transfer Level (RTL) design and FPGA implementation of a 'Self-Healing' Quad-Core RISC-V (RV32IM) Microprocessor. The architecture introduces a completely dynamic in-situ compensation framework centered around a novel 'Replica Delay Monitor'. This shadow timing path, explicitly synthesized into the Execution stages, acts as a highly sensitive temporal tripwire to autonomously detect structural wear-out before mathematical corruption occurs.",
        "Upon detecting an imminent timing violation, an integrated Guardband Controller actively intercepts the executing instruction stream. It dynamically reroutes intensive, multi-cycle DSP operations away from degraded cores to a lightweight Assist ALU network, enabling the system to safely complete clock cycles without introducing destructive pipeline stalls.",
        "The complete multi-core system is successfully verified on the Xilinx Artix-7 (XC7A100T) FPGA on the Nexys A7 development board. Real-time telemetry, including core stalls, Instructions Per Cycle (IPC), and aging accumulation, is visually rendered via a custom structural VGA graphics engine. Synthesis results demonstrate an exceptionally fault-tolerant silicon framework consuming merely 0.177 Watts with zero failing timing endpoints at a 100 MHz clock domain."
    ]

    target_paras = doc.paragraphs[abstract_idx+1 : abstract_idx+6]
    
    # Overwrite text to preserve exact Justify and font settings natively
    for i, text in enumerate(new_abstract):
        target_paras[i].text = text
        # re-apply justified format if .text overwrites run styling
        target_paras[i].alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.JUSTIFY
        for run in target_paras[i].runs:
            run.font.name = 'Times New Roman'
            run.font.size = docx.shared.Pt(12)
            
    # Delete the 5th old paragraph entirely to shrink it
    p_to_delete = target_paras[4]
    p_to_delete._element.getparent().remove(p_to_delete._element)
    
    doc.save(doc_path)
    print("Successfully shortened abstract and saved.")
else:
    print("Error: Could not find ABSTRACT heading.")

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor

def create_presentation():
    prs = Presentation()
    
    # Define common colors
    TITLE_COLOR = RGBColor(41, 128, 185)  # Professional Blue
    TEXT_COLOR = RGBColor(44, 62, 80)     # Dark Gray
    ACCENT_COLOR = RGBColor(231, 76, 60)  # Red for aging/critical points
    GREEN_COLOR = RGBColor(39, 174, 96)   # Green for healed/working

    # -------------------------------------------------------------
    # Slide 1: Title
    # -------------------------------------------------------------
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Self-Healing Quad-Core RV32IM System"
    title.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    title.text_frame.paragraphs[0].font.bold = True
    
    subtitle.text = "Adaptive EX-Stage Aging Compensation on Xilinx Artix-7\nHardware Verification & Baseline Analysis"
    subtitle.text_frame.paragraphs[0].font.color.rgb = TEXT_COLOR

    # -------------------------------------------------------------
    # Slide 2: Project Objectives
    # -------------------------------------------------------------
    bullet_slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "Project Objectives"
    title_shape.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    tf = body_shape.text_frame
    tf.text = "Primary Goal: Design an adaptive, self-healing processor architecture resilient to silicon aging."
    p = tf.add_paragraph()
    p.text = "Develop a Quad-Core RV32IM processor with standard 7-stage pipelining."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Implement real-time synthetic aging (delay injection) mapped specifically to the Execute (EX) stage."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Design a Guardband Controller & Replica Delay Monitor to detect and re-route logic BEFORE failure occurs."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Ensure 0% throughput-drop (constant IPC) during catastrophic timing degradation."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Eliminate all physical Xilinx Synthesis DRC / Timing errors for pure silicon deployment."
    p.level = 1

    # -------------------------------------------------------------
    # Slide 3: Core Architecture & Memory
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "System Architecture: Quad-Core RV32IM"
    title_shape.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    tf = body_shape.text_frame
    tf.text = "Pipeline Structure"
    
    p = tf.add_paragraph()
    p.text = "7-Stage Pipeline: IF1, IF2, ID, EX1, EX2, MEM, WB"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "In-order, single-issue architecture with generic structural hooks."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Hardware DSPs inferred for multiplication (RV32M)."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Decentralized vs Shared Memory"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "Instruction Memory: Private 4KB BRAM arrays per core."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Data Memory: Shared globally using Round-Robin structural arbitration."
    p.level = 1

    # -------------------------------------------------------------
    # Slide 4: The Threat - Silicon Aging
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "The Threat: Silicon Aging & Delay"
    title_shape.text_frame.paragraphs[0].font.color.rgb = ACCENT_COLOR
    
    tf = body_shape.text_frame
    tf.text = "Negative Bias Temperature Instability (NBTI) & Electromigration"
    p = tf.add_paragraph()
    p.text = "As processors operate, threshold voltages shift, causing transistors to switch slower over years of use."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Eventually, logic paths exceed the physical clock period (e.g., >10ns), resulting in Setup Violations and dropped data."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Our Injection Strategy:"
    p.level = 0
    p = tf.add_paragraph()
    p.text = "aging_model.v dynamically throttles the arrival time of results between EX1 and EX2."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Triggered via the generic board switch (sw_aging_en), emulating decades of degradation instantly."
    p.level = 1

    # -------------------------------------------------------------
    # Slide 5: The Cure - Adaptive Gaurdband Recovery
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "The Cure: Guardband Recovery"
    title_shape.text_frame.paragraphs[0].font.color.rgb = GREEN_COLOR
    
    tf = body_shape.text_frame
    tf.text = "Zero-Throttling Self-Healing Process"
    p = tf.add_paragraph()
    p.text = "Replica Delay Monitor: A specialized delay line that is intentionally slightly slower than the main CPU logic."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "If the replica line begins to randomly fail, the core knows physical failure on the main path is imminent."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Guardband Controller: Acts as the traffic director."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "When the margin warning trips, it dynamically redirects ALL execution traffic to a pristine bypass ALU (assist_alu.v)."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Result: The processor maintains 100MHz safely without losing a single clock cycle or flushing the pipeline."
    p.level = 1

    # -------------------------------------------------------------
    # Slide 6: The Baseline Comparison
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "Controlled Comparison: The Baseline Processor"
    title_shape.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    tf = body_shape.text_frame
    tf.text = "To prove the efficacy, a separate Uncompensated Processor project was synthesized."
    p = tf.add_paragraph()
    p.text = "Stripped Architecture:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "No Guardband Controller, No Replica, No Assist ALU."
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Behavior under Aging Switch:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Without healing, the combinational delay physically exceeds the 10ns clock."
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Instructions violently drop 'valid' states to prevent corruption (Stall State)."
    p.level = 2
    p = tf.add_paragraph()
    p.text = "The 7-segment display and VGA graphs visibly plummet as IPC drops towards zero."
    p.level = 2

    # -------------------------------------------------------------
    # Slide 7: Physical Synthesis & DRC Closure
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "Physical Verification & Board Closure"
    title_shape.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    tf = body_shape.text_frame
    tf.text = "Synthesized across Vivado using strict 10ns boundaries."
    p = tf.add_paragraph()
    p.text = "Synchronous Block RAM (BRAM):"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Converted all CPU and Memory addresses entirely to asynchronous-free nets, silencing REQP corruption warnings and minimizing LUT utilization."
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Visual Exceptions (False Pathing):"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Removed non-critical human telemetry outputs (LEDs, 7-Seg, UART rx/tx) from 100MHz validation via 'set_false_path', completely resolving all setup violations."
    p.level = 2
    p = tf.add_paragraph()
    p.text = "Generated Clocks:"
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Native toggled the 25MHz VGA clock directly out of the cycle MSB, allowing static timing analyzers to trace the domains perfectly."
    p.level = 2

    # -------------------------------------------------------------
    # Slide 8: Conclusion
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(bullet_slide_layout)
    title_shape = slide.shapes.title
    body_shape = slide.placeholders[1]
    
    title_shape.text = "Conclusion"
    title_shape.text_frame.paragraphs[0].font.color.rgb = TITLE_COLOR
    
    tf = body_shape.text_frame
    tf.text = "Both Self-Healing and Baseline systems fully operational and DRC-clean on Artix-7."
    p = tf.add_paragraph()
    p.text = "Successfully proved that Adaptive Guardband Routing can preserve throughput (IPC) linearly amid >50% logical path degradation."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Demonstrated full VGA structural visualization scaling dynamically without locking up external BRAM/MIG dependencies."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "System translates perfectly to generic FPGA blocks."
    p.level = 1

    prs.save("D:/Project/Self_Healing_Processor_Presentation.pptx")
    print("Presentation saved to D:/Project/Self_Healing_Processor_Presentation.pptx")

if __name__ == '__main__':
    create_presentation()

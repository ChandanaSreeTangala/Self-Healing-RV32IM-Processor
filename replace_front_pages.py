import os
import zipfile
import shutil

template_path = "D:/Project/BATCH-02 (FINAL REPORT).docx"
output_path = "D:/Project/Front_Pages_RISCV_Formatted.docx"
temp_dir = "D:/Project/temp_docx"

# Clean up temp
if os.path.exists(temp_dir):
    shutil.rmtree(temp_dir)
os.makedirs(temp_dir)

print("Extracting docx archive...")
with zipfile.ZipFile(template_path, 'r') as zip_ref:
    zip_ref.extractall(temp_dir)

doc_xml_path = os.path.join(temp_dir, 'word', 'document.xml')

# Define replacements
# Since runs might split words, we'll try to do a raw string replace by stripping out mid-word tags for the target names, 
# but easiest way is just to hope they are in the same run for contiguous names, OR read the text.
# Actually, the most robust way to replace text in docx XML is to strip xml tags inside the search target if needed,
# but usually, standard names are contiguous. We'll do direct replacements.
replacements = {
    "TRIPLE BAND CROWN SHAPED SLOTTED MICROSTRIP PATCH ANTENNA": "SELF-HEALING QUAD-CORE RV32IM PROCESSOR",
    "Triple Band Crown Shaped Slotted Microstrip Patch Antenna": "Self-Healing Quad-Core RV32IM Processor",
    "TRIPLE BAND CROWN SHAPED SLOTTER MICROSTRIP PATCH ANTENNA": "SELF-HEALING QUAD-CORE RV32IM PROCESSOR",
    "O. NANDINI": "Y. TEJASWINI",
    "21KA1A0413": "23KA5A0411",
    "M. TEJA": "T. CHANDANA SREE",
    "21KA1A0424": "22KA1A0449",
    "C. VARSHINI": "G. SAI HRUSHITH",
    "21KA1A0432": "22KA1A0443",
    "V. HARIDEEPAK": "R. REDDY VENKATA PRASAD",
    "21KA1A0449": "22KA1A0410",
    "K. HEMA": "G. SIMHADRI",
    "22KA5A0409": "22KA1A0428",
    "Dr. R. RAMANA REDDY": "Mrs. K S NIRMALA BAI",
    "Dr. R. Ramana Reddy": "Mrs. K S Nirmala Bai",
    "Dr.R. Ramana Reddy": "Mrs. K S Nirmala Bai",
    "Professor": "Assistant Professor(Ad-hoc)",
    "2024-2025": "2025-2026",
    "2021-2025": "2022-2026"
}

with open(doc_xml_path, 'r', encoding='utf-8') as file:
    xml_content = file.read()

# Very aggressive replacement strategy:
# We might miss some if they are split by <w:r> tags. To handle that, we shouldn't just raw replace.
# Let's fallback to python-docx to generate a freshly formatted set of front pages to be 100% safe, 
# But let's attempt the XML replace first since it preserves exact signature lines.

for old, new in replacements.items():
    xml_content = xml_content.replace(old, new)

with open(doc_xml_path, 'w', encoding='utf-8') as file:
    file.write(xml_content)

print("Re-zipping document...")
with zipfile.ZipFile(output_path, 'w', zipfile.ZIP_DEFLATED) as zip_ref:
    for foldername, subfolders, filenames in os.walk(temp_dir):
        for filename in filenames:
            file_path = os.path.join(foldername, filename)
            arcname = os.path.relpath(file_path, temp_dir)
            zip_ref.write(file_path, arcname)

shutil.rmtree(temp_dir)
print(f"Successfully generated {output_path}")

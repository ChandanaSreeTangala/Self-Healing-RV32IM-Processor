import sys
import os

try:
    import docx
except ImportError:
    print("python-docx not found. Installing...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "python-docx"])
    import docx

doc_path = "D:/Project/BATCH-02 (FINAL REPORT).docx"
out_path = "D:/Project/extracted_report.txt"

print(f"Reading {doc_path}...")
doc = docx.Document(doc_path)

print("Extracting paragraphs...")
with open(out_path, "w", encoding="utf-8") as f:
    for p in doc.paragraphs:
        if p.text.strip():
            f.write(p.text + "\n")

print("Extraction complete.")

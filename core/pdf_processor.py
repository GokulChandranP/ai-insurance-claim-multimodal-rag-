import fitz  # PyMuPDF
import os
def extract_text(pdf_path):
    import os

    print("PDF exists:", os.path.exists(pdf_path))
    print("PDF size:", os.path.getsize(pdf_path))
    
    doc = fitz.open(pdf_path)
    text = ""

    for page in doc:
        text += page.get_text()

    return text
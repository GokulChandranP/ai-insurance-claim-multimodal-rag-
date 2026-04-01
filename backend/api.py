from fastapi import FastAPI, UploadFile, File
import shutil

from core.pdf_processor import extract_text
from core.image_pipeline import get_image_caption
from core.vector_store import create_vector_store
from core.rag_pipeline import build_qa
from core.report_generator import generate_report

app = FastAPI()

@app.post("/generate-report/")
async def generate(
    pdf: UploadFile = File(...),
    image: UploadFile = File(...)
):
    pdf_path = f"temp_{pdf.filename}"
    image_path = f"temp_{image.filename}"
    # Save PDF
    # Save PDF properly
    pdf_bytes = await pdf.read()

    with open(pdf_path, "wb") as f:
        f.write(pdf_bytes)

    # Save Image properly
    image_bytes = await image.read()

    with open(image_path, "wb") as f:
     f.write(image_bytes)

    # Extract text
    pdf_text = extract_text(pdf_path)

    # Image caption
    image_text = get_image_caption(image_path)

    # Combine both
    combined_text = pdf_text + "\nImage Description: " + image_text

    # RAG
    vector_db = create_vector_store([combined_text])
    qa = build_qa(vector_db)

    report = generate_report(qa, combined_text)

    return {
        "image_caption": image_text,
        "report": report
    }
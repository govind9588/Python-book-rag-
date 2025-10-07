# rag_api.py
import os
import fitz 
from fastapi.responses import FileResponse, Response
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from rag_pipeline import run_rag_pipeline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/ask")
async def ask(request: Request):
    data = await request.json()
    query = data.get("question")
    pdf_path = data.get("pdf_path", "src/let-us-python-by-yashavant-kanetkar.pdf")
    answer = run_rag_pipeline(pdf_path, query)
    return {"answer": answer}





PDF_DIR = "src"  # folder where PDF is stored

@app.get("/pdf/{filename}")
def serve_pdf(filename: str):
    """Serve the full PDF file."""
    pdf_path = os.path.join(PDF_DIR, filename)
    if not os.path.exists(pdf_path):
        return {"error": "PDF not found"}
    return FileResponse(pdf_path, media_type="application/pdf")



@app.get("/pdf_page/{filename}")
def serve_pdf_page(filename: str, page: int = 1):
    """Serve a single PDF page as PNG image."""
    pdf_path = os.path.join(PDF_DIR, filename)
    if not os.path.exists(pdf_path):
        return {"error": "PDF not found"}

    doc = fitz.open(pdf_path)
    if page < 1 or page > len(doc):
        return {"error": "Invalid page number"}

    pix = doc[page - 1].get_pixmap()
    img_bytes = pix.tobytes("png")
    return Response(content=img_bytes, media_type="image/png")





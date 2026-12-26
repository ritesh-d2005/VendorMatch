
from fastapi import FastAPI
from fastapi import UploadFile, File, HTTPException
from backend.extraction.pdf_loader import extract_documents_from_pdf
app = FastAPI(
    title="VendorMatch API",
    description="AI-powered Procurement Intelligence System",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to VendorMatch API",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/upload")
async def upload_quotations(
    files: list[UploadFile] = File(...)
):
    results = []

    for file in files:

        if not file.filename.lower().endswith(".pdf"):
            results.append({
                "filename": file.filename,
                "status": "failed",
                "error": "Only PDF files are supported"
            })
            continue

        try:
            pdf_bytes = await file.read()

            if len(pdf_bytes) > 50 * 1024 * 1024:
                raise ValueError("File exceeds 50 MB limit")

            documents = extract_documents_from_pdf(
                pdf_bytes,
                file.filename
            )

            results.append({
                "filename": file.filename,
                "status": "success",
                "total_pages": len(documents),
                "documents": [
                    {
                        "page_content": doc.page_content,
                        "metadata": doc.metadata
                    }
                    for doc in documents
                ]
            })

        except Exception as e:
            results.append({
                "filename": file.filename,
                "status": "failed",
                "error": str(e)
            })

        finally:
            await file.close()

    return {
        "total_files": len(files),
        "results": results
    }

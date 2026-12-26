
from backend.extraction.pdf_loader import extract_documents_from_pdf
from backend.extraction.llm_extractor import extract_quotation


def process_quotation(
    pdf_bytes: bytes,
    filename: str
):
    # Step 1: Extract text from the PDF
    documents = extract_documents_from_pdf(
        pdf_bytes,
        filename
    )

    # Step 2: Combine text from all extracted pages
    quotation_text = "\n\n".join(
        document.page_content
        for document in documents
    )

    # Step 3: Extract structured quotation details using Groq
    quotation = extract_quotation(quotation_text)

    # Step 4: Return structured data
    return {
        "filename": filename,
        "pages_processed": len(documents),
        "quotation": quotation.model_dump()
    }


import fitz


def extract_text_from_pdf(pdf_bytes: bytes):
    """
    Extract text from every page of a PDF.
    """

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    extracted_pages = []

    try:
        for page_number, page in enumerate(document, start=1):

            text = page.get_text("text")

            extracted_pages.append({
                "page_number": page_number,
                "text": text.strip()
            })

        full_text = "\n".join(
            page["text"] for page in extracted_pages
        )

        if not full_text.strip():
            raise ValueError(
                "No extractable text found in PDF"
            )

        return {
            "total_pages": len(document),
            "full_text": full_text,
            "pages": extracted_pages
        }

    finally:
        document.close()

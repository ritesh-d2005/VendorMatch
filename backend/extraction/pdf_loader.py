import fitz
from langchain_core.documents import Document


def extract_documents_from_pdf(
    pdf_bytes: bytes,
    filename: str
) -> list[Document]:

    pdf = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    documents = []

    try:
        for page_number, page in enumerate(pdf, start=1):

            text = page.get_text("text").strip()

            if not text:
                continue

            document = Document(
                page_content=text,
                metadata={
                    "source": filename,
                    "page": page_number
                }
            )

            documents.append(document)

        if not documents:
            raise ValueError(
                "No extractable text found in PDF"
            )

        return documents

    finally:
        pdf.close()
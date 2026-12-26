
from backend.extraction.quotation_processor import process_quotation

pdf_path = "data/sample_quotations/sample.pdf"

with open(pdf_path, "rb") as file:
    pdf_bytes = file.read()

result = process_quotation(
    pdf_bytes,
    "sample.pdf"
)

import json

print(json.dumps(result, indent=4))

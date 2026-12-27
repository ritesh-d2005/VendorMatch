
from backend.extraction.quotation_processor import process_quotation
from backend.extraction.schemas import VendorQuotation
from backend.comparison.cost_calculator import calculate_quotation_cost

pdf_path = "data/sample_quotations/sample.pdf"

with open(pdf_path, "rb") as file:
    pdf_bytes = file.read()

result = process_quotation(pdf_bytes, "sample.pdf")

# Convert extracted dictionary into a Pydantic object
quotation = VendorQuotation(**result["quotation"])

# Calculate quotation cost
cost = calculate_quotation_cost(quotation)

print("\nQuotation Cost Summary:")
print(cost)

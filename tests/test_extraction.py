
from backend.extraction.llm_extractor import extract_quotation

sample_text = """
ABC Suppliers
Quotation No: Q-101

Product: Dell Laptop
Quantity: 10
Unit Price: 50000
Total: 500000
GST: 18%
Delivery: 15 days
Payment Terms: Net 30 days
"""

quotation = extract_quotation(sample_text)

print("\nExtracted Quotation:")
print(quotation.model_dump_json(indent=4))

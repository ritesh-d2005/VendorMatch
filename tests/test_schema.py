
from backend.extraction.schemas import (
    QuotationItem,
    VendorQuotation
)

item = QuotationItem(
    item_name="Dell Laptop",
    quantity=10,
    unit_price=50000,
    total_price=500000
)

quotation = VendorQuotation(
    vendor_name="ABC Suppliers",
    items=[item],
    tax_percentage=18,
    delivery_days=15,
    payment_terms="Net 30 days"
)

print(quotation.model_dump())

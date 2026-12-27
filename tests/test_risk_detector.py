from backend.extraction.schemas import (
    VendorQuotation,
    QuotationItem
)

from backend.comparison.specification_schemas import (
    ProductSpecificationAnalysis
)

from backend.comparison.risk_detector import (
    detect_quotation_risks
)


quotation = VendorQuotation(
    vendor_name="ABC Technologies",
    items=[
        QuotationItem(
            item_name="Laptop",
            quantity=10,
            unit_price=50000,
            total_price=480000
        )
    ],
    tax_percentage=18,
    delivery_days=None,
    payment_terms=None,
    additional_charges=None
)


compliance = ProductSpecificationAnalysis(
    item_name="Laptop",
    checks=[
        {
            "requirement": "Minimum 3-year warranty",
            "status": "not_met",
            "vendor_evidence": "1-year warranty",
            "explanation": "Vendor offers only 1-year warranty."
        },
        {
            "requirement": "Minimum 16 GB RAM",
            "status": "unclear",
            "vendor_evidence": None,
            "explanation": "RAM capacity is not specified."
        }
    ]
)


result = detect_quotation_risks(
    quotation,
    compliance
)


import json

print(json.dumps(result, indent=4))
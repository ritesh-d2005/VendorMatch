
from backend.extraction.schemas import VendorQuotation
from backend.comparison.quotation_validator import validate_quotation


# Test 1: Correct quotation
correct_quotation = VendorQuotation(
    vendor_name="ABC Suppliers",
    items=[
        {
            "item_name": "Dell Laptop",
            "quantity": 10,
            "unit_price": 68500,
            "total_price": 685000
        }
    ]
)

# Test 2: Incorrect quotation
incorrect_quotation = VendorQuotation(
    vendor_name="XYZ Suppliers",
    items=[
        {
            "item_name": "Dell Laptop",
            "quantity": 10,
            "unit_price": 68500,
            "total_price": 650000
        }
    ]
)


print("\nCorrect quotation:")
print(validate_quotation(correct_quotation))

print("\nIncorrect quotation:")
print(validate_quotation(incorrect_quotation))

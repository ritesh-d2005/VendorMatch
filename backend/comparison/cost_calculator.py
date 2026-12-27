
def calculate_quotation_cost(quotation):

    # Calculate product subtotal
    subtotal = 0

    for item in quotation.items:

        if item.total_price is not None:
            subtotal += item.total_price
        else:
            subtotal += item.quantity * item.unit_price

    # Calculate GST
    tax_percentage = quotation.tax_percentage or 0

    tax_amount = subtotal * tax_percentage / 100

    # Get additional charges
    additional_charges = quotation.additional_charges or 0

    # Calculate final amount
    grand_total = (
        subtotal
        + tax_amount
        + additional_charges
    )

    return {
        "vendor_name": quotation.vendor_name,
        "subtotal": round(subtotal, 2),
        "tax_amount": round(tax_amount, 2),
        "additional_charges": round(additional_charges, 2),
        "grand_total": round(grand_total, 2)
    }

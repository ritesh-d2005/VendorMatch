
def validate_quotation(quotation):

    discrepancies = []

    for item in quotation.items:

        calculated_total = (
            item.quantity * item.unit_price
        )

        if item.total_price is not None:

            difference = abs(
                calculated_total - item.total_price
            )

            if difference > 0.01:

                discrepancies.append({
                    "item_name": item.item_name,
                    "quoted_total": item.total_price,
                    "calculated_total": round(calculated_total, 2),
                    "difference": round(difference, 2),
                    "message": "Quoted total does not match quantity multiplied by unit price"
                })

    return {
        "vendor_name": quotation.vendor_name,
        "is_valid": len(discrepancies) == 0,
        "discrepancies": discrepancies
    }

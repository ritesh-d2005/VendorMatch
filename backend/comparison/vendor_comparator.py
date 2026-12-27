
from backend.comparison.cost_calculator import calculate_quotation_cost


def compare_vendors(quotations):

    comparison_results = []

    for quotation in quotations:

        # Calculate the cost of each vendor
        cost = calculate_quotation_cost(quotation)

        comparison_results.append({
            "vendor_name": quotation.vendor_name,
            "grand_total": cost["grand_total"],
            "delivery_days": quotation.delivery_days
        })

    # Sort vendors by total cost (lowest first)
    comparison_results.sort(
        key=lambda vendor: vendor["grand_total"]
    )

    return comparison_results

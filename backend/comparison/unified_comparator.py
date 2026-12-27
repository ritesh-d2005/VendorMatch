
from backend.comparison.cost_calculator import (
    calculate_quotation_cost
)

from backend.comparison.compliance_calculator import (
    calculate_compliance
)

from backend.comparison.risk_detector import (
    detect_quotation_risks
)


def generate_vendor_comparison(offers):

    results = []

    for offer in offers:

        quotation = offer["quotation"]
        analysis = offer["analysis"]

        # 1. Calculate quotation cost
        cost = calculate_quotation_cost(quotation)

        # 2. Calculate technical compliance
        compliance = calculate_compliance(analysis)

        # 3. Detect quotation risks
        risk_report = detect_quotation_risks(
            quotation,
            analysis
        )

        # 4. Check for high-severity risks
        high_risk_count = sum(
            1
            for risk in risk_report["risks"]
            if risk["severity"] == "high"
        )

        # 5. Determine eligibility
        eligible = (
            compliance["overall_status"] == "meets_all"
            and high_risk_count == 0
        )

        # 6. Build vendor report
        results.append({
            "vendor_name": quotation.vendor_name,

            "grand_total": cost["grand_total"],
            "subtotal": cost["subtotal"],
            "tax_amount": cost["tax_amount"],
            "additional_charges": cost["additional_charges"],

            "compliance_percentage": compliance[
                "compliance_percentage"
            ],

            "technical_status": compliance["overall_status"],

            "met": compliance["met"],
            "not_met": compliance["not_met"],
            "unclear": compliance["unclear"],

            "total_risks": risk_report["total_risks"],
            "high_risk_count": high_risk_count,
            "risks": risk_report["risks"],

            "eligible": eligible
        })

    # 7. Sort eligible vendors first, then by price
    results.sort(
        key=lambda vendor: (
            not vendor["eligible"],
            vendor["grand_total"]
        )
    )

    # 8. Find cheapest eligible vendor
    recommended_vendor = next(
        (
            vendor["vendor_name"]
            for vendor in results
            if vendor["eligible"]
        ),
        None
    )

    return {
        "recommended_vendor": recommended_vendor,
        "total_vendors": len(results),
        "vendors": results
    }

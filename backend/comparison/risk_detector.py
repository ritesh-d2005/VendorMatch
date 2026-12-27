from backend.comparison.quotation_validator import (
    validate_quotation
)

from backend.comparison.risk_detector import (
    detect_quotation_risks
)
def detect_quotation_risks(quotation, compliance):

    risks = []

    # 1. Check item price discrepancies
    validation = validate_quotation(quotation)

    for discrepancy in validation["discrepancies"]:

        risks.append({
            "risk_type": "price_mismatch",
            "severity": "high",
            "description": discrepancy["message"],
            "item_name": discrepancy["item_name"]
        })

    # 2. Check missing delivery information
    if quotation.delivery_days is None:

        risks.append({
            "risk_type": "missing_delivery_information",
            "severity": "medium",
            "description": "Vendor has not specified delivery time."
        })

    # 3. Check missing payment terms
    if not quotation.payment_terms:

        risks.append({
            "risk_type": "missing_payment_terms",
            "severity": "medium",
            "description": "Vendor has not specified payment terms."
        })

    # 4. Check missing additional charges information
    if quotation.additional_charges is None:

        risks.append({
            "risk_type": "missing_additional_charges",
            "severity": "low",
            "description": "Additional charges are not specified."
        })

    # 5. Check technical specification failures
    for check in compliance.checks:

        if check.status == "not_met":

            risks.append({
                "risk_type": "technical_non_compliance",
                "severity": "high",
                "description": check.explanation,
                "requirement": check.requirement,
                "vendor_evidence": check.vendor_evidence
            })

        elif check.status == "unclear":

            risks.append({
                "risk_type": "unclear_technical_specification",
                "severity": "medium",
                "description": check.explanation,
                "requirement": check.requirement,
                "vendor_evidence": check.vendor_evidence
            })

    return {
        "vendor_name": quotation.vendor_name,
        "total_risks": len(risks),
        "risks": risks
    }
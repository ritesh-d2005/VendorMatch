def calculate_compliance(analysis):

    total = len(analysis.checks)

    met = 0
    not_met = 0
    unclear = 0

    for check in analysis.checks:

        if check.status == "met":
            met += 1

        elif check.status == "not_met":
            not_met += 1

        else:
            unclear += 1

    if not_met > 0:
        overall_status = "does_not_meet"

    elif unclear > 0:
        overall_status = "needs_review"

    else:
        overall_status = "meets_all"

    compliance_percentage = (
        (met / total) * 100 if total > 0 else 0
    )

    return {
        "item_name": analysis.item_name,
        "total_requirements": total,
        "met": met,
        "not_met": not_met,
        "unclear": unclear,
        "compliance_percentage": round(
            compliance_percentage, 2
        ),
        "overall_status": overall_status
    }
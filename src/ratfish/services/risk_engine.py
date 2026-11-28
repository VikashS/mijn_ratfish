
def calculate_risk(finding, investigation, impact):

    score = 0.0
    reasons = []

    # Technical severity
    severity = finding["scanner_severity"].lower()

    severity_scores = {
        "critical": 30,
        "high": 22,
        "medium": 12,
        "low": 5
    }

    score += severity_scores.get(severity, 5)
    reasons.append(f"Scanner severity: {severity}")

    # Internet exposure
    if finding["internet_exposed"]:
        score += 20
        reasons.append("Internet-facing asset")

    # Asset criticality
    criticality_scores = {
        "critical": 20,
        "high": 15,
        "medium": 8,
        "low": 3
    }

    criticality = finding["asset_criticality"]
    score += criticality_scores.get(criticality, 8)

    # Investigation evidence
    if investigation.get("confirmed"):
        score += 10
        reasons.append("Finding confirmed")

    # Impact confidence is not the same as impact severity.
    impact_text = impact.get(
        "business_impact", ""
    ).lower()

    if "critical" in impact_text:
        score += 10
        reasons.append("Potential critical business impact")

    score = min(score, 100)

    if score >= 80:
        priority = "critical"
    elif score >= 60:
        priority = "high"
    elif score >= 35:
        priority = "medium"
    else:
        priority = "low"

    return {
        "risk_score": score,
        "priority": priority,
        "explanation": reasons
    }

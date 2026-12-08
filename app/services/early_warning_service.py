# Early Warning Service
# Financial, Market, Technical, Operational, Competition


def generate_early_warning(risk):
    risk_categories = {
        "Financial": risk.financial_risk,
        "Market": risk.market_risk,
        "Technical": risk.technical_risk,
        "Operational": risk.operational_risk,
        "Competition/Regulatory": risk.competition_regulatory_risk,
    }

    failure_factors = []
    warnings = []
    preventive_actions = []

    for category, score in risk_categories.items():

        if score >= 70:
            failure_factors.append(category)
            warnings.append(f"Critical {category.lower()} category with a score of ({score}/100).")
            preventive_actions.append(f"Implement mitigation strategies for {category} risks.")
        elif score >= 50:
            failure_factors.append(category)
            warnings.append(f"High {category.lower()} category with a score of ({score}/100).")
            preventive_actions.append(f"Implement mitigation strategies for {category} risks.")
        elif score >= 30:
            failure_factors.append(category)
            warnings.append(f"Moderate {category.lower()} category with a score of ({score}/100).")
            preventive_actions.append(f"Monitor and manage {category} risks.")

    overall = risk.overall_risk_score

    if overall >= 70:
        level = "Critical"
    elif overall >= 50:
        level = "High"  
    elif overall >= 30:
        level = "Moderate"
    else:
        level = "Low"

    if not warnings:
        warnings.append("No major risks warnings detected.")

    if not preventive_actions:
        preventive_actions.append("No preventive actions required.")

    return {
        "overall_risk_score": overall,
        "warning_level": level,
        "failure_factors": failure_factors,
        "warnings": warnings,
        "preventive_actions": preventive_actions,
        "prediction_source": "rules_based"
    }
# Early Warning Service
# Financial, Market, Technical, Operational, Competition

from app.services.ml_prediction_service import predict_project_risk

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

    ml_result = predict_project_risk(risk.input_data)

    warning_level = ml_result["warning_level"]

    warnings.append(
        f"Random forest predicts {warning_level} project risk",
        f"with {ml_result['confidence']}% model confidence."
    )

    return {
        "overall_risk_score": risk.overall_risk_score,
        "warning_level": warning_level,
        "failure_factors": failure_factors,
        "warnings": warnings,
        "preventive_actions": preventive_actions,
        "prediction_source": "random_forest"
    }
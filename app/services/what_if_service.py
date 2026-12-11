from app.schemas import RiskInput
from app.services.risk_engine import calculate_risk

from app.services.ml_prediction_service import predict_project_risk

def simulate_scenario(original_data: dict, changes: dict):

    original_input = RiskInput(**original_data)

    simulated_data = original_input.model_dump()

    for key, value in changes.items():
        if value is not None:
            simulated_data[key] = value

    simulated_inputs = RiskInput(**simulated_data)

    simulated_result = calculate_risk(simulated_inputs)
    original_result = calculate_risk(original_input)

    original_score = float(original_result["overall_risk_score"])
    simulated_score = float(simulated_result["overall_risk_score"])

    difference = round(simulated_score - original_score, 2)

    if difference < 0:
        status = "Improved"
    elif difference > 0:
        status = "Increased"
    else:
        status = "Unchanged"

    ml_result = None

    try:
        ml_result = predict_project_risk(simulated_inputs)
    except FileNotFoundError:
        ml_result = {"warning_level": "Model not found", "confidence": 0.0}

    return {
        "original":{
            "inputs": original_input.model_dump(),
            "risk_score": original_score,
            "risk_level": original_result["risk_level"],
        },
        "simulated": {
            "inputs": simulated_inputs.model_dump(),
            "risk_score": simulated_score,
            "risk_level": simulated_result["risk_level"],
        },
        "comparison":{
            "score_difference": difference,
            "status": status,
            "message" :{
                "Project risk has decreased"
                if difference < 0
                else "Project risk has increased"
                if difference > 0
                else "Project risk has remained unchanged"
            }
        },
        "ml_prediction": ml_result
    }
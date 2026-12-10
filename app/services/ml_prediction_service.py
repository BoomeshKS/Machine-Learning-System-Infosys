from pathlib import Path

import joblib
import pandas as pd

MODEL_PATH = Path(__file__).resolve().parent[2] / "ml" / "failure_model.pkl"

FEATURES = [
    "budget_adequacy",
    "market_validation",
    "technical_readlines",
    "team_experience",
    "resource_availability",
    "competition_intensity",
    "regulatory_complexity"
]

def predict_project_risk(input_data:dict):
    if not MODEL_PATH.exists():
        raise FileNotFoundError(f"Model file not found at {MODEL_PATH}. Please ensure the model is trained and saved.")

    missing = [
        feature for feature in FEATURES if feature not in input_data
    ]

    if missing:
        raise ValueError(f"Missing required features: {', '.join(missing)}")

    values = {}
    for feature in FEATURES:
        value = input_data[feature]

        if not isinstance(value, (int, float)):
            raise ValueError(f"Feature '{feature}' must be a numeric value. Received: {value}")

        if value < 1 or value > 5 or int(value) != value:
            raise ValueError(f"Feature '{feature}' must be an integer between 1 and 5. Received: {value}")

        values[feature] = int(value)

    saved = joblib.load(MODEL_PATH)

    model = saved["model"]
    feature_names = saved["features"]

    sample = pd.DataFrame(
        [[values[name] for name in feature_names]],
        columns=feature_names
    )

    prediction = model.predict(sample)[0]

    probabilities = model.predict_proba(sample)[0]

    confidence = round(float(max(probabilities)) * 100, 2)

    probability_details = {
        str(label): round(float(probability) * 100, 2) for label, probability in zip(model.classes_, probabilities)
    }

    importance = model.feature_importances_

    important_factors = sorted(
        [
            {
                "factor": feature,
                "importance": round(float(score), 4)
            }
            for feature, score in zip(feature_names, importance)
        ],
        key=lambda x: x["importance"],
        reverse=True
    )[:3]

    return {
        "predicted_risk":str(prediction),
        "confidence": confidence,
        "probabilities": probability_details,
        "important_model_features": important_factors
    }

# Random Forest
# ML --> SL, USL

import pandas as pd
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

FEATURES = [
    "budget_adequacy",
    "market_validation",
    "technical_readlines",
    "team_experience",
    "resource_availability",
    "competition_intensity",
    "regulatory_complexity"
]

TARGET = "risk_level"

df = pd.read_csv("ml/dataset.csv")

X = df[FEATURES]
y = df[TARGET]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

# Stratify ---> Sampling data Stratified Fold 

model = RandomForestClassifier(n_estimators=150, random_state=42, max_depth=10, class_weight="balanced")

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print("Model training completed. Accuracy: {:.2f}".format(accuracy))

print("\nClassification Report:")
print(classification_report(y_test, predictions, zero_division=0))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, predictions, labels=["Low", "Moderate", "High", "Critical"]))

joblib.dump(
    {
        "model": model,
        "features": FEATURES,
        "classes": list(model.classes_),
    },
    "ml/failure_model.pkl",
)

print("\nModel saved to ml/failure_model.pkl")
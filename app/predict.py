import joblib
import numpy as np
import pandas as pd

from app.rul import estimate_rul
from app.explain import explain_prediction

# Load model and scaler
model = joblib.load("model/model.pkl")
scaler = joblib.load("model/scaler.pkl")

columns = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

def predict_failure(machine_data):

    df = pd.DataFrame([machine_data], columns=columns)

    scaled_data = scaler.transform(df)

    prediction = model.predict(scaled_data)[0]
    probability = model.predict_proba(scaled_data)[0][1]

    rul = estimate_rul(machine_data[5], probability)
    reasons = explain_prediction(machine_data)

    health_score = round((1 - probability) * 100, 2)

    if probability < 0.30:
        risk = "Low"
        recommendation = "Continue normal operation."

    elif probability < 0.70:
        risk = "Medium"
        recommendation = "Inspect the machine during the next maintenance cycle."

    else:
        risk = "High"
        recommendation = "Schedule maintenance immediately."

    result = {
        "Status": "Machine Failure Predicted" if prediction else "Healthy",
        "Failure Chance": f"{probability*100:.2f}%",
        "Health Score": f"{health_score:.2f}%",
        "Risk Level": risk,
        "Recommendation": recommendation,
        "Remaining Useful Life": f"{rul} Days",
        "Explanation": reasons
    }

    return result


if __name__ == "__main__":

    sample = [2,305,315,2800,75,250]

    print(predict_failure(sample))
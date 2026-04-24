from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import pandas as pd

# Load saved model files
model = joblib.load("model/churn_model.pkl")
scaler = joblib.load("model/scaler.pkl")
feature_names = joblib.load("model/feature_names.pkl")

app = FastAPI(title="Churn Predictor API")

# Define input data structure
class CustomerData(BaseModel):
    SeniorCitizen: float
    tenure: float
    MonthlyCharges: float
    TotalCharges: float

# Health check
@app.get("/health")
def health():
    return {"status": "ok"}

# Prediction endpoint
@app.post("/predict")
def predict(data: CustomerData):
    input_df = pd.DataFrame([data.dict()])
    input_scaled = scaler.transform(input_df)
    prediction = model.predict(input_scaled)[0]
    probability = model.predict_proba(input_scaled)[0][1]

    return {
        "churn": bool(prediction),
        "churn_probability": round(float(probability), 2),
        "message": " Likely to Churn" if prediction else " Likely to Stay"
    }
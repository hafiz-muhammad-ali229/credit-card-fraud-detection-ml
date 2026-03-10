from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()

model = joblib.load("fraud_detection_model.pkl")
scaler = joblib.load("scaler.pkl")


class Transaction(BaseModel):
    features: list


@app.get("/")
def home():
    return {"message": "Fraud Detection API is running"}


@app.post("/predict")
def predict(transaction: Transaction):

    data = np.array(transaction.features).reshape(1, -1)

    data[0][-1] = scaler.transform([[data[0][-1]]])[0][0]

    prediction = model.predict(data)

    if prediction[0] == 1:
        result = "Fraud Transaction"
    else:
        result = "Normal Transaction"

    return {"prediction": result}
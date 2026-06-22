import os
from fastapi import FastAPI
from pydantic import BaseModel
from database.db import conn, cursor
import joblib
import pandas as pd

app = FastAPI()
class Transaction(BaseModel):
    Time: float
    V1: float
    V2: float
    V3: float
    V4: float
    V5: float
    V6: float
    V7: float
    V8: float
    V9: float
    V10: float
    V11: float
    V12: float
    V13: float
    V14: float
    V15: float
    V16: float
    V17: float
    V18: float
    V19: float
    V20: float
    V21: float
    V22: float
    V23: float
    V24: float
    V25: float
    V26: float
    V27: float
    V28: float
    Amount: float


BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "fraud_model.pkl")

model = joblib.load(MODEL_PATH)

@app.get("/")
def home():
    return {"message": "Fraud Detection API Running Successfully"}

@app.post("/predict")
def predict(transaction: Transaction):
    data = pd.DataFrame([transaction.model_dump()])
    prediction = model.predict(data)[0]

    cursor.execute(
        """
        INSERT INTO transactions(amount, prediction)
        VALUES(%s, %s)
        """,
        (
            transaction.Amount,
            int(prediction)
        )
    )
    conn.commit()

    return {
        "prediction": int(prediction)
    }
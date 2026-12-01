import os
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

MODEL_PATH = os.path.join("artifacts", "linear_salary_model.joblib")
model = joblib.load(MODEL_PATH)

app = FastAPI()


class SalaryRequest(BaseModel):
    ano: float


@app.get("/")
def healthcheck():
    return {"status": "ok"}


@app.post("/predict")
def predict(data: SalaryRequest):
    x_pred = pd.DataFrame({"ano": [data.ano]})
    prediction = float(model.predict(x_pred)[0])

    return {
        "ano": data.ano,
        "salario_mensal_brl": round(prediction, 2)
    }
import os
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

MODEL_PATH = os.path.join("artifacts", "linear_salary_model.joblib")

# Carrega no startup (simula init do runtime)
model = joblib.load(MODEL_PATH)

app = FastAPI(title="Serverless-ish Salary Predictor")

class Req(BaseModel):
    ano: int

@app.post("/predict")
def predict(req: Req):
    x = pd.DataFrame({"ano": [req.ano]})
    pred = float(model.predict(x)[0])
    return {"ano": req.ano, "salario_mensal_brl": round(pred, 2)}
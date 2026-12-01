import os
import joblib
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.linear_model import LinearRegression

MODEL_PATH = os.getenv("MODEL_PATH", "model.joblib")

app = FastAPI()

def _load_or_train_model(path: str):
    if os.path.exists(path):
        return joblib.load(path)

    X = np.array([[1], [2], [3], [4], [5]], dtype=float)
    y = np.array([2, 4, 6, 8, 10], dtype=float)
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, path)
    return model

print(f"Carregando modelo de: {MODEL_PATH}")
model = _load_or_train_model(MODEL_PATH)

class InputData(BaseModel):
    value: float

@app.get("/")
def health():
    return {"status": "API ativa (multi-stage CPU)"}

@app.post("/predict")
def predict(data: InputData):
    prediction = model.predict(np.array([[data.value]]))
    return {"input": data.value, "prediction": float(prediction[0])}

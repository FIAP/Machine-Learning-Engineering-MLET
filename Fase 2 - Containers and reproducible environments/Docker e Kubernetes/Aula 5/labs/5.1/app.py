import os
from pathlib import Path
import joblib
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.linear_model import LinearRegression

MODEL_PATH = Path(os.getenv("MODEL_PATH", "model.joblib"))
app = FastAPI(title="lab-5.1-ml-serving")


def load_or_train_model():
    if MODEL_PATH.exists():
        return joblib.load(MODEL_PATH)
    x_train = np.array([[1], [2], [3], [4], [5]], dtype=float)
    y_train = np.array([2, 4, 6, 8, 10], dtype=float)
    model = LinearRegression()
    model.fit(x_train, y_train)
    joblib.dump(model, MODEL_PATH)
    return model


model = load_or_train_model()


class PredictInput(BaseModel):
    value: float


@app.get("/")
def health() -> dict:
    return {"status": "ok", "video": "5.1", "model_path": str(MODEL_PATH)}


@app.post("/predict")
def predict(data: PredictInput) -> dict:
    prediction = model.predict(np.array([[data.value]], dtype=float))
    return {"input": data.value, "prediction": float(prediction[0])}

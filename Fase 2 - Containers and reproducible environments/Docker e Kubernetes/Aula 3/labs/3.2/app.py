import os
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="lab-3.2-versioning")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
MODEL_FACTOR = float(os.getenv("MODEL_FACTOR", "2.0"))


class PredictInput(BaseModel):
    value: float


@app.get("/")
def health() -> dict:
    return {"status": "ok", "video": "3.2", "version": APP_VERSION}


@app.post("/predict")
def predict(data: PredictInput) -> dict:
    return {
        "input": data.value,
        "prediction": data.value * MODEL_FACTOR,
        "version": APP_VERSION,
    }

import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="lab-3.3-security")
API_KEY_ENV = "API_KEY"
API_KEY_FILE = os.getenv("API_KEY_FILE", "/run/secrets/api_key")
MODEL_FACTOR = float(os.getenv("MODEL_FACTOR", "2.0"))


def read_api_key() -> str:
    env_value = os.getenv(API_KEY_ENV)
    if env_value:
        return env_value.strip()
    secret_path = Path(API_KEY_FILE)
    if secret_path.exists():
        return secret_path.read_text(encoding="utf-8").strip()
    raise RuntimeError("API key not configured")


class PredictInput(BaseModel):
    value: float
    api_key: str


@app.get("/")
def health() -> dict:
    return {"status": "ok", "video": "3.3"}


@app.post("/predict")
def predict(data: PredictInput) -> dict:
    expected_key = read_api_key()
    if data.api_key != expected_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return {"input": data.value, "prediction": data.value * MODEL_FACTOR}

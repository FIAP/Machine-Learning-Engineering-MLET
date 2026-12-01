import torch
from fastapi import FastAPI
from pydantic import BaseModel

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Rodando em: {device}")

app = FastAPI()

class InputData(BaseModel):
    value: float

@app.get("/")
def health():
    return {"status": "API ativa (GPU/CUDA)", "device": str(device)}

@app.post("/predict")
def predict(data: InputData):
    x = torch.tensor([[data.value]], dtype=torch.float32).to(device)
    result = x * 2
    return {
        "input": data.value,
        "prediction": float(result.cpu().numpy()[0][0]),
        "device": str(device)
    }

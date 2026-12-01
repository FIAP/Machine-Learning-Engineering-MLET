import json
import os

import joblib
import pandas as pd

MODEL_FILENAME = "model.joblib"


def model_fn(model_dir):
    model_path = os.path.join(model_dir, MODEL_FILENAME)
    model = joblib.load(model_path)
    return model


def input_fn(request_body, request_content_type):
    if request_content_type != "application/json":
        raise ValueError(f"Content-Type não suportado: {request_content_type}")

    payload = json.loads(request_body)

    if "ano" in payload:
        return pd.DataFrame({"ano": [float(payload["ano"])]})

    if "instances" in payload:
        return pd.DataFrame(payload["instances"])

    raise ValueError("Envie {'ano': valor} ou {'instances': [...]}.")


def predict_fn(input_data, model):
    return model.predict(input_data)


def output_fn(prediction, accept):
    if accept != "application/json":
        raise ValueError(f"Accept não suportado: {accept}")

    value = float(prediction[0])
    return json.dumps({"prediction": round(value, 2)}), accept
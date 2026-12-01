import random
import time
from fastapi import FastAPI, Response
from pydantic import BaseModel

app = FastAPI(title="lab-8.3-model-monitoring")

metrics = {
    "requests_total": 0,
    "errors_total": 0,
    "latency_sum_ms": 0.0,
    "drift_events_total": 0,
    "latency_buckets_ms": {
        "5": 0,
        "20": 0,
        "50": 0,
        "100": 0,
        "200": 0,
        "500": 0,
        "+Inf": 0,
    },
}


class PredictInput(BaseModel):
    value: float


@app.get("/")
def health() -> dict:
    return {"status": "ok", "video": "8.3"}


@app.post("/predict")
def predict(data: PredictInput) -> dict:
    started = time.perf_counter()
    metrics["requests_total"] += 1
    drift_flag = abs(data.value) > 10
    if drift_flag:
        metrics["drift_events_total"] += 1

    if random.random() < 0.02:
        metrics["errors_total"] += 1
        prediction = None
    else:
        prediction = data.value * 2

    latency_ms = (time.perf_counter() - started) * 1000
    metrics["latency_sum_ms"] += latency_ms

    for bucket in ("5", "20", "50", "100", "200", "500"):
        if latency_ms <= float(bucket):
            metrics["latency_buckets_ms"][bucket] += 1
            break
    metrics["latency_buckets_ms"]["+Inf"] += 1

    return {"input": data.value, "prediction": prediction, "drift": drift_flag}


@app.get("/metrics")
def export_metrics() -> Response:
    # Prometheus text exposition format for graphing and alerting.
    requests_total = int(metrics["requests_total"])
    errors_total = int(metrics["errors_total"])
    drift_total = int(metrics["drift_events_total"])
    latency_sum_seconds = metrics["latency_sum_ms"] / 1000.0

    lines = [
        "# HELP model_requests_total Total inference requests.",
        "# TYPE model_requests_total counter",
        f"model_requests_total {requests_total}",
        "# HELP model_errors_total Total inference errors.",
        "# TYPE model_errors_total counter",
        f"model_errors_total {errors_total}",
        "# HELP model_drift_events_total Total drift events detected.",
        "# TYPE model_drift_events_total counter",
        f"model_drift_events_total {drift_total}",
        "# HELP model_inference_latency_seconds Inference latency histogram.",
        "# TYPE model_inference_latency_seconds histogram",
    ]

    cumulative = 0
    for bucket in ("5", "20", "50", "100", "200", "500"):
        cumulative += metrics["latency_buckets_ms"][bucket]
        lines.append(
            f'model_inference_latency_seconds_bucket{{le="{float(bucket)/1000.0}"}} {cumulative}'
        )
    lines.append(
        f'model_inference_latency_seconds_bucket{{le="+Inf"}} {metrics["latency_buckets_ms"]["+Inf"]}'
    )
    lines.append(f"model_inference_latency_seconds_sum {latency_sum_seconds}")
    lines.append(f"model_inference_latency_seconds_count {requests_total}")

    return Response("\n".join(lines) + "\n", media_type="text/plain; version=0.0.4")

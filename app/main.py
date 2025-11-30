from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import time

from prometheus_client import generate_latest, CONTENT_TYPE_LATEST
from fastapi.responses import Response

from .metrics import request_count, request_latency

class PredictRequest(BaseModel):
    x1: float
    x2: float

class PredictResponse(BaseModel):
    score: float
    model_version: str = "v1.0"

app = FastAPI()

model = joblib.load("models/baseline.joblib")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict", response_model=PredictResponse)
def predict(data: PredictRequest):
    start = time.time()

    request_count.inc()

    features = [[data.x1, data.x2]]
    score = model.predict_proba(features)[0][1]

    request_latency.observe(time.time() - start)

    return PredictResponse(score=float(score))

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
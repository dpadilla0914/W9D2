# Minimal ML Serving System

This repository contains a minimal ML serving system that demonstrates both online (REST API) and batch inference with basic monitoring using Prometheus packaged in a Docker container.

---

## **Project Structure**

minimal-ml-serving/
├── app/
│ ├── init.py
│ ├── main.py # FastAPI application
│ └── metrics.py # Prometheus metrics
├── data/
│ ├── input.csv # Sample input
│ └── predictions.csv # Output from batch script
├── models/
│ └── baseline.joblib # Trained LogisticRegression model
├── batch_infer.py # Batch inference script
├── requirements.txt # Dependencies
├── Dockerfile
├── README.md
└── screenshots/
└── metrics.png # Screenshot of /metrics endpoint


## **Setup Instructions**
Install dependencies:
pip install -r requirements.txt

Start FastAPI server:

python -m uvicorn app.main:app --reload
Server will run at http://127.0.0.1:8000.

Health Check
(Invoke-WebRequest http://127.0.0.1:8000/health).Content


Predict Endpoint
Invoke-RestMethod -Uri http://127.0.0.1:8000/predict


Metrics Endpoint
(Invoke-WebRequest http://127.0.0.1:8000/metrics).Content
Take a screenshot and save as screenshots/metrics.png.

Batch Inference Usage
Run batch predictions on a CSV file:

python batch_infer.py data/input.csv data/predictions.csv


## **Docker Instructions**
1. Build Docker image
docker build -t model-server:v1 .

2. Run Docker container
docker run -p 8000:8000 model-server:v1

3. Test containerized app
Health:
(Invoke-WebRequest http://localhost:8000/health).Content

Predict:
Invoke-RestMethod -Uri http://localhost:8000/predict `

Metrics:
(Invoke-WebRequest http://localhost:8000/metrics).Content

## **Screenshots**
Metrics endpoint screenshot: screenshots/metrics.png
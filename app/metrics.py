from prometheus_client import Counter, Histogram

request_count = Counter(
    "api_requests_total",
    "Total number of prediction requests"
)

request_latency = Histogram(
    "api_request_latency_seconds",
    "Prediction request latency"
)
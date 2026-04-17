from fastapi import FastAPI
from fastapi.responses import Response
from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from app.middleware.metrics_middleware import MetricsMiddleware
from app.routes import user, health

app = FastAPI()

# Add middleware
app.add_middleware(MetricsMiddleware)

# Include routes
app.include_router(user.router)
app.include_router(health.router)

# Metrics endpoint
@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)
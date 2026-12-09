import json
import logging
import os
import signal
import sys
import time
from contextlib import asynccontextmanager
from typing import Any

from fastapi import FastAPI, Request, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest
from starlette.middleware.base import BaseHTTPMiddleware


APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
PORT = int(os.getenv("PORT", "8080"))
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(message)s",
    handlers=[logging.StreamHandler(sys.stdout)],
)
logger = logging.getLogger("devops-assessment")

REQUEST_COUNT = Counter(
    "http_requests_total", "Total HTTP requests", ["method", "path", "status"]
)
ERROR_COUNT = Counter(
    "http_errors_total", "Total HTTP error responses", ["method", "path", "status"]
)
REQUEST_LATENCY = Histogram(
    "http_request_duration_seconds",
    "HTTP request latency in seconds",
    ["method", "path"],
    buckets=(0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10),
)


def log_json(level: str, message: str, **fields: Any) -> None:
    record = {
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "level": level.lower(),
        "message": message,
        "environment": ENVIRONMENT,
        **fields,
    }
    getattr(logger, level.lower(), logger.info)(json.dumps(record))


class MetricsAndLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        started = time.perf_counter()
        status_code = 500
        path = request.url.path
        try:
            response = await call_next(request)
            status_code = response.status_code
            return response
        except Exception:
            log_json("ERROR", "unhandled request exception", method=request.method, path=path)
            raise
        finally:
            elapsed = time.perf_counter() - started
            # Keep labels bounded: use route path, not arbitrary query strings or IDs.
            route = request.scope.get("route")
            metric_path = getattr(route, "path", path)
            REQUEST_COUNT.labels(request.method, metric_path, str(status_code)).inc()
            REQUEST_LATENCY.labels(request.method, metric_path).observe(elapsed)
            if status_code >= 400:
                ERROR_COUNT.labels(request.method, metric_path, str(status_code)).inc()
            log_json(
                "INFO" if status_code < 500 else "ERROR",
                "http request",
                method=request.method,
                path=metric_path,
                status_code=status_code,
                duration_seconds=round(elapsed, 6),
            )


@asynccontextmanager
async def lifespan(app: FastAPI):
    log_json("INFO", "application starting", version=APP_VERSION, port=PORT)
    yield
    log_json("INFO", "application shutting down")


app = FastAPI(title="DevOps Assessment API", version=APP_VERSION, lifespan=lifespan)
app.add_middleware(MetricsAndLoggingMiddleware)


@app.get("/")
async def root():
    return {"message": "Hello from DevOps Task!", "status": "running", "version": APP_VERSION}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/metrics")
async def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

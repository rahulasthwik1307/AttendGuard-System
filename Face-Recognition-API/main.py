"""
Face Recognition API — InsightFace buffalo_l

Entry point for the FastAPI service.

Endpoints:
  GET  /          — basic service info
  GET  /health    — liveness probe
  POST /api/embed — generate ArcFace embeddings
"""

import os

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.services.face_service import face_service
from app.routes.face import router as face_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Load the InsightFace model once at startup."""
    providers = os.getenv(
        "ONNX_PROVIDERS",
        "CPUExecutionProvider",
    ).split(",")

    print("[Startup] Loading InsightFace buffalo_l...")

    face_service.init_model(
        model_name="buffalo_l",
        root="/root/.insightface",
        providers=providers,
        det_size=(640, 640),
    )

    print("[Startup] InsightFace ready")

    yield

    print("[Shutdown] API stopped")


app = FastAPI(
    title="Attendance Face API",
    version="1.0.0",
    lifespan=lifespan,
)

# Register routes
app.include_router(face_router)


@app.get("/")
async def root():
    """
    Root endpoint.
    Useful for quickly checking whether the service is running.
    """
    return {
        "status": "running",
        "service": "attendance-face-api",
        "model": "buffalo_l",
        "endpoints": [
            "/health",
            "/docs",
            "/api/embed",
        ],
    }


@app.get("/health")
async def health():
    """
    Health check endpoint.
    Used by uptime monitors and deployment verification.
    """
    return {
        "status": "ok",
        "model": "buffalo_l",
    }
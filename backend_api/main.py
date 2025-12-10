from fastapi import FastAPI
from .routers import eventos

app = FastAPI(
    title="ALPR Detector Service",
    description="API para la detección y reconocimiento de matrículas usando YOLOv11x.",
    version="1.0.0",
)

app.include_router(eventos.router, prefix="/api/v1", tags=["eventos"])

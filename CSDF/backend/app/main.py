from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from .core.config import settings

# Routers (placeholders; endpoints will be implemented next)
from .api.routers import upload, metadata, spectrogram, tamper, reports

app = FastAPI(title="CSDF Backend", version="0.1.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static mounts for generated artifacts
app.mount("/reports", StaticFiles(directory=settings.REPORTS_DIR), name="reports")
app.mount("/visuals", StaticFiles(directory=settings.VISUALS_DIR), name="visuals")

# Health check
@app.get("/api/health")
def health():
    return {"status": "ok"}

# Include API routers (to be filled in subsequent steps)
app.include_router(upload.router, prefix="/api")
app.include_router(metadata.router, prefix="/api")
app.include_router(spectrogram.router, prefix="/api")
app.include_router(tamper.router, prefix="/api")
app.include_router(reports.router, prefix="/api")

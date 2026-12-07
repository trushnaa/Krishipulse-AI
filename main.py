"""
KrishiPulse FastAPI backend — main application entry point.
"""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import os
import logging

from app.config import get_settings
from app.database import create_all_tables
from app.ml.registry import load_models
from app.routers import advisory, telemetry, report, voice, node_health

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("krishipulse")
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Startup: create DB tables, load ML models, seed demo data if needed."""
    log.info("Starting KrishiPulse backend (DEMO_MODE=%s)", settings.demo_mode)
    await create_all_tables()
    load_models()

    if settings.demo_mode:
        try:
            from scripts.seed_demo_data import seed
            await seed()
            log.info("Demo data seeded successfully")
        except Exception as e:
            log.warning("Demo seed failed (non-fatal): %s", e)

    yield
    log.info("KrishiPulse backend shutting down")


from app.routers import advisory, telemetry, report, voice, node_health, farmer, hardware, pmfby

app = FastAPI(
    title="KrishiPulse API",
    description="Smart Farming Advisory Platform — irrigation, disease, weather, voice.",
    version="1.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Static file serving for uploaded symptom photos
os.makedirs(settings.upload_dir, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.upload_dir), name="uploads")

# Routers
app.include_router(advisory.router)
app.include_router(telemetry.router)
app.include_router(report.router)
app.include_router(voice.router)
app.include_router(node_health.router)
app.include_router(farmer.router)
app.include_router(hardware.router)
app.include_router(pmfby.router)


@app.get("/health")
async def health():
    return {
        "ok": True,
        "service": "KrishiPulse Voice Backend",
        "asr": "groq",
        "demo_mode": settings.demo_mode,
    }


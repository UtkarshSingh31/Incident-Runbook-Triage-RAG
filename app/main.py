"""FastAPI application entry point."""

from fastapi import FastAPI

from app.core.logging import configure_logging
from app.routers import health, ingest, triage

configure_logging()
app = FastAPI(
    title="Incident & Runbook Triage RAG",
    version="0.1.0",
)
app.include_router(health.router)
app.include_router(triage.router)
app.include_router(ingest.router)

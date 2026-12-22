"""Incident triage endpoint."""

from fastapi import APIRouter

from app.schemas.triage import TriageRequest, TriageResponse
from app.services.generation import generate_triage
from app.services.retrieval import retrieve

router = APIRouter(prefix="/api/v1", tags=["triage"])


@router.post("/triage", response_model=TriageResponse)
def triage_incident(request: TriageRequest) -> TriageResponse:
    """Retrieve relevant documentation and generate triage guidance."""
    matches = retrieve(request.error_log)
    return generate_triage(request.error_log, matches)

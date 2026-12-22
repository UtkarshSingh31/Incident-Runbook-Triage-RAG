"""Schemas for incident triage requests and responses."""

from pydantic import BaseModel, Field


class TriageRequest(BaseModel):
    """Incoming error log to investigate."""

    error_log: str = Field(min_length=1)


class Citation(BaseModel):
    """Source section used to prepare a triage response."""

    file_name: str
    section_title: str


class TriageResponse(BaseModel):
    """Structured incident analysis and mitigation guidance."""

    likely_root_cause: str
    mitigation_steps: list[str]
    citations: list[Citation]
    past_incident_precedent: str | None
    should_escalate: bool

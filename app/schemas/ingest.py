"""Schemas for document ingestion."""

from typing import Literal

from pydantic import BaseModel

DocumentType = Literal["runbook", "postmortem"]


class IngestResponse(BaseModel):
    """Summary of an indexed Markdown document."""

    file_name: str
    doc_type: DocumentType
    chunks_indexed: int

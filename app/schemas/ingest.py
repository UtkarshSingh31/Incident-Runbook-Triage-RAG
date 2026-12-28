"""Schemas for document ingestion."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

DocumentType = Literal["runbook", "postmortem"]


class ChunkMetadata(BaseModel):
    """Validated metadata stored with each indexed Markdown chunk."""

    model_config = ConfigDict(populate_by_name=True, extra="forbid")

    doc_type: DocumentType
    file_name: str = Field(min_length=1)
    section_title: str = Field(min_length=1)
    header_1: str | None = Field(default=None, alias="Header 1")
    header_2: str | None = Field(default=None, alias="Header 2")
    header_3: str | None = Field(default=None, alias="Header 3")
    header_4: str | None = Field(default=None, alias="Header 4")
    header_5: str | None = Field(default=None, alias="Header 5")
    header_6: str | None = Field(default=None, alias="Header 6")


class IngestResponse(BaseModel):
    """Summary of an indexed Markdown document."""

    file_name: str
    doc_type: DocumentType
    chunks_indexed: int

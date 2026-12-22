"""Markdown document ingestion endpoint."""

from pathlib import PurePath

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from app.repositories.qdrant_repo import get_qdrant_repository
from app.schemas.ingest import DocumentType, IngestResponse
from app.services.chunking import split_markdown

router = APIRouter(prefix="/api/v1", tags=["ingest"])


@router.post("/ingest", response_model=IngestResponse)
async def ingest_markdown(
    file: UploadFile = File(...),
    doc_type: DocumentType = Form(...),
) -> IngestResponse:
    """Chunk and index an uploaded Markdown file."""
    file_name = PurePath(file.filename or "").name
    if not file_name or not file_name.lower().endswith(".md"):
        raise HTTPException(status_code=400, detail="Upload a Markdown file with a .md extension.")

    content = await file.read()
    try:
        markdown = content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise HTTPException(
            status_code=400,
            detail="The uploaded Markdown file must be UTF-8.",
        ) from exc

    documents = split_markdown(markdown, doc_type=doc_type, file_name=file_name)
    get_qdrant_repository().add_documents(documents)
    return IngestResponse(
        file_name=file_name,
        doc_type=doc_type,
        chunks_indexed=len(documents),
    )

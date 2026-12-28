"""Markdown chunking with heading metadata."""

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

from app.schemas.ingest import ChunkMetadata

HEADERS_TO_SPLIT_ON = [
    ("#" * level, f"Header {level}")
    for level in range(1, 7)
]


def split_markdown(content: str, doc_type: str, file_name: str) -> list[Document]:
    """Split Markdown by headings and attach source metadata to every chunk."""
    splitter = MarkdownHeaderTextSplitter(
        headers_to_split_on=HEADERS_TO_SPLIT_ON,
        strip_headers=False,
    )
    sections = splitter.split_text(content)
    documents: list[Document] = []

    for section in sections:
        section_title = next(
            (
                section.metadata[f"Header {level}"]
                for level in range(6, 0, -1)
                if section.metadata.get(f"Header {level}")
            ),
            "General",
        )
        metadata = ChunkMetadata.model_validate(
            {
                **section.metadata,
                "doc_type": doc_type,
                "file_name": file_name,
                "section_title": section_title,
            }
        )
        documents.append(
            Document(
                page_content=section.page_content,
                metadata=metadata.model_dump(by_alias=True, exclude_none=True),
            )
        )
    return documents

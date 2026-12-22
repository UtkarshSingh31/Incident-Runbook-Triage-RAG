"""Markdown chunking with heading metadata."""

from langchain_core.documents import Document
from langchain_text_splitters import MarkdownHeaderTextSplitter

HEADERS_TO_SPLIT_ON = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3"),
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
        section_title = (
            section.metadata.get("Header 3")
            or section.metadata.get("Header 2")
            or section.metadata.get("Header 1")
            or "General"
        )
        documents.append(
            Document(
                page_content=section.page_content,
                metadata={
                    **section.metadata,
                    "doc_type": doc_type,
                    "file_name": file_name,
                    "section_title": section_title,
                },
            )
        )
    return documents

"""Dense-only retrieval; hybrid search and reranking are future work."""

from langchain_core.documents import Document

from app.repositories.qdrant_repo import get_qdrant_repository


def retrieve(query: str, k: int = 4) -> list[tuple[Document, float]]:
    """Return the top dense-similarity matches as document and score pairs."""
    return get_qdrant_repository().similarity_search_with_score(query, k=k)


def retrieve_hybrid(query: str, k: int = 4) -> list[tuple[Document, float]]:
    """TODO: Switch to dense plus sparse BM25 retrieval with RRF fusion."""
    raise NotImplementedError("Hybrid BM25/RRF retrieval has not been implemented.")


def rerank_candidates(
    query: str,
    candidates: list[tuple[Document, float]],
    k: int = 4,
) -> list[tuple[Document, float]]:
    """TODO: Rerank retrieved candidates and return the top four."""
    raise NotImplementedError("Candidate reranking has not been implemented.")


def should_escalate(
    results: list[tuple[Document, float]],
    threshold: float,
) -> bool:
    """TODO: Check a similarity or reranker score threshold for escalation."""
    raise NotImplementedError("Retrieval score thresholding has not been implemented.")

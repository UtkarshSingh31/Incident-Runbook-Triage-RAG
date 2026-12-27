"""Qdrant vector-store access with a local-disk fallback."""

import logging
from functools import lru_cache

from langchain_core.documents import Document
from langchain_qdrant import QdrantVectorStore, RetrievalMode
from qdrant_client import QdrantClient, models
from qdrant_client.http.exceptions import ResponseHandlingException

from app.core.config import get_settings
from app.services.embeddings import FastEmbedEmbeddings

logger = logging.getLogger(__name__)
EMBEDDING_DIMENSION = 384


class QdrantRepository:
    """Add documents to and search a dense Qdrant collection."""

    def __init__(self) -> None:
        self._client: QdrantClient | None = None
        self._vector_store: QdrantVectorStore | None = None

    def _connect(self) -> QdrantClient:
        settings = get_settings()
        client = QdrantClient(url=settings.qdrant_url)
        try:
            client.get_collections()
        except ResponseHandlingException as exc:
            logger.warning(
                "Qdrant server at %s is unavailable; using local storage at %s: %s",
                settings.qdrant_url,
                settings.qdrant_path,
                exc,
            )
            client.close()
            return QdrantClient(path=settings.qdrant_path)
        return client

    def _get_vector_store(self) -> QdrantVectorStore:
        if self._vector_store is not None:
            return self._vector_store

        settings = get_settings()
        self._client = self._connect()
        if not self._client.collection_exists(settings.qdrant_collection):
            self._client.create_collection(
                collection_name=settings.qdrant_collection,
                vectors_config=models.VectorParams(
                    size=EMBEDDING_DIMENSION,
                    distance=models.Distance.COSINE,
                ),
            )

        self._vector_store = QdrantVectorStore(
            client=self._client,
            collection_name=settings.qdrant_collection,
            embedding=FastEmbedEmbeddings(),
            retrieval_mode=RetrievalMode.DENSE,
        )
        return self._vector_store

    def close(self) -> None:
        """Close the underlying Qdrant client cleanly."""
        if self._client is not None:
            self._client.close()
            self._client = None
            self._vector_store = None

    def add_documents(self, documents: list[Document]) -> None:
        """Embed and store document chunks."""
        if documents:
            self._get_vector_store().add_documents(documents)

    def similarity_search_with_score(
        self,
        query: str,
        k: int = 4,
    ) -> list[tuple[Document, float]]:
        """Return the most similar dense-vector matches."""
        return self._get_vector_store().similarity_search_with_score(query, k=k)


@lru_cache
def get_qdrant_repository() -> QdrantRepository:
    """Return the shared Qdrant repository."""
    return QdrantRepository()

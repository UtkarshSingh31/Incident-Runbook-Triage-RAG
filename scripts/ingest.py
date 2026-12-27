"""Index the sample runbooks and postmortems into Qdrant."""

import logging
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

logger = logging.getLogger(__name__)
DATA_DIRECTORIES = {
    "runbooks": "runbook",
    "postmortems": "postmortem",
}


def main() -> None:
    """Read sample Markdown files, chunk them, and index all chunks."""
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
    from app.repositories.qdrant_repo import get_qdrant_repository
    from app.services.chunking import split_markdown

    documents = []
    for directory_name, doc_type in DATA_DIRECTORIES.items():
        directory = PROJECT_ROOT / "data" / directory_name
        for path in sorted(directory.glob("*.md")):
            markdown = path.read_text(encoding="utf-8")
            documents.extend(split_markdown(markdown, doc_type, path.name))

    repo = get_qdrant_repository()
    try:
        repo.add_documents(documents)
    finally:
        repo.close()
    logger.info("Indexed %d chunks from the sample Markdown corpus.", len(documents))


if __name__ == "__main__":
    # TODO: Add sparse BM25 vectors and hybrid RRF indexing when implementing hybrid retrieval.
    # TODO: Keep reranking out of ingestion; it belongs after candidate retrieval.
    main()

# Incident & Runbook Triage RAG

A starter FastAPI backend for indexing incident documentation and retrieving relevant passages for incident triage. Retrieval currently uses dense embeddings only; hybrid retrieval, reranking, and evaluation implementation are left for later.

## Requirements

- Python 3.11 or newer
- [`uv`](https://docs.astral.sh/uv/)
- A Google AI API key for Gemini generation
- An available Qdrant server, or a writable local directory for Qdrant's on-disk fallback

## Setup

```powershell
uv sync
Copy-Item .env.example .env
```

Set `GOOGLE_API_KEY` in `.env`. `GEMINI_API_KEY` also works with LangChain, but using `GOOGLE_API_KEY` keeps LangChain and DeepEval aligned.

## Run

Index the included Markdown runbooks and postmortems:

```powershell
uv run python scripts/ingest.py
```

Start the API:

```powershell
uv run uvicorn app.main:app --reload
```

The health endpoint is available at `http://127.0.0.1:8000/health`. The triage and ingestion endpoints are under `/api/v1`.

## Configuration

Copy `.env.example` to `.env` and configure:

- `GOOGLE_API_KEY`: Google AI API key used for Gemini.
- `GEMINI_MODEL_NAME`: generation model name.
- `QDRANT_URL`: remote Qdrant server URL.
- `QDRANT_PATH`: local on-disk Qdrant path used when the remote server cannot be reached.
- `QDRANT_COLLECTION`: vector collection name.

## Project layout

- `app/core/`: application settings and logging.
- `app/schemas/`: request and response schemas.
- `app/repositories/`: Qdrant vector-store access.
- `app/services/`: chunking, embeddings, retrieval, and generation.
- `app/routers/`: health, triage, and ingestion endpoints.
- `scripts/`: document indexing entry point.
- `data/`: sample runbooks and postmortems.
- `evals/`: empty golden dataset and a DeepEval setup TODO.

Hybrid BM25/RRF retrieval, reranking, escalation thresholds, and DeepEval test implementation are not included yet.

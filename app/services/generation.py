"""Gemini-based generation of structured incident triage responses."""

from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from app.core.config import get_settings
from app.schemas.triage import TriageResponse

TRIAGE_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """You are an incident triage assistant. Use only the retrieved context to
diagnose the supplied error log and recommend mitigations. Cite supporting source
file names and section titles. If the retrieved context does not cover the pasted
error log, set should_escalate=true and return an empty mitigation_steps list.
Do not invent procedures or claim that unsupported context is relevant.""",
        ),
        (
            "human",
            """Error log:
{error_log}

Retrieved context:
{context}""",
        ),
    ]
)


def generate_triage(
    error_log: str,
    retrieved_documents: list[tuple[Document, float]],
) -> TriageResponse:
    """Generate a structured response grounded in retrieved passages."""
    settings = get_settings()
    model_kwargs: dict[str, str] = {"model": settings.gemini_model_name}
    if settings.google_api_key is not None:
        model_kwargs["google_api_key"] = settings.google_api_key.get_secret_value()

    model = ChatGoogleGenerativeAI(**model_kwargs)
    structured_model = model.with_structured_output(
        TriageResponse,
        method="json_schema",
    )
    context = "\n\n".join(
        (
            f"Source: {document.metadata.get('file_name', 'unknown')} "
            f"| Section: {document.metadata.get('section_title', 'General')}\n"
            f"{document.page_content}"
        )
        for document, _score in retrieved_documents
    )
    return (TRIAGE_PROMPT | structured_model).invoke(
        {"error_log": error_log, "context": context or "(No relevant context found.)"}
    )

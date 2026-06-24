from __future__ import annotations

from langchain_core.messages import HumanMessage
from langchain_groq import ChatGroq

from .settings import get_settings


def get_llm() -> ChatGroq:
    settings = get_settings()
    if not settings.groq_api_key:
        raise RuntimeError(
            "GROQ_API_KEY est manquante. Ajoute-la dans .env ou lance avec USE_MOCK_LLM=true pour les tests locaux."
        )
    return ChatGroq(
        model=settings.groq_model,
        temperature=settings.temperature,
        groq_api_key=settings.groq_api_key,
    )


def invoke_llm(prompt: str) -> str:
    llm = get_llm()
    response = llm.invoke([HumanMessage(content=prompt)])
    return str(response.content)

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel, Field

from .graph import graph
from .settings import get_settings, is_kill_switch_enabled

app = FastAPI(title="Agent pré-diagnostic santé - LangGraph", version="1.0.0")


class InvokeRequest(BaseModel):
    question: str = Field(..., description="Question ou symptômes du patient")
    chat_history: str = Field(default="", description="Historique conversationnel optionnel")


class InvokeResponse(BaseModel):
    final_response: str
    kill_switch_active: bool
    supervisor_decision: str | None = None
    rag_context: str | None = None


@app.get("/health")
def health() -> dict:
    settings = get_settings()
    return {
        "status": "ok",
        "app": settings.app_name,
        "version": settings.app_version,
        "kill_switch_active": is_kill_switch_enabled(),
        "use_mock_llm": settings.use_mock_llm,
        "model": settings.groq_model,
    }


@app.post("/invoke", response_model=InvokeResponse)
def invoke(request: InvokeRequest) -> InvokeResponse:
    result = graph.invoke({"input": request.question, "chat_history": request.chat_history})
    return InvokeResponse(
        final_response=result.get("final_response", "Aucune réponse générée."),
        kill_switch_active=bool(result.get("kill_switch_active", False)),
        supervisor_decision=result.get("supervisor_decision"),
        rag_context=result.get("rag_context"),
    )

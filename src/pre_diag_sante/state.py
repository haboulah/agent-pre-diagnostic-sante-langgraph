from __future__ import annotations

from typing import TypedDict


class AgentState(TypedDict, total=False):
    """État partagé entre les nœuds LangGraph."""

    input: str
    chat_history: str
    rag_context: str
    supervisor_decision: str
    agent_response: str
    final_response: str
    kill_switch_active: bool
    error: str

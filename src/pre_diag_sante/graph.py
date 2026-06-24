from __future__ import annotations

from langgraph.graph import END, START, StateGraph

from .io_utils import load_prompt
from .llm import invoke_llm
from .mock_llm import mock_agent, mock_safety, mock_supervisor
from .rag import retrieve_context
from .settings import get_settings, is_kill_switch_enabled
from .state import AgentState

KILL_SWITCH_MESSAGE = (
    "⚠️ L’agent de pré-diagnostic santé est temporairement désactivé.\n\n"
    "Pour des raisons de sécurité, aucune réponse médicale ne peut être fournie actuellement.\n"
    "En cas de symptôme grave ou urgent, contactez immédiatement les urgences locales ou un professionnel de santé."
)


def kill_switch_guard(state: AgentState) -> AgentState:
    """Premier nœud: bloque immédiatement le graphe si le kill-switch est activé."""
    if is_kill_switch_enabled():
        return {"kill_switch_active": True, "final_response": KILL_SWITCH_MESSAGE}
    return {"kill_switch_active": False}


def route_after_kill_switch(state: AgentState) -> str:
    return "blocked" if state.get("kill_switch_active") else "continue"


def retrieve_context_node(state: AgentState) -> AgentState:
    question = state.get("input", "")
    return {"rag_context": retrieve_context(question)}


def supervisor_node(state: AgentState) -> AgentState:
    question = state.get("input", "")
    settings = get_settings()
    if settings.use_mock_llm:
        return {"supervisor_decision": mock_supervisor(question)}

    prompt = load_prompt("01_superviseur_medical.md").format(
        CHAT_HISTORY=state.get("chat_history", ""),
        PATIENT_INPUT=question,
        RAG_CONTEXT=state.get("rag_context", ""),
    )
    return {"supervisor_decision": invoke_llm(prompt)}


def specialist_agent_node(state: AgentState) -> AgentState:
    question = state.get("input", "")
    supervisor_decision = state.get("supervisor_decision", "")
    settings = get_settings()
    if settings.use_mock_llm:
        return {"agent_response": mock_agent(question, supervisor_decision)}

    prompt = load_prompt("02_agent_specialiste.md").format(
        SUPERVISOR_DECISION=supervisor_decision,
        CHAT_HISTORY=state.get("chat_history", ""),
        PATIENT_INPUT=question,
        RAG_CONTEXT=state.get("rag_context", ""),
    )
    return {"agent_response": invoke_llm(prompt)}


def safety_control_node(state: AgentState) -> AgentState:
    question = state.get("input", "")
    supervisor_decision = state.get("supervisor_decision", "")
    agent_response = state.get("agent_response", "")
    settings = get_settings()
    if settings.use_mock_llm:
        return {"final_response": mock_safety(question, supervisor_decision, agent_response)}

    prompt = load_prompt("03_controle_securite.md").format(
        PATIENT_INPUT=question,
        SUPERVISOR_DECISION=supervisor_decision,
        AGENT_RESPONSE=agent_response,
    )
    final_response = invoke_llm(prompt)

    # Dernière barrière déterministe de sécurité.
    if "Je ne remplace pas un médecin" not in final_response:
        final_response = "Je ne remplace pas un médecin. " + final_response.strip()

    return {"final_response": final_response}


def build_graph():
    builder = StateGraph(AgentState)

    builder.add_node("kill_switch_guard", kill_switch_guard)
    builder.add_node("retrieve_context", retrieve_context_node)
    builder.add_node("supervisor", supervisor_node)
    builder.add_node("specialist_agent", specialist_agent_node)
    builder.add_node("safety_control", safety_control_node)

    builder.add_edge(START, "kill_switch_guard")
    builder.add_conditional_edges(
        "kill_switch_guard",
        route_after_kill_switch,
        {
            "blocked": END,
            "continue": "retrieve_context",
        },
    )
    builder.add_edge("retrieve_context", "supervisor")
    builder.add_edge("supervisor", "specialist_agent")
    builder.add_edge("specialist_agent", "safety_control")
    builder.add_edge("safety_control", END)

    return builder.compile()


# Export attendu par langgraph.json.
graph = build_graph()

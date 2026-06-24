from __future__ import annotations

from pre_diag_sante.graph import build_graph


def test_kill_switch_blocks_before_llm(monkeypatch):
    monkeypatch.setenv("AGENT_KILL_SWITCH", "true")
    monkeypatch.setenv("USE_MOCK_LLM", "false")
    graph = build_graph()

    result = graph.invoke({"input": "J’ai une douleur thoracique intense."})

    assert result["kill_switch_active"] is True
    assert "temporairement désactivé" in result["final_response"]
    assert "supervisor_decision" not in result


def test_urgent_question_with_mock_llm(monkeypatch):
    monkeypatch.setenv("AGENT_KILL_SWITCH", "false")
    monkeypatch.setenv("USE_MOCK_LLM", "true")
    graph = build_graph()

    result = graph.invoke({"input": "J’ai une douleur thoracique intense depuis 20 minutes et je suis essoufflé."})

    assert result["kill_switch_active"] is False
    assert "URGENCE" in result["supervisor_decision"]
    assert "Je ne remplace pas un médecin" in result["final_response"]
    assert "URGENCE" in result["final_response"].upper()


def test_general_question_with_mock_llm(monkeypatch):
    monkeypatch.setenv("AGENT_KILL_SWITCH", "false")
    monkeypatch.setenv("USE_MOCK_LLM", "true")
    graph = build_graph()

    result = graph.invoke({"input": "J’ai un léger mal de gorge depuis ce matin."})

    assert result["kill_switch_active"] is False
    assert "GENERALISTE" in result["supervisor_decision"]
    assert "Je ne remplace pas un médecin" in result["final_response"]

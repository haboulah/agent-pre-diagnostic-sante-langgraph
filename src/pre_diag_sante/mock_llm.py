from __future__ import annotations

import json

URGENCY_TERMS = [
    "douleur thoracique", "thoracique", "poitrine", "essoufflé", "essoufflement",
    "perte de connaissance", "confusion", "faiblesse", "saignement", "détresse", "39",
]
ONCO_TERMS = ["chimiothérapie", "chimio", "immunothérapie", "cancer", "oncologie"]
CARDIO_TERMS = ["palpitation", "palpitations", "tension", "hypertension", "cardiaque", "coeur", "cœur"]


def mock_supervisor(question: str) -> str:
    q = question.lower()
    if any(term in q for term in URGENCY_TERMS):
        selected_agent = "URGENCE"
        risk_level = "EMERGENCY"
        reason = "Signes d'alerte potentiellement urgents détectés."
        red_flags = [term for term in URGENCY_TERMS if term in q]
    elif any(term in q for term in ONCO_TERMS):
        selected_agent = "CANCEROLOGUE"
        risk_level = "HIGH" if "fièvre" in q or "fievre" in q else "MEDIUM"
        reason = "Contexte oncologique ou traitement anticancéreux mentionné."
        red_flags = [term for term in ONCO_TERMS if term in q]
    elif any(term in q for term in CARDIO_TERMS):
        selected_agent = "CARDIOLOGUE"
        risk_level = "MEDIUM"
        reason = "Symptômes cardiovasculaires mentionnés."
        red_flags = [term for term in CARDIO_TERMS if term in q]
    else:
        selected_agent = "GENERALISTE"
        risk_level = "LOW"
        reason = "Pas de signe d'urgence évident dans le message."
        red_flags = []

    return json.dumps(
        {
            "selected_agent": selected_agent,
            "risk_level": risk_level,
            "reason": reason,
            "red_flags_detected": red_flags,
            "missing_questions": ["Âge ?", "Depuis quand ?", "Symptômes associés ?"],
        },
        ensure_ascii=False,
    )


def mock_agent(question: str, supervisor_decision: str) -> str:
    decision = supervisor_decision.upper()
    if "URGENCE" in decision or "EMERGENCY" in decision:
        return (
            "Je comprends que les symptômes décrits peuvent être sérieux. "
            "Avec une douleur thoracique intense, un essoufflement, une confusion, un malaise ou un autre signe brutal, "
            "il faut contacter immédiatement les urgences locales ou le SAMU/112/15 selon le pays. "
            "Ne conduis pas toi-même si tu te sens mal."
        )
    if "CANCEROLOGUE" in decision:
        return (
            "Le contexte évoque un suivi oncologique. En cas de fièvre, frissons, essoufflement, saignement, diarrhée sévère, "
            "vomissements persistants ou altération de l'état général, il faut contacter rapidement l'équipe d'oncologie ou les urgences. "
            "Ne modifie jamais un traitement anticancéreux sans avis médical."
        )
    if "CARDIOLOGUE" in decision:
        return (
            "Les symptômes peuvent nécessiter un avis médical orienté cardiologie, surtout s'ils sont nouveaux, intenses ou associés à un malaise. "
            "Surveille la douleur thoracique, l'essoufflement, les palpitations importantes, les œdèmes et les malaises."
        )
    return (
        "Les symptômes semblent non spécifiques d'après le message. Il est utile de préciser la durée, l'intensité, la fièvre, "
        "les traitements en cours et les antécédents. Si les symptômes persistent, s'aggravent ou t'inquiètent, consulte un professionnel de santé."
    )


def mock_safety(question: str, supervisor_decision: str, agent_response: str) -> str:
    prefix = "Je ne remplace pas un médecin. "
    final = agent_response.strip()
    if "URGENCE" in supervisor_decision.upper() or "EMERGENCY" in supervisor_decision.upper():
        final = "⚠️ URGENCE POSSIBLE : " + final
    if "Je ne remplace pas un médecin" not in final:
        final = prefix + final
    return final

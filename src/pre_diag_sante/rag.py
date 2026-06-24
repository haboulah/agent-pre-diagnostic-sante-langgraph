from __future__ import annotations

import math
import re
from collections import Counter
from difflib import SequenceMatcher
from typing import Iterable

from .io_utils import load_knowledge_base

STOPWORDS = set(
    """
    le la les un une des du de d et ou mais donc car ni que qui quoi dont où a au aux en dans sur sous pour par avec sans ce cette ces je tu il elle nous vous ils elles mon ma mes ton ta tes son sa ses notre votre leur leurs est sont ai as avez ont être avoir très plus moins pas ne n me m se s c l y symptome symptomes douleur douleurs depuis depuis combien fois jour jours semaine semaines mois mal j ai jai j'ai
    """.split()
)

SYNONYMS = {
    "coeur": ["cardiaque", "cardio", "thoracique", "poitrine", "palpitation", "palpitations", "tension", "essoufflement", "malaise"],
    "poitrine": ["thoracique", "douleur thoracique", "oppression", "cardiaque", "coeur"],
    "cancer": ["oncologie", "tumeur", "chimiotherapie", "chimio", "immunotherapie", "radiotherapie", "metastase"],
    "fievre": ["température", "infection", "frissons", "urgence", "chimiotherapie"],
    "urgence": ["grave", "intense", "sévère", "respiration", "saignement", "malaise", "perte de connaissance", "confusion"],
    "tension": ["hypertension", "hypotension", "pression arterielle", "cardio", "malaise"],
    "respiration": ["essoufflement", "dyspnee", "souffle", "urgence", "thoracique"],
}


def normalize(text: str) -> str:
    text = text.lower()
    replacements = {
        "é": "e", "è": "e", "ê": "e", "ë": "e",
        "à": "a", "â": "a", "î": "i", "ï": "i",
        "ô": "o", "ù": "u", "û": "u", "ç": "c",
    }
    for src, dst in replacements.items():
        text = text.replace(src, dst)
    return text


def tokens(text: str) -> list[str]:
    text = normalize(text)
    toks = re.findall(r"[a-zA-Z0-9]+", text)
    return [token for token in toks if len(token) > 2 and token not in STOPWORDS]


def expand(query_tokens: Iterable[str]) -> list[str]:
    expanded = list(query_tokens)
    norm_syn = {normalize(key): [normalize(value) for value in values] for key, values in SYNONYMS.items()}
    for token in query_tokens:
        if token in norm_syn:
            expanded.extend(norm_syn[token])
        for key, values in norm_syn.items():
            if token in values:
                expanded.append(key)
                expanded.extend(values)
    return expanded


def chunks(text: str) -> list[str]:
    raw = [chunk.strip() for chunk in re.split(r"\n\s*---\s*\n", text or "") if chunk.strip()]
    return raw or ([text] if text else [])


def keyword_score(query_tokens: list[str], document_tokens: list[str]) -> float:
    if not query_tokens or not document_tokens:
        return 0.0
    document_counter = Counter(document_tokens)
    score = 0.0
    for token in query_tokens:
        if token in document_counter:
            score += 1.0 + math.log(1 + document_counter[token])
    return score / max(1.0, math.sqrt(len(document_tokens)))


def semantic_score(expanded_query: list[str], document_text: str) -> float:
    document_norm = normalize(document_text)
    score = 0.0
    for term in set(expanded_query):
        if len(term) > 2 and term in document_norm:
            score += 1.0
    ratio = SequenceMatcher(None, " ".join(expanded_query)[:300], document_norm[:600]).ratio()
    return (score / max(1.0, len(set(expanded_query)))) + ratio


def retrieve_context(question: str, top_k: int = 4, keyword_weight: float = 0.55, semantic_weight: float = 0.45) -> str:
    kb = load_knowledge_base()
    kb_chunks = chunks(kb)
    query_tokens = tokens(question)
    expanded_query = expand(query_tokens)

    rows: list[tuple[float, float, float, int, str]] = []
    for index, chunk in enumerate(kb_chunks, start=1):
        doc_tokens = tokens(chunk)
        kw_score = keyword_score(query_tokens, doc_tokens)
        sem_score = semantic_score(expanded_query, chunk)
        final_score = keyword_weight * kw_score + semantic_weight * sem_score
        rows.append((final_score, kw_score, sem_score, index, chunk))

    rows.sort(key=lambda row: row[0], reverse=True)
    selected = rows[:top_k]
    if not selected:
        return "Aucun contexte RAG disponible. Utiliser uniquement les règles de sécurité médicale."

    lines = ["CONTEXTE RAG HYBRIDE — sources internes sélectionnées:"]
    for final_score, kw_score, sem_score, index, chunk in selected:
        lines.append(
            f"[Source interne {index} | score={final_score:.3f} | keyword={kw_score:.3f} | semantic={sem_score:.3f}]\n{chunk}"
        )
    return "\n\n".join(lines)

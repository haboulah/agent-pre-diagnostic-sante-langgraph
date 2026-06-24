from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_FILES = [
    "README.md",
    "AGENT_CARD.md",
    "RUNBOOK.md",
    "langgraph.json",
    ".env.example",
    "Dockerfile",
    "docker-compose.yml",
    "requirements.txt",
    "src/pre_diag_sante/graph.py",
    "src/pre_diag_sante/api.py",
    "src/pre_diag_sante/rag.py",
    "prompts/01_superviseur_medical.md",
    "prompts/02_agent_specialiste.md",
    "prompts/03_controle_securite.md",
    "config/knowledge_base.md",
    "tests/test_graph.py",
]


def main() -> int:
    missing = [path for path in REQUIRED_FILES if not (ROOT / path).exists()]
    if missing:
        print("Fichiers manquants:")
        for item in missing:
            print(f"- {item}")
        return 1

    langgraph_config = json.loads((ROOT / "langgraph.json").read_text(encoding="utf-8"))
    if "pre_diag_sante" not in langgraph_config.get("graphs", {}):
        print("Erreur: graph pre_diag_sante manquant dans langgraph.json")
        return 1

    sys.path.insert(0, str(ROOT / "src"))
    try:
        module = importlib.import_module("pre_diag_sante.graph")
    except ModuleNotFoundError as exc:
        print(f"Dépendance manquante: {exc.name}. Lance d'abord: pip install -r requirements.txt")
        return 1

    if not hasattr(module, "graph"):
        print("Erreur: l'objet graph n'est pas exporté par pre_diag_sante.graph")
        return 1

    print("Validation OK: projet LangGraph opérationnel, fichiers, graph, prompts et runbooks présents.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

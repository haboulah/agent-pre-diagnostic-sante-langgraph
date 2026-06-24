from __future__ import annotations

import argparse

from .graph import graph


def run(question: str, chat_history: str = "") -> str:
    result = graph.invoke({"input": question, "chat_history": chat_history})
    return result.get("final_response", "Aucune réponse générée.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Agent pré-diagnostic santé - LangGraph")
    parser.add_argument("question", help="Question ou symptômes du patient")
    parser.add_argument("--history", default="", help="Historique de conversation optionnel")
    args = parser.parse_args()
    print(run(args.question, args.history))


if __name__ == "__main__":
    main()

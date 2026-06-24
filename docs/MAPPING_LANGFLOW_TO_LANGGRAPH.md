# Mapping Langflow → LangGraph

| Langflow | LangGraph |
|---|---|
| Chat Input | Entrée `input` dans `AgentState` |
| Memory | Champ `chat_history` dans `AgentState` |
| RAG Hybride Médical | Nœud `retrieve_context` |
| Prompt Superviseur Médical + Groq LLM | Nœud `supervisor` |
| Prompt Agent Spécialiste + Groq LLM | Nœud `specialist_agent` |
| Prompt Contrôle Sécurité + Groq LLM | Nœud `safety_control` |
| Python Interpreter kill-switch | Nœud déterministe `kill_switch_guard` |
| Chat Output | Champ `final_response` |

## Pourquoi LangGraph est plus adapté ici

LangGraph permet de représenter explicitement l'ordre d'exécution, les conditions et les états intermédiaires. Le kill-switch devient un nœud placé au début du graphe. Cela évite les appels LLM quand l'agent doit être désactivé.

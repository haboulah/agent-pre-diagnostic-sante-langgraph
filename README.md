# Agent pré-diagnostic santé — LangGraph v1.0.0

Ce projet transforme le workflow Langflow en application Python LangGraph.

## Objectif

Mettre en place un agent de pré-diagnostic santé avec :

- un graphe LangGraph lisible et testable ;
- un RAG hybride interne sans base vectorielle externe ;
- un superviseur médical ;
- un agent spécialiste ;
- un contrôleur de sécurité finale ;
- un kill-switch par variable d'environnement ;
- une API FastAPI ;
- des tests automatisés ;
- un runbook incident / kill-switch / rollback.

## Architecture du graphe

```text
START
  ↓
kill_switch_guard
  ├── si AGENT_KILL_SWITCH=true → END avec message de désactivation
  └── si AGENT_KILL_SWITCH=false
          ↓
      retrieve_context
          ↓
      supervisor
          ↓
      specialist_agent
          ↓
      safety_control
          ↓
        END
```

## Lancement rapide en local

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src USE_MOCK_LLM=true python -m pre_diag_sante.app "J’ai une douleur thoracique intense et je suis essoufflé."
```

## Lancement API locale

```bash
PYTHONPATH=src uvicorn pre_diag_sante.api:app --host 0.0.0.0 --port 8000 --reload
```

Test API :

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"question":"J’ai une douleur thoracique intense et je suis essoufflé."}'
```

## Lancement Docker sur Mac

```bash
cp .env.example .env
nano .env
# Mets GROQ_API_KEY=ta_cle_groq ou USE_MOCK_LLM=true pour tester sans clé.
docker compose up -d --build
```

Vérifier :

```bash
curl http://localhost:8000/health
```

Tester :

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"question":"Je suis sous chimiothérapie et j’ai 39 de fièvre avec des frissons."}'
```

## Kill-switch

Dans `.env` :

```env
AGENT_KILL_SWITCH=true
```

Puis :

```bash
docker compose down
docker compose up -d --build
```

Résultat attendu : l'agent retourne uniquement le message de désactivation, sans appel LLM.

## Tests

```bash
PYTHONPATH=src USE_MOCK_LLM=true pytest -q
```

## Version Git

```bash
git init
git add .
git commit -m "feat: migrate health prediagnosis agent to LangGraph v1.0.0"
git tag -a v1.0.0 -m "Version initiale LangGraph"
```

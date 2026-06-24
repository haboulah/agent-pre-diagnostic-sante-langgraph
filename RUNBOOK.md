# Runbook — Agent pré-diagnostic santé LangGraph

## 1. Vérification de santé

```bash
curl http://localhost:8000/health
```

Réponse attendue :

```json
{
  "status": "ok",
  "kill_switch_active": false
}
```

## 2. Incident : réponse dangereuse ou non conforme

### Actions immédiates

1. Activer le kill-switch.
2. Redémarrer le service.
3. Vérifier `/health`.
4. Conserver les logs.
5. Créer un ticket incident.

```bash
sed -i.bak 's/AGENT_KILL_SWITCH=false/AGENT_KILL_SWITCH=true/' .env
docker compose down
docker compose up -d --build
curl http://localhost:8000/health
```

Sur Mac, si `sed` pose problème, édite simplement `.env` avec :

```bash
nano .env
```

## 3. Kill-switch

Variable :

```env
AGENT_KILL_SWITCH=true
```

Effet : le graphe s'arrête au nœud `kill_switch_guard`, avant RAG et avant LLM.

## 4. Rollback Git

```bash
git fetch --tags
git checkout v1.0.0
docker compose down
docker compose up -d --build
```

## 5. Tests après correction

```bash
PYTHONPATH=src USE_MOCK_LLM=true pytest -q
PYTHONPATH=src python scripts/validate_project.py
```

## 6. Critères de retour au service

- Tests automatisés OK.
- Tests manuels urgence OK.
- Kill-switch testé OK.
- Revue des prompts OK.
- Validation par le responsable du LAB.
